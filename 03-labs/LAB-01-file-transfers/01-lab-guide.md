---
id: LAB-01-GUIDE
title: LAB-01 Lab Guide
type: lab-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [file-transfer, lab-01, m02, backend, validation]
lab: LAB-01
modules: [M02]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# LAB-01 — File Transfer Lab Guide

## Purpose

LAB-01 provides the isolated environment required by [[../../02-modules/M02-file-transfers/00-module-overview|M02 — File Transfers]]. The lab is designed for fundamentals:

- Python HTTP from Kali to Ubuntu and Windows;
- authenticated SCP between Kali and Ubuntu;
- authenticated temporary SMB between Kali and Windows;
- SHA-256, path, size, permission, evidence, troubleshooting, and cleanup practice;
- one instructor `certutil` demonstration using a benign local file; and
- controlled optional expansion after all students reach core readiness.

This guide does not contain malware, exploit code, public payloads, download-and-execute procedures, sensitive-file movement, evasion workflows, or control-bypass instructions.

## Delivery Classification

| Classification | Methods and content |
|---|---|
| Required core | Decision model; Python HTTP; Linux `curl` with `wget` comparison; Windows PowerShell 5.1 `Invoke-WebRequest` with `curl.exe` comparison; SCP; authenticated SMB; validation; evidence; troubleshooting; cleanup |
| Required demonstration | Benign `certutil` HTTP download and hash verification |
| Optional expansion | Archive transfer; Windows SCP; Raven HTTP upload; Raven behind Stunnel; controlled authenticated FTP; base64 text-safe transfer |
| Reference only | SFTP, BITS, `System.Net.WebClient`, Netcat/Ncat, Bash `/dev/tcp`, OpenSSL streams, alternative persistent HTTP/SMB/FTP servers |
| Excluded | File execution, public payloads, sensitive-file transfer, user-agent modification, control bypass, WebDAV practical configuration, TFTP, RDP redirection, shared folders, administrative shares, pivoting, tunnelling, persistence, and intermediate-host transfer |

Optional infrastructure may remain installed when it does not conflict with the required baseline. It is not part of M02 readiness unless the instructor explicitly activates it.

## 1. Authoritative Environment

### Network

| Item | Required value |
|---|---|
| Hypervisor | Oracle VirtualBox on bare-metal Kali |
| Network type | Host-only |
| Network | `10.10.8.0/24` |
| Netmask | `255.255.255.0` |
| Default gateway | None on the lab path |
| DNS | None on the lab path |
| DHCP | Disabled |
| Internet | None during delivery |
| Snapshots | `baseline` |

The host-only interface name is deployment-specific. Do not hard-code `vboxnet0` or any other name.

### Systems

| System | Hostname | Operating system | Address | Required role |
|---|---|---|---:|---|
| Kali host | deployment hostname | Kali Linux | `10.10.8.1/24` | Source system; temporary HTTP and SMB service host; evidence workspace |
| Ubuntu VM | `ubu-ws` | Ubuntu 20.04 | `10.10.8.10/24` | Linux HTTP client and SSH/SCP endpoint |
| Windows VM | `WINDOWS-TRANSFER` | Windows 10 Pro | `10.10.8.20/24` | Windows HTTP and SMB client; optional OpenSSH endpoint |

### Credentials

| Context | Username | Password | Control |
|---|---|---|---|
| Ubuntu VM | `ubuntu` | `ubuntu` | Disposable LAB-01 account; do not reuse |
| Windows VM | `windows` | `windows` | Disposable fixed-image account; do not reuse |
| Temporary Kali SMB/FTP service | `ubuntu` | `ubuntu` | Service credential only; not a Kali OS account |

Do not preserve passwords in evidence or student screenshots.

## 2. Deployment Variable

Set the interface variable to the interface that carries `10.10.8.1/24`:

```bash
export LAB_IFACE="$(ip -o -4 addr show | awk '$4 ~ /^10\.10\.8\.30\// {print $2; exit}')"
printf 'LAB_IFACE=%s\n' "$LAB_IFACE"
ip -brief address show "$LAB_IFACE"
ip route get 10.10.8.10
```

