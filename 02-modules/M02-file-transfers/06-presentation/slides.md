<!-- slide-id: title -->

# M02 — File Transfers

Select → Transfer → Verify → Document → Clean up

---

<!-- slide-id: purpose -->

## Operational Purpose

Move an **approved file** between authorized systems while preserving:

- scope;
- exact destination;
- integrity;
- evidence; and
- final state.

---

<!-- slide-id: boundary -->

## M02 Boundary

> Transfer and verify only.

- Benign local exercise files
- No public payloads
- No download-and-execute activity
- No disabling or bypassing controls
- No Internet dependency in LAB-01

---

<!-- slide-id: outcomes -->

## Required Outcomes

- HTTP to Linux and Windows
- Authenticated SCP
- Authenticated SMB
- SHA-256 verification
- Systematic troubleshooting
- One complete evidence record
- Cleanup and final-state confirmation

---

<!-- slide-id: roles -->

## File Roles and Connection Roles

![File source, destination, client, service, and direction](assets/roles-and-direction.svg)

---

<!-- slide-id: pull-example -->

## HTTP Pull

```text
Ubuntu client ── request ──▶ Kali HTTP service
Ubuntu file   ◀── response ─ Kali source file
```

Connection direction and file direction are different perspectives.

---

<!-- slide-id: push-example -->

## SMB Upload

```text
Windows source file ───────▶ Kali SMB destination
Windows SMB client ────────▶ Kali SMB service
```

State **relative to which system or service** you mean upload or download.

---

<!-- slide-id: decision-model -->

## Method-Selection Model

![M02 method-selection sequence](assets/decision-model.svg)

---

<!-- slide-id: core-methods -->

## Core Methods

| Method | Best M02 fit | Authentication |
|---|---|---|
| HTTP | Simple cross-platform pull | None in core lab |
| SCP | Encrypted Linux transfer | SSH account |
| SMB | Windows share workflow | Disposable share account |

Prefer the simplest approved method that fits.

---

<!-- slide-id: network-state -->

## LAB-01 Network State

```text
10.10.8.0/24
Gateway: none
DNS:     none
Internet: none
```

Do not assume a fixed host-only interface name. Verify the interface carrying the approved address.

---

<!-- slide-id: listener-control -->

## Temporary Listener Control

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.30 \
  --directory "$HOME/CODEC-M02/http"
```

- Bind only to the approved address.
- Serve only the controlled directory.
- Stop the process after use.

---

<!-- slide-id: linux-http -->

## Linux HTTP Pull

```bash
curl --fail --show-error --location \
  http://10.10.8.30:8000/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note.txt
```

Compare: `wget URL -O DESTINATION`

---

<!-- slide-id: windows-http -->

## Windows HTTP Pull

```powershell
Invoke-WebRequest -UseBasicParsing `
  -Uri 'http://10.10.8.30:8000/m02-transfer-sample.bin' `
  -OutFile "$M02\m02-transfer-sample.bin"
```

Write `curl.exe` explicitly when the external executable is intended.

---

<!-- slide-id: certutil -->

## Required LOTL Demonstration

```cmd
certutil.exe -urlcache -split -f URL DESTINATION
```

- Native does not mean invisible.
- Controls may log or block the action.
- Verification and authorization still apply.
- No evasion or execution follows.

---

<!-- slide-id: scp -->

## Authenticated SCP

```text
scp LOCAL_FILE username@address:/remote/path/
scp username@address:/remote/file LOCAL_PATH
```

Check:

- which path is local;
- which path is remote;
- host identity;
- account and permissions; and
- destination hash.

---

<!-- slide-id: smb -->

## Authenticated SMB

```text
Kali temporary share:  \\10.10.8.30\share
Windows client:        mapped drive or UNC path
```

One authenticated connection can support both download and upload.

Never capture the password in evidence.

---

<!-- slide-id: verification -->

## Successful Command ≠ Verified Transfer

Verify:

- exact path;
- file existence and size;
- type where relevant;
- ownership or permissions where relevant;
- SHA-256; and
- expected versus actual destination.

---

<!-- slide-id: hash-example -->

## Integrity Check

Linux:

```bash
sha256sum FILE
```

Windows:

```powershell
Get-FileHash -Algorithm SHA256 -Path FILE
```

Matching SHA-256 proves content equality at verification time—not authorization, provenance, or safety.

---

<!-- slide-id: evidence -->

## Minimum Sufficient Evidence

- Source and destination
- File and exact path
- Direction and method
- Service/authentication context
- Exact command and result
- Size and SHA-256
- Observation and interpretation
- Cleanup and final state

---

<!-- slide-id: troubleshooting -->

## Troubleshoot Systematically

![Systematic transfer troubleshooting sequence](assets/troubleshooting.svg)

---

<!-- slide-id: stop-conditions -->

## Stop and Escalate

- Unassigned source or destination
- Listener exposed beyond the lab
- Unexpected route or file
- Hash mismatch
- Secret captured in evidence
- Endpoint-control alert
- Target instability
- Uncertain authorization or identity

---

<!-- slide-id: cleanup -->

## Close the Activity

- Stop Python, Impacket, Raven, FTP, or Stunnel
- Disconnect mapped shares
- Remove temporary files as directed
- Preserve approved evidence only
- Confirm no temporary listener remains
- Record final state

---

<!-- slide-id: readiness -->

## M02 Readiness

Can you:

1. select and justify a method;
2. complete HTTP plus an authenticated workflow;
3. verify exact path, size, and SHA-256;
4. diagnose one failure;
5. document the result; and
6. clean up safely?

---

<!-- slide-id: core-summary -->

## Core Summary

```text
Authorize
→ Select
→ Prepare
→ Transfer
→ Verify
→ Evidence
→ Cleanup
→ Final state
```

Four dependable workflows are more valuable than forty memorized commands.

---

<!-- slide-id: optional-boundary -->

## Optional Expansion Boundary

Delivered only after core readiness:

- archive transfer;
- Windows SCP;
- Raven HTTP upload;
- Raven plus Stunnel;
- controlled FTP; and
- base64 text-safe transfer.

---

<!-- slide-id: optional-raven -->

## Optional — Raven

```text
HTTP download:
service exposes file → client requests file

Raven upload:
client submits file → service receives file
```

Raven adds upload capability. Stunnel is the separate optional TLS layer.

---

<!-- slide-id: optional-ftp -->

## Optional — FTP

Useful for protocol and service troubleshooting, but normal FTP does not protect credentials or content.

- Isolated lab only
- Bound address
- Disposable credentials
- One controlled workflow
- Integrity check and cleanup

---

<!-- slide-id: optional-base64 -->

## Optional — Base64

Base64 can carry a small file through a text-safe channel.

> Encoding is not encryption.

It provides no confidentiality and must not be used to hide content or bypass controls.
