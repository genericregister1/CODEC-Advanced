---
id: LAB-01-QUICK
title: LAB-01 Quick Reference
type: lab-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-18
tags: [file-transfer, http, scp, smb, integrity]
lab: LAB-01
modules: [M02]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# LAB-01 — File Transfer Quick Reference

> [!warning] Authorized benign files only
> Use only the supplied M02 files and assigned systems. Transfer and verify them; do not execute script-shaped or binary files.

## Environment

| System | Hostname | Address | LAB-01 credential |
|---|---|---:|---|
| Kali | deployment hostname | `10.10.8.1/24` | existing Kali account |
| Ubuntu 20.04 | `ubu-ws` | `10.10.8.10/24` | `ubuntu` / `ubuntu` |
| Windows 10 Pro | `WINDOWS-TRANSFER` | `10.10.8.20/24` | `windows` / `windows` |
| Temporary Kali SMB/FTP service | N/A | `10.10.8.1` | `ubuntu` / `ubuntu` |

```text
Network: 10.10.8.0/24
Gateway: none
DNS:     none
Internet: none
```

Do not assume a fixed host-only adapter name. Verify the interface that carries `10.10.8.1/24`.

## First Contact

Run checks when first interacting with a host, service, or port—not before every transfer.

Kali:

```bash
ip -brief address
ip route get 10.10.8.10
ping -c 2 10.10.8.10
ping -c 2 10.10.8.20
```

Ubuntu:

```bash
hostname
ip -brief address
ip route get 10.10.8.1
```

Windows:

```powershell
hostname
Get-NetIPConfiguration
Test-Connection 10.10.8.1 -Count 2
```

> [!danger] Stop
> Stop when the address, route, destination, file, hash, endpoint-control state, or authorization is not what the exercise specifies.

## Controlled Files

Expected Kali workspace:

```bash
export M02_ROOT="$HOME/CODEC-M02"
ls -l "$M02_ROOT/http"
sha256sum -c "$M02_ROOT/http/SHA256SUMS"
```

Files include:

- `m02-transfer-note.txt`;
- `m02-transfer-sample.bin`;
- benign script-shaped `.ps1` and `.sh` files, transfer only;
- `m02-transfer-bundle.zip`; and
- `SHA256SUMS`.

## Core 1 — Python HTTP Service on Kali

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.1 \
  --directory "$HOME/CODEC-M02/http"