Expected conditions:

- `LAB_IFACE` is not empty;
- the interface has `10.10.8.1/24`;
- the route to `10.10.8.10` and `10.10.8.20` uses that interface; and
- the lab path has no gateway or external DNS.

If the address is absent, resolve deployment configuration before starting a listener.

## 3. Required Kali Tooling

Validate availability:

```bash
python3 --version
curl --version | head -1
wget --version | head -1
ssh -V
impacket-smbserver -h | head
sha256sum --version | head -1
```

Optional packages are validated only when selected:

```bash
raven -h | head
python3 -m pyftpdlib -h | head
openssl version
stunnel4 -version 2>&1 | head
```

Preferred package installation during image preparation:

```bash
sudo apt update
sudo apt install -y \
  python3 \
  curl \
  wget \
  openssh-client \
  impacket-scripts \
  raven \
  stunnel4 \
  python3-pyftpdlib \
  openssl
```

Package installation occurs during backend preparation, not during the timed student practical. Remove temporary NAT before creating the final `baseline` snapshot.

## 4. Required Ubuntu State

### Address and route

Use the fixed image’s approved network configuration. Validate:

```bash
hostname
ip -brief address
ip route
```

Required:

```text
Hostname: ubu-ws
Address:  10.10.8.10/24
Gateway:  none
DNS:      none
```

### SSH service

```bash
sudo systemctl enable ssh
sudo systemctl start ssh
sudo systemctl is-active ssh
sudo ss -lntp | grep ':22'
```

Confirm the disposable account and destination:

```bash
id ubuntu
sudo -u ubuntu mkdir -p /home/ubuntu/CODEC-M02
sudo chown ubuntu:ubuntu /home/ubuntu/CODEC-M02
```

Validate from Kali:

```bash
ssh ubuntu@10.10.8.10 'hostname; id; test -d /home/ubuntu/CODEC-M02 && echo READY'
```

## 5. Required Windows State

### Address and shell

Validate in PowerShell:

```powershell
hostname
Get-NetIPConfiguration
$PSVersionTable.PSVersion
Get-Command curl.exe, certutil.exe | Select-Object Name,Source
```

Required:

```text
Hostname: WINDOWS-TRANSFER
Address:  10.10.8.20/24
Gateway:  none
DNS:      none
Windows PowerShell: 5.1
```

### M02 workspace

```powershell
$M02 = 'C:\Users\Public\Documents\CODEC-M02'
New-Item -ItemType Directory -Path $M02 -Force | Out-Null
Get-Item $M02
```

### OpenSSH optional state

The fixed image includes OpenSSH client and server, but Windows SCP is optional.

```powershell
Get-WindowsCapability -Online |
  Where-Object Name -like 'OpenSSH*' |
  Select-Object Name,State
Get-Service sshd -ErrorAction SilentlyContinue
```

Do not alter optional-feature state during the timed practical. Validate it before delivery.

### Endpoint protection

Endpoint protection remains enabled in the approved configuration. Controlled files are benign. Any unexpected alert is a stop condition; students do not disable protection or attempt an alternate bypass.

## 6. Controlled Exercise Package

Authoritative source:

```text
02-modules/M02-file-transfers/assets/exercise-files/
```

Files:

| File | Purpose |
|---|---|
| `m02-transfer-note.txt` | Small text transfer and content check |
| `m02-transfer-sample.bin` | Deterministic binary transfer and size/hash check |
| `m02-transfer-script.ps1` | Benign script-shaped file; transfer only |
| `m02-transfer-script.sh` | Benign script-shaped file; transfer only |
| `m02-transfer-bundle.zip` | Optional archive workflow |
| `SHA256SUMS` | Trusted source hash manifest |
| `README.txt` | Package safety and purpose |

Prepare Kali workspace:

```bash
export M02_ROOT="$HOME/CODEC-M02"
mkdir -p "$M02_ROOT"/{http,smb,ftp,uploads,received,evidence,certs}
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/http/"
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/smb/"
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/ftp/"
sha256sum -c "$M02_ROOT/http/SHA256SUMS"
```

Do not replace controlled files with public scripts, offensive payloads, real credentials, or sensitive system files.

## 7. Core HTTP Service

Start on Kali:

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.1 \
  --directory "$HOME/CODEC-M02/http"
```

Validate in another Kali terminal:

```bash
ss -lntp | grep '10.10.8.1:8000'
curl --fail --show-error \
  http://10.10.8.1:8000/m02-transfer-note.txt \
  --output /tmp/m02-http-smoke.txt
sha256sum /tmp/m02-http-smoke.txt
rm -f /tmp/m02-http-smoke.txt
```

The service must:

- bind only to `10.10.8.1`;
- serve only the controlled directory;
- log Ubuntu and Windows requests; and
- stop with `Ctrl+C` after HTTP activity.

Python HTTP is a temporary development server for the isolated lab, not a persistent service.

## 8. Linux HTTP Validation

On Ubuntu:

```bash
mkdir -p ~/CODEC-M02
curl --fail --show-error --location \
  http://10.10.8.1:8000/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note.txt

ls -l ~/CODEC-M02/m02-transfer-note.txt
file ~/CODEC-M02/m02-transfer-note.txt
sha256sum ~/CODEC-M02/m02-transfer-note.txt
```

Expected SHA-256:

```text
4060fb0093bdf6713b5e8e638045d2bec1a3c84b006e5c7eb89f0dfd35eeeda7
```

Comparison command:

```bash
wget http://10.10.8.1:8000/m02-transfer-note.txt \
  -O ~/CODEC-M02/m02-transfer-note-wget.txt
```

Do not require a second complete evidence record for the `wget` comparison.

## 9. Windows HTTP Validation

Windows PowerShell 5.1:

```powershell
$M02 = 'C:\Users\Public\Documents\CODEC-M02'
New-Item -ItemType Directory -Path $M02 -Force | Out-Null

Invoke-WebRequest -UseBasicParsing `
  -Uri 'http://10.10.8.1:8000/m02-transfer-sample.bin' `
  -OutFile "$M02\m02-transfer-sample.bin"

Get-Item "$M02\m02-transfer-sample.bin" |
  Select-Object FullName,Length,LastWriteTime

Get-FileHash -Algorithm SHA256 `
  -Path "$M02\m02-transfer-sample.bin"
```

Expected SHA-256:

```text
33BC8AAB40703678C3EBE94D2DD8F2AFFF285DD901F9234E841E4679F8204FD5
```

Validate external curl syntax separately:

```powershell
curl.exe --fail --show-error `
  --output "$M02\m02-transfer-note-curl.txt" `
  http://10.10.8.1:8000/m02-transfer-note.txt
```

The `curl.exe` spelling avoids Windows PowerShell 5.1 alias ambiguity.

## 10. Required `certutil` Demonstration

Instructor system only, using the benign local file:

```cmd
certutil.exe -urlcache -split -f http://10.10.8.1:8000/m02-transfer-note.txt C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt
```

Verify:

```powershell
Get-FileHash -Algorithm SHA256 `
  'C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt'
```

Brief:

- `certutil.exe` is a native certificate-management utility;
- native utilities remain observable and policy-controlled;
- successful download does not replace destination and integrity verification;
- students do not change user agents, disable controls, execute the file, or attempt another native binary when blocked.

If the image or endpoint control prevents the demonstration, use the prepared fallback output and record the limitation.

## 11. Core SCP Validation

Required direction: Kali to Ubuntu.

```bash
ssh ubuntu@10.10.8.10 'mkdir -p /home/ubuntu/CODEC-M02'

scp \
  "$HOME/CODEC-M02/http/m02-transfer-note.txt" \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/

ssh ubuntu@10.10.8.10 \
  'ls -l /home/ubuntu/CODEC-M02/m02-transfer-note.txt && sha256sum /home/ubuntu/CODEC-M02/m02-transfer-note.txt'
