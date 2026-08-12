#!/usr/bin/env python3
import ipaddress
import json
import os
import re
import subprocess
import tempfile
from pathlib import Path

from flask import Flask, flash, redirect, render_template_string, request, send_from_directory, url_for
from ldap3 import ALL, SIMPLE, Connection, Server, Tls
import ssl

APP_DIR = Path("/opt/printer-emulator")
CONFIG_DIR = Path("/etc/printer-emulator")
CONFIG_FILE = CONFIG_DIR / "config.json"
JOBS_DIR = Path("/var/spool/cups-pdf/ANONYMOUS")

DEFAULT_CONFIG = {
    "appliance_name": "los-printer",
    "printer_name": "LOS_Printer",
    "printer_location": "VirtualBox host-only lab",
    "dc_ip": "10.10.10.10",
    "dc_hostname": "hermanos-dc",
    "dns_domain": "lospollos.local",
    "netbios_domain": "LOSPOLLOS",
    "ad_username": "svc_printer",
    "ad_password": "",
    "ldap_scheme": "ldap",
    "ldap_port": 389,
    "ldap_base_dn": "DC=lospollos,DC=local"
}

app = Flask(__name__)
app.secret_key = "isolated-lab-printer-emulator"

PAGE = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Linux Printer Emulator</title>
<style>
body { font-family: Arial, sans-serif; background:#f4f6f8; margin:0; color:#1f2937; }
header { background:#111827; color:white; padding:18px 28px; }
main { max-width:1180px; margin:22px auto; padding:0 18px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(330px,1fr)); gap:18px; }
.card { background:white; border:1px solid #d1d5db; border-radius:10px; padding:18px; box-shadow:0 1px 3px rgba(0,0,0,.06); }
label { display:block; font-weight:700; margin-top:12px; }
input, select { width:100%; box-sizing:border-box; padding:9px; margin-top:5px; border:1px solid #9ca3af; border-radius:6px; }
button { margin-top:14px; padding:10px 14px; border:0; border-radius:6px; cursor:pointer; font-weight:700; }
.primary { background:#2563eb; color:white; }
.secondary { background:#374151; color:white; }
.danger { background:#b91c1c; color:white; }
pre { white-space:pre-wrap; background:#111827; color:#e5e7eb; padding:12px; border-radius:7px; min-height:70px; }
.flash { padding:10px 14px; border-radius:6px; margin-bottom:12px; background:#dbeafe; border:1px solid #93c5fd; }
.small { font-size:.9rem; color:#4b5563; }
table { width:100%; border-collapse:collapse; }
td,th { text-align:left; border-bottom:1px solid #e5e7eb; padding:8px; }
a { color:#1d4ed8; }
</style>
</head>
<body>
<header>
  <h1>Linux Network Printer Emulator</h1>
  <div>IPP/CUPS-PDF + LDAP simple bind + Samba/Winbind NTLMv2</div>
</header>
<main>
{% with messages = get_flashed_messages() %}
  {% for message in messages %}<div class="flash">{{ message }}</div>{% endfor %}
{% endwith %}

<div class="grid">
<section class="card">
<h2>Appliance and printer</h2>
<form method="post" action="{{ url_for('save_config') }}">
<label>Appliance hostname</label>
<input name="appliance_name" value="{{ cfg.appliance_name }}" required>

<label>Printer queue name</label>
<input name="printer_name" value="{{ cfg.printer_name }}" required>

<label>Printer location</label>
<input name="printer_location" value="{{ cfg.printer_location }}">

<h2>Active Directory / LDAP</h2>
<label>Domain controller IP</label>
<input name="dc_ip" value="{{ cfg.dc_ip }}" placeholder="10.10.10.10" required>

<label>Domain controller hostname</label>
<input name="dc_hostname" value="{{ cfg.dc_hostname }}" placeholder="DC01" required>

<label>DNS domain</label>
<input name="dns_domain" value="{{ cfg.dns_domain }}" placeholder="lab.local" required>

<label>NetBIOS domain</label>
<input name="netbios_domain" value="{{ cfg.netbios_domain }}" placeholder="LAB" maxlength="15" required>

<label>AD service / join username</label>
<input name="ad_username" value="{{ cfg.ad_username }}" placeholder="svc_printer" required>

<label>AD password</label>
<input type="password" name="ad_password" value="" placeholder="{% if password_saved %}Stored; leave blank to retain{% else %}Enter password{% endif %}">
<div class="small">The password is masked in the browser. The lab appliance stores it in /etc/printer-emulator/config.json with mode 0600.</div>

<label>LDAP transport</label>
<select name="ldap_scheme">
<option value="ldap" {% if cfg.ldap_scheme == 'ldap' %}selected{% endif %}>LDAP / TCP 389</option>
<option value="ldaps" {% if cfg.ldap_scheme == 'ldaps' %}selected{% endif %}>LDAPS / TCP 636 (certificate validation disabled)</option>
</select>

<label>LDAP port</label>
<input type="number" name="ldap_port" value="{{ cfg.ldap_port }}" min="1" max="65535">

<label>LDAP base DN</label>
<input name="ldap_base_dn" value="{{ cfg.ldap_base_dn }}" placeholder="DC=lab,DC=local">

<button class="primary" type="submit">Save configuration</button>
</form>
</section>

<section class="card">
<h2>Apply and test</h2>
<form method="post" action="{{ url_for('apply_printer') }}">
<button class="secondary" type="submit">Create / update virtual printer</button>
</form>

<form method="post" action="{{ url_for('test_ldap') }}">
<button class="secondary" type="submit">Test stored LDAP service bind</button>
</form>

<form method="post" action="{{ url_for('join_domain') }}">
<button class="primary" type="submit">Join / repair NTLM domain membership</button>
</form>

<h3>Test a domain user through NTLMv2</h3>
<form method="post" action="{{ url_for('test_ntlm') }}">
<label>Username</label>
<input name="test_username" placeholder="dot" required>
<label>Password</label>
<input type="password" name="test_password" required>
<button class="secondary" type="submit">Test NTLM authentication</button>
</form>

<h3>Current status</h3>
<pre>{{ status }}</pre>

<p><strong>IPP URL:</strong><br>
<code>ipp://{{ request.host.split(':')[0] }}:631/printers/{{ cfg.printer_name }}</code></p>
<p><strong>CUPS page:</strong><br>
<code>http://{{ request.host.split(':')[0] }}:631/printers/{{ cfg.printer_name }}</code></p>
<p><strong>SMB printer path:</strong><br>
<code>\\{{ cfg.appliance_name }}\{{ cfg.printer_name }}</code></p>
</section>

<section class="card">
<h2>Captured print jobs</h2>
{% if jobs %}
<table>
<tr><th>File</th><th>Size</th><th>Action</th></tr>
{% for job in jobs %}
<tr><td>{{ job.name }}</td><td>{{ job.size }}</td><td><a href="{{ url_for('download_job', filename=job.name) }}">Download</a></td></tr>
{% endfor %}
</table>
<form method="post" action="{{ url_for('clear_jobs') }}">
<button class="danger" type="submit">Delete captured jobs</button>
</form>
{% else %}
<p>No PDF jobs found in {{ jobs_dir }}.</p>
{% endif %}
</section>
</div>
</main>
</body>
</html>
"""

def run_command(args, *, input_text=None, env=None, timeout=45):
    result = subprocess.run(
        args,
        input=input_text,
        text=True,
        capture_output=True,
        timeout=timeout,
        env=env,
        check=False
    )
    output = (result.stdout or "") + (result.stderr or "")
    return result.returncode, output.strip()

def load_config():
    cfg = DEFAULT_CONFIG.copy()
    try:
        cfg.update(json.loads(CONFIG_FILE.read_text()))
    except (FileNotFoundError, json.JSONDecodeError):
        pass
    return cfg

def save_config_data(cfg):
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    tmp = CONFIG_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(cfg, indent=2))
    os.chmod(tmp, 0o600)
    tmp.replace(CONFIG_FILE)

def validate_config(cfg):
    try:
        ipaddress.ip_address(cfg["dc_ip"])
    except ValueError as exc:
        raise ValueError("Invalid domain controller IP address.") from exc

    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", cfg["dc_hostname"]):
        raise ValueError("Invalid domain controller hostname.")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9.-]{0,252}", cfg["dns_domain"]):
        raise ValueError("Invalid DNS domain.")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,15}", cfg["netbios_domain"]):
        raise ValueError("NetBIOS domain must be 1-15 letters, numbers, underscores, or hyphens.")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,62}", cfg["appliance_name"]):
        raise ValueError("Invalid appliance hostname.")
    if not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", cfg["printer_name"]):
        raise ValueError("Printer name may contain letters, numbers, underscores, and hyphens.")
    if not cfg["ad_username"] or len(cfg["ad_username"]) > 128:
        raise ValueError("Invalid AD username.")
    port = int(cfg["ldap_port"])
    if not 1 <= port <= 65535:
        raise ValueError("Invalid LDAP port.")

def config_from_form(existing):
    cfg = existing.copy()
    for field in (
        "appliance_name", "printer_name", "printer_location", "dc_ip",
        "dc_hostname", "dns_domain", "netbios_domain", "ad_username",
        "ldap_scheme", "ldap_base_dn"
    ):
        cfg[field] = request.form.get(field, "").strip()
    cfg["netbios_domain"] = cfg["netbios_domain"].upper()
    cfg["dns_domain"] = cfg["dns_domain"].lower()
    cfg["dc_hostname"] = cfg["dc_hostname"].upper()
    cfg["ldap_port"] = int(request.form.get("ldap_port", "389"))
    supplied_password = request.form.get("ad_password", "")
    if supplied_password:
        cfg["ad_password"] = supplied_password
    validate_config(cfg)
    return cfg

def derive_base_dn(domain):
    return ",".join(f"DC={part}" for part in domain.split(".") if part)

def write_hosts_and_resolver(cfg):
    hosts = Path("/etc/hosts")
    lines = hosts.read_text().splitlines() if hosts.exists() else []
    lines = [line for line in lines if "# printer-emulator-dc" not in line]
    fqdn = f'{cfg["dc_hostname"]}.{cfg["dns_domain"]}'
    lines.append(f'{cfg["dc_ip"]} {cfg["dc_hostname"]} {fqdn} # printer-emulator-dc')
    hosts.write_text("\n".join(lines) + "\n")

    Path("/etc/resolv.conf").write_text(
        f'search {cfg["dns_domain"]}\n'
        f'nameserver {cfg["dc_ip"]}\n'
        'options timeout:1 attempts:2\n'
    )

    run_command(["hostnamectl", "set-hostname", cfg["appliance_name"]])

def write_samba_config(cfg):
    spool = Path("/var/spool/samba")
    spool.mkdir(parents=True, exist_ok=True)
    os.chmod(spool, 0o1777)

    content = f"""[global]
    workgroup = {cfg["netbios_domain"]}
    realm = {cfg["dns_domain"].upper()}
    security = domain
    server role = member server
    netbios name = {cfg["appliance_name"].upper()}
    password server = {cfg["dc_hostname"]}

    client min protocol = SMB2
    client ntlmv2 auth = yes
    ntlm auth = ntlmv2-only
    client use spnego = yes

    winbind use default domain = yes
    winbind enum users = yes
    winbind enum groups = yes
    winbind refresh tickets = no

    idmap config * : backend = tdb
    idmap config * : range = 3000-7999
    idmap config {cfg["netbios_domain"]} : backend = rid
    idmap config {cfg["netbios_domain"]} : range = 10000-999999

    template shell = /usr/sbin/nologin
    dns proxy = no
    name resolve order = host bcast

    printing = cups
    printcap name = cups
    load printers = yes

[printers]
    comment = Virtual CUPS Printers
    browseable = no
    printable = yes
    guest ok = yes
    path = /var/spool/samba
"""
    Path("/etc/samba/smb.conf").write_text(content)
    code, output = run_command(["testparm", "-s"])
    if code != 0:
        raise RuntimeError(f"Samba configuration validation failed:\n{output}")

def status_text():
    checks = [
        ("CUPS", ["systemctl", "is-active", "cups"]),
        ("Winbind", ["systemctl", "is-active", "winbind"]),
        ("Samba", ["systemctl", "is-active", "smbd"]),
        ("Winbind ping", ["wbinfo", "-p"]),
        ("Machine trust", ["wbinfo", "-t"]),
        ("Printer", ["lpstat", "-p"])
    ]
    lines = []
    for label, cmd in checks:
        try:
            code, output = run_command(cmd, timeout=8)
            lines.append(f"{label}: {'OK' if code == 0 else 'FAIL'}")
            if output:
                lines.append(f"  {output}")
        except Exception as exc:
            lines.append(f"{label}: ERROR - {exc}")
    return "\n".join(lines)

def list_jobs():
    jobs = []
    if JOBS_DIR.exists():
        for item in sorted(JOBS_DIR.glob("*.pdf"), key=lambda p: p.stat().st_mtime, reverse=True):
            size = item.stat().st_size
            jobs.append({"name": item.name, "size": f"{size / 1024:.1f} KiB"})
    return jobs

@app.get("/")
def index():
    cfg = load_config()
    return render_template_string(
        PAGE,
        cfg=cfg,
        password_saved=bool(cfg.get("ad_password")),
        status=status_text(),
        jobs=list_jobs(),
        jobs_dir=str(JOBS_DIR)
    )

@app.post("/save")
def save_config():
    try:
        cfg = config_from_form(load_config())
        if not cfg.get("ldap_base_dn"):
            cfg["ldap_base_dn"] = derive_base_dn(cfg["dns_domain"])
        save_config_data(cfg)
        flash("Configuration saved. Password remains masked in the interface.")
    except Exception as exc:
        flash(f"Configuration error: {exc}")
    return redirect(url_for("index"))

@app.post("/printer/apply")
def apply_printer():
    cfg = load_config()
    try:
        validate_config(cfg)
        code, models = run_command(["lpinfo", "-m"])
        if code != 0:
            raise RuntimeError(models)
        model = None
        for line in models.splitlines():
            if "CUPS-PDF" in line.upper():
                model = line.split()[0]
                break
        if not model:
            raise RuntimeError("CUPS-PDF model was not found. Confirm printer-driver-cups-pdf is installed.")

        run_command(["lpadmin", "-x", cfg["printer_name"]])
        code, output = run_command([
            "lpadmin", "-p", cfg["printer_name"], "-E",
            "-v", "cups-pdf:/",
            "-m", model,
            "-D", "Virtual Lab Network Printer",
            "-L", cfg.get("printer_location", ""),
            "-o", "printer-is-shared=true"
        ])
        if code != 0:
            raise RuntimeError(output)

        run_command(["cupsctl", "--share-printers", "--remote-any"])
        run_command(["systemctl", "restart", "cups"])
        flash(f'Printer "{cfg["printer_name"]}" created and shared over IPP and Samba.')
    except Exception as exc:
        flash(f"Printer configuration failed: {exc}")
    return redirect(url_for("index"))

@app.post("/ldap/test")
def test_ldap():
    cfg = load_config()
    try:
        validate_config(cfg)
        if not cfg.get("ad_password"):
            raise RuntimeError("No stored AD password.")
        use_ssl = cfg.get("ldap_scheme") == "ldaps"
        tls = Tls(validate=ssl.CERT_NONE) if use_ssl else None
        server = Server(
            cfg["dc_ip"],
            port=int(cfg["ldap_port"]),
            use_ssl=use_ssl,
            tls=tls,
            get_info=ALL,
            connect_timeout=8
        )
        user = cfg["ad_username"]
        if "\\" not in user and "@" not in user:
            user = f'{user}@{cfg["dns_domain"]}'
        conn = Connection(
            server,
            user=user,
            password=cfg["ad_password"],
            authentication=SIMPLE,
            auto_bind=True,
            receive_timeout=10
        )
        base_dn = cfg.get("ldap_base_dn") or derive_base_dn(cfg["dns_domain"])
        conn.search(base_dn, "(objectClass=domain)", attributes=["distinguishedName"])
        conn.unbind()
        flash(f"LDAP simple bind succeeded as {user}.")
    except Exception as exc:
        flash(f"LDAP bind failed: {exc}")
    return redirect(url_for("index"))

@app.post("/domain/join")
def join_domain():
    cfg = load_config()
    try:
        validate_config(cfg)
        if not cfg.get("ad_password"):
            raise RuntimeError("No stored AD password.")

        write_hosts_and_resolver(cfg)
        write_samba_config(cfg)

        with tempfile.NamedTemporaryFile("w", delete=False, prefix="printer-auth-", dir="/run") as handle:
            handle.write(f'username = {cfg["ad_username"]}\n')
            handle.write(f'password = {cfg["ad_password"]}\n')
            handle.write(f'domain = {cfg["netbios_domain"]}\n')
            auth_file = handle.name
        os.chmod(auth_file, 0o600)

        try:
            code, output = run_command([
                "net", "rpc", "join", "member",
                "-S", cfg["dc_hostname"],
                "-I", cfg["dc_ip"],
                "-A", auth_file,
                "--use-kerberos=off"
            ], timeout=60)
        finally:
            Path(auth_file).unlink(missing_ok=True)

        if code != 0:
            raise RuntimeError(output)

        run_command(["systemctl", "restart", "winbind"])
        run_command(["systemctl", "restart", "smbd"])
        code, trust = run_command(["wbinfo", "-t"], timeout=15)
        if code != 0:
            raise RuntimeError(f"Join command completed but trust validation failed: {trust}")

        flash(f'Joined {cfg["netbios_domain"]} using RPC/NTLM. {trust}')
    except Exception as exc:
        flash(f"Domain join failed: {exc}")
    return redirect(url_for("index"))

@app.post("/ntlm/test")
def test_ntlm():
    cfg = load_config()
    username = request.form.get("test_username", "").strip()
    password = request.form.get("test_password", "")
    try:
        if not username or not password:
            raise RuntimeError("Username and password are required.")
        code, output = run_command([
            "ntlm_auth",
            f'--domain={cfg["netbios_domain"]}',
            f'--username={username}'
        ], input_text=password + "\n", timeout=15)
        if code != 0:
            raise RuntimeError(output or "Access denied")
        flash(f"NTLM authentication succeeded for {cfg['netbios_domain']}\\{username}: {output}")
    except Exception as exc:
        flash(f"NTLM authentication failed: {exc}")
    return redirect(url_for("index"))

@app.get("/jobs/<path:filename>")
def download_job(filename):
    return send_from_directory(JOBS_DIR, filename, as_attachment=True)

@app.post("/jobs/clear")
def clear_jobs():
    count = 0
    if JOBS_DIR.exists():
        for item in JOBS_DIR.glob("*.pdf"):
            item.unlink(missing_ok=True)
            count += 1
    flash(f"Deleted {count} captured print job(s).")
    return redirect(url_for("index"))

if __name__ == "__main__":
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    JOBS_DIR.mkdir(parents=True, exist_ok=True)
    app.run(host="0.0.0.0", port=8080, debug=False)