```

Expected:

```text
Serving HTTP on 10.10.8.1 port 8000 (http://10.10.8.1:8000/) ...
```

Keep the terminal visible. Stop with `Ctrl+C` after the HTTP workflows.

## Core 2 — Linux HTTP Download

Ubuntu:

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

Comparable `wget` syntax:

```bash
wget http://10.10.8.1:8000/m02-transfer-note.txt \
  -O ~/CODEC-M02/m02-transfer-note-wget.txt
```

## Core 3 — Windows HTTP Download

Windows PowerShell 5.1:

```powershell
$M02 = 'C:\Users\Public\Documents\CODEC-M02'
New-Item -ItemType Directory -Path $M02 -Force | Out-Null

Invoke-WebRequest -UseBasicParsing `
  -Uri 'http://10.10.8.1:8000/m02-transfer-sample.bin' `
  -OutFile "$M02\m02-transfer-sample.bin"

Get-Item "$M02\m02-transfer-sample.bin" |
  Select-Object FullName,Length

Get-FileHash -Algorithm SHA256 `
  -Path "$M02\m02-transfer-sample.bin"
```

Expected SHA-256:

```text
33BC8AAB40703678C3EBE94D2DD8F2AFFF285DD901F9234E841E4679F8204FD5
```

When the external curl executable is intended:

```powershell
curl.exe --fail --show-error `
  --output "$M02\m02-transfer-note-curl.txt" `
  http://10.10.8.1:8000/m02-transfer-note.txt
```

## Required Demonstration — `certutil`

Instructor demonstration only:

```cmd
certutil.exe -urlcache -split -f http://10.10.8.1:8000/m02-transfer-note.txt C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt
```

Verify with `Get-FileHash`. Do not change user agents, disable security controls, execute the file, or attempt alternate binaries when blocked.

## Core 4 — SCP

Required direction, Kali to Ubuntu:

```bash
ssh ubuntu@10.10.8.10 'mkdir -p /home/ubuntu/CODEC-M02'

scp \
  "$HOME/CODEC-M02/http/m02-transfer-note.txt" \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/
```

Ubuntu validation:

```bash
ls -l /home/ubuntu/CODEC-M02/m02-transfer-note.txt
sha256sum /home/ubuntu/CODEC-M02/m02-transfer-note.txt
```

Reverse pattern:

```bash
scp ubuntu@10.10.8.10:/remote/file /local/destination/
```

Stop and verify identity when an established host key changes. Do not remove known-host entries blindly.

## Core 5 — Authenticated SMB

Kali:

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
sudo impacket-smbserver \
  share \
  "$HOME/CODEC-M02/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

Windows:

```cmd
net use Z: \\10.10.8.1\share /user:ubuntu ubuntu
copy Z:\m02-transfer-bundle.zip C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip
```

Upload a benign student-ID file:

```powershell
$StudentId = 'STUDENT-ID'
$Upload = "$M02\$StudentId-m02-upload.txt"
"$StudentId M02 controlled upload $(Get-Date -Format o)" |
  Set-Content -Encoding UTF8 -Path $Upload
Copy-Item -Path $Upload -Destination 'Z:\'
Get-FileHash -Algorithm SHA256 -Path $Upload
```

Kali validation:

```bash
find "$HOME/CODEC-M02/smb" -maxdepth 1 -type f -ls
sha256sum "$HOME/CODEC-M02/smb/"*-m02-upload.txt
```

Disconnect and stop:

```cmd
net use Z: /delete /y
```

Press `Ctrl+C` in the Impacket terminal, then confirm no temporary listener remains:

```bash
sudo ss -lntp | grep ':445' || echo 'No temporary TCP/445 listener remains'
```

> [!warning] Evidence
> Record authenticated SMB context, but never preserve the password in screenshots or reports.

## Verification

Linux:

```bash
ls -l FILE
file FILE
sha256sum FILE
```

Windows:

```powershell
Get-Item FILE | Select-Object FullName,Length,LastWriteTime
Get-FileHash -Algorithm SHA256 -Path FILE
```

A success message is not enough. Confirm the exact destination and compare against the trusted source hash.

## Troubleshooting Order

```text
Authorization
→ Source file
→ Destination path
→ Tool availability
→ Listener or service state
→ Address and route
→ Port reachability
→ Authentication
→ Permissions
→ Transfer progress
→ File integrity
→ Cleanup
```

State the next check before changing tools.

## Required Cleanup

Kali:

```bash
sudo ss -lntp | grep -E ':(445|8000|8080|8443|2121)\b' || true
```

Ubuntu:

```bash
rm -rf ~/CODEC-M02
```

Windows:

```powershell
net use Z: /delete /y 2>$null
Remove-Item -Recurse -Force 'C:\Users\Public\Documents\CODEC-M02' -ErrorAction SilentlyContinue
```

Follow instructor direction for evidence retention and `baseline` snapshot restoration.

## Optional Expansion

Complete optional workflows are in [[../../02-modules/M02-file-transfers/02-student-notes#15. Optional — Archive Transfer|M02 student notes]]. Optional methods are activated only after core readiness:

- archive transfer;
- Windows SCP;
- Raven HTTP upload;
- Raven plus Stunnel;
- controlled authenticated FTP; and
- base64 text-safe transfer.

Optional does not mean unsupervised. Use the exact instructor-selected workflow and validate integrity and cleanup.