```

Reverse-direction validation:

```bash
scp \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/m02-transfer-note.txt \
  "$HOME/CODEC-M02/received/m02-transfer-note-from-ubuntu.txt"

sha256sum "$HOME/CODEC-M02/received/m02-transfer-note-from-ubuntu.txt"
```

Students independently perform the required direction. The reverse is demonstrated or practised when time permits.

Host-key changes are identity questions. Do not train students to remove known-host records without verification.

## 12. Core Authenticated SMB Validation

Ensure TCP/445 is available:

```bash
sudo ss -lntp | grep ':445' || true
sudo systemctl stop smbd nmbd 2>/dev/null || true
```

Start foreground Impacket SMB:

```bash
sudo impacket-smbserver \
  share \
  "$HOME/CODEC-M02/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

Windows connect:

```cmd
net use Z: \\10.10.8.1\share /user:ubuntu ubuntu
```

Download:

```cmd
copy Z:\m02-transfer-bundle.zip C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip
```

Validate:

```powershell
Get-FileHash -Algorithm SHA256 `
  'C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip'
```

Expected SHA-256:

```text
DB11800E3BC24C2E821CAA94D013DB6216A777C98BC6580EE353E0EEBB68E2F0
```

Create and upload a benign student-ID file:

```powershell
$StudentId = 'STUDENT-ID'
$Upload = "C:\Users\Public\Documents\CODEC-M02\$StudentId-m02-upload.txt"
"$StudentId M02 controlled upload $(Get-Date -Format o)" |
  Set-Content -Encoding UTF8 -Path $Upload
Copy-Item -Path $Upload -Destination 'Z:\'
Get-FileHash -Algorithm SHA256 -Path $Upload
```

Validate on Kali:

```bash
find "$HOME/CODEC-M02/smb" \
  -maxdepth 1 \
  -type f \
  -name '*-m02-upload.txt' \
  -ls

sha256sum "$HOME/CODEC-M02/smb/"*-m02-upload.txt
```

Disconnect and stop:

```cmd
net use Z: /delete /y
```

Press `Ctrl+C` in the Impacket terminal, then:

```bash
sudo ss -lntp | grep ':445' || echo 'No temporary TCP/445 listener remains'
```

## 13. Required Troubleshooting Cases

Use controlled faults only.

| Fault | Expected symptom | Expected next checks | Safe correction |
|---|---|---|---|
| Wrong source address | timeout/refused | authorization, address, route | correct after verifying assigned address |
| Service stopped | connection refused | listener state and bind address | start approved service |
| Wrong HTTP filename | 404 | URL and served directory | correct exact filename |
| Destination absent | transfer error or unexpected placement | destination path and permissions | create approved directory |
| SSH credential error | permission denied | account, password, destination ownership | use disposable account and approved path |
| SMB stale mapping | system error 1219 | existing approved mappings | remove stale mapping and reconnect |
| TCP/445 conflict | Impacket bind failure | listener owner | stop only the approved conflicting service |
| Hash mismatch | file exists but differs | source manifest, size, partial/wrong file | stop, remove suspect copy, verify source, repeat when directed |
| Endpoint alert | control notification/block | file identity and approved action | stop, preserve minimum evidence, notify cadre |

Students state the next check before changing commands. Random tool switching is not acceptable troubleshooting.

## 14. Evidence and Readiness

Use [[../../04-assessments/reporting/lightweight-evidence-report|the lightweight evidence report]]. The independent record contains:

- source and destination;
- exact path;
- file direction and connection direction;
- method and service context;
- authentication context without a secret;
- exact command/action;
- result, size, and SHA-256;
- observation and interpretation;
- limitation, corrective action, and material assistance where applicable;
- cleanup; and
- final state.

Every student completes guided HTTP, SCP, and SMB. The independent check requires one cross-platform HTTP transfer and one authenticated workflow selected from SCP or SMB.

## 15. Optional — Archive Transfer

Use the controlled archive only.

Linux listing and extraction:

```bash
unzip -l "$HOME/CODEC-M02/http/m02-transfer-bundle.zip"
mkdir -p "$HOME/CODEC-M02/received/archive"
unzip "$HOME/CODEC-M02/http/m02-transfer-bundle.zip" \
  -d "$HOME/CODEC-M02/received/archive"
find "$HOME/CODEC-M02/received/archive" -maxdepth 1 -type f -ls
```

Windows listing/extraction:

```powershell
Get-FileHash -Algorithm SHA256 "$M02\m02-transfer-bundle.zip"
Expand-Archive -Path "$M02\m02-transfer-bundle.zip" `
  -DestinationPath "$M02\extracted" -Force
Get-ChildItem "$M02\extracted"
```

List contents before extraction and use a controlled destination.

## 16. Optional — Windows SCP

Validate OpenSSH state before delivery.

Kali to Windows:

```bash
scp \
  "$HOME/CODEC-M02/http/m02-transfer-note.txt" \
  windows@10.10.8.20:'C:/Users/Public/Documents/CODEC-M02/'
```

Windows to Ubuntu:

```powershell
scp.exe "$M02\m02-transfer-note.txt" `
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/
```

Confirm path syntax, service/account mapping, host identity, and hashes on the fixed image.

## 17. Optional — Raven HTTP Upload

Raven adds an upload receiver to the HTTP model.

Kali:

```bash
raven 10.10.8.1 8080 \
  --allowed-ip 10.10.8.20 \
  --upload-dir "$HOME/CODEC-M02/uploads" \
  --organize-uploads
```

Windows:

```powershell
curl.exe --fail --show-error `
  -F "file=@C:\Users\Public\Documents\CODEC-M02\m02-transfer-note.txt" `
  http://10.10.8.1:8080/
```

Kali validation:

```bash
find "$HOME/CODEC-M02/uploads" -type f -ls
sha256sum "$(find "$HOME/CODEC-M02/uploads" -type f -name 'm02-transfer-note.txt' -print -quit)"
```

The installed Raven multipart field must be smoke-tested before delivery. The current workflow expects `file`. Do not download an external upload helper.

## 18. Optional — Raven Behind Stunnel

Raven provides HTTP upload. Stunnel provides the TLS layer.

Create a short-lived self-signed lab certificate:

```bash
mkdir -p "$HOME/CODEC-M02/certs"
openssl req -x509 -newkey rsa:2048 -nodes -sha256 -days 7 \
  -keyout "$HOME/CODEC-M02/certs/raven.key" \
  -out "$HOME/CODEC-M02/certs/raven.crt" \
  -subj '/CN=10.10.8.1'
cat "$HOME/CODEC-M02/certs/raven.key" \
    "$HOME/CODEC-M02/certs/raven.crt" \
  > "$HOME/CODEC-M02/certs/raven.pem"
chmod 600 "$HOME/CODEC-M02/certs/raven.pem"
```

Run Raven locally:

```bash
raven 127.0.0.1 8080 \
  --upload-dir "$HOME/CODEC-M02/uploads" \
  --organize-uploads
```

Stunnel configuration:

```bash
cat > /tmp/m02-raven-stunnel.conf <<EOF_STUNNEL
foreground = yes
pid =

[raven-https]
accept = 10.10.8.1:8443
connect = 127.0.0.1:8080
cert = $HOME/CODEC-M02/certs/raven.pem
EOF_STUNNEL

stunnel4 /tmp/m02-raven-stunnel.conf
```

Controlled upload:

```powershell
curl.exe --fail --show-error -k `
  -F "file=@C:\Users\Public\Documents\CODEC-M02\m02-transfer-note.txt" `
  https://10.10.8.1:8443/
```

`-k` is permitted only for this known, isolated self-signed exercise. It is not a normal trust model. Stop both processes and remove temporary certificate/configuration material when directed.

## 19. Optional — Controlled Authenticated FTP

Normal FTP does not protect credentials or content. Use only on the isolated network.

Kali:

```bash
python3 -m pyftpdlib \
  --interface 10.10.8.1 \
  --port 2121 \
  --directory "$HOME/CODEC-M02/ftp" \
  --username ubuntu \
  --password ubuntu \
  --write
```

Linux download:

```bash
curl --fail --show-error \
  --user ubuntu:ubuntu \
  ftp://10.10.8.1:2121/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note-ftp.txt
sha256sum ~/CODEC-M02/m02-transfer-note-ftp.txt
```

Windows download:

```powershell
curl.exe --fail --show-error `
  --user ubuntu:ubuntu `
  --output "$M02\m02-transfer-note-ftp.txt" `
  ftp://10.10.8.1:2121/m02-transfer-note.txt
```

Do not use anonymous writable FTP. Stop the server and remove optional files after validation.

## 20. Optional — Base64 Text-Safe Transfer

Use a small benign file only. Base64 is encoding, not encryption.

Linux:

```bash
base64 -w 0 m02-transfer-note.txt > m02-transfer-note.b64
base64 --decode m02-transfer-note.b64 > m02-transfer-note-decoded.txt
sha256sum m02-transfer-note.txt m02-transfer-note-decoded.txt
```

Windows:

```powershell
$Bytes = [IO.File]::ReadAllBytes("$M02\m02-transfer-note.txt")
$Encoded = [Convert]::ToBase64String($Bytes)
Set-Content -Encoding ASCII -Path "$M02\m02-transfer-note.b64" -Value $Encoded
$Decoded = [Convert]::FromBase64String((Get-Content -Raw "$M02\m02-transfer-note.b64"))
[IO.File]::WriteAllBytes("$M02\m02-transfer-note-decoded.txt", $Decoded)
Get-FileHash -Algorithm SHA256 "$M02\m02-transfer-note-decoded.txt"
```

## 21. Cleanup and Reset

### Kali

Stop all temporary foreground processes. Confirm:

```bash
sudo ss -lntp | grep -E ':(445|8000|8080|8443|2121)\b' || true
rm -f /tmp/m02-raven-stunnel.conf
```

Remove or retain files only according to the evidence plan:

```bash
rm -rf "$HOME/CODEC-M02/uploads"/*
rm -rf "$HOME/CODEC-M02/received"/*
```

### Ubuntu

```bash
rm -rf /home/ubuntu/CODEC-M02
```

### Windows

```powershell
net use Z: /delete /y 2>$null
Remove-Item -Recurse -Force 'C:\Users\Public\Documents\CODEC-M02' -ErrorAction SilentlyContinue
```

### Snapshot

Restore Ubuntu and Windows to `baseline` when directed. Revalidate addressing and required service state after reset.

## 22. Infrastructure-Prevented Fallback

When a required VM or service is unavailable:

1. pair the student temporarily for observable preparation and reasoning;
2. use `02-modules/M02-file-transfers/assets/demonstrations/expected-core-output.txt`;
3. use one controlled scenario from `assets/demonstrations/troubleshooting-scenarios.md`;
4. require method selection, path/direction analysis, hash comparison, and one evidence record;
5. record `Infrastructure prevented observation`; and
6. schedule focused hands-on re-observation when feasible.

Prepared output supports continuity but does not permanently replace feasible practical performance.

## 23. Backend Handover

Backend operators and the rangemaster record:

- actual host-only interface name;
- Kali, Python, curl, OpenSSH, Impacket, Raven, pyftpdlib, OpenSSL, and Stunnel versions;
- Windows build, PowerShell version, `curl.exe`, OpenSSH, `certutil`, and endpoint-control state;
- source file hashes;
- `baseline` snapshot identifiers;
- required HTTP, SCP, and SMB smoke-test results;
- optional-method smoke tests selected for the cohort;
- fallback system availability; and
- known limitations and owner/resolution dates.

Use [[03-validation-checklist|the LAB-01 validation checklist]] as the authoritative handover record.
