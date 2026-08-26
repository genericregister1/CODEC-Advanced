---
id: M02-STUDENT
title: M02 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-26
tags: [file-transfer, http, scp, smb, integrity, evidence, troubleshooting]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 — File Transfers

## Module Overview

File transfer means moving an approved file from one system or location to another. During the course, you may need to move a benign script, tool, archive, evidence file, configuration sample, or other supporting file between Kali, Linux, and Windows systems.

The goal is not to memorize every transfer command. The goal is to choose one method that fits the systems and network, complete the transfer safely, prove the exact file arrived intact, record what happened, and remove temporary services or files.

> [!abstract] M02 operating model
> ```text
> Authorize
> → Identify source and destination
> → Select method and direction
> → Prepare service and paths
> → Transfer
> → Verify destination and SHA-256
> → Record evidence
> → Clean up
> → Confirm final state
> ```

## Learning Objectives

By the end of M02, you should be able to:

- select an approved transfer method from system, network, tool, authentication, and permission constraints;
- run a temporary Python HTTP service on Kali and download from Linux and Windows;
- transfer an approved file between Kali and Ubuntu with SCP;
- transfer an approved file between Kali and Windows with authenticated SMB;
- verify path, size, type, ownership or permissions where relevant, and SHA-256;
- troubleshoot routine failures systematically;
- document one independent transfer using the course evidence model; and
- stop services, disconnect mappings, remove temporary files, and confirm final state.

> [!warning] Transfer and verify only
> Do not execute the script-shaped or binary exercise files in M02. Do not replace them with public payloads or files from the Internet.

## 1. The Six Roles and Questions

Before typing a command, answer six questions.

| Question | Meaning | Example |
|---|---|---|
| What is the source system? | The approved system or location that currently holds the file | Kali at `10.10.8.30` |
| What is the destination system? | The approved system and exact path that must receive the file | Ubuntu `/home/ubuntu/CODEC-M02/` |
| Which system is the client? | The system that initiates the protocol connection | Ubuntu running `curl` |
| Which system provides the service? | The system listening for the client | Kali running Python HTTP |
| Which way does the file move? | Source to destination: upload/push or download/pull | Kali file downloaded to Windows |
| Which way does the connection start? | The system that initiates the network connection | Windows connects outbound to Kali TCP/8000 |

### Source and destination are about the file

```text
Source file ───────────────────────────▶ Destination file
```

### Client and service are about the connection

```text
Client ───────── connection request ──▶ Service/listener
```

These are related but not identical.

> [!example] HTTP pull
> ```text
> File source:         Kali
> File destination:    Ubuntu
> Service:             Python HTTP on Kali
> Client:              curl on Ubuntu
> Connection:          Ubuntu → Kali TCP/8000
> File movement:       Kali → Ubuntu
> ```

> [!example] SMB upload
> ```text
> File source:         Windows
> File destination:    Kali SMB share
> Service:             Impacket SMB on Kali
> Client:              Windows SMB client
> Connection:          Windows → Kali TCP/445
> File movement:       Windows → Kali
> ```

### Push and pull

| Model | Description | M02 example |
|---|---|---|
| Pull/download | Destination client requests a file from the source service | Ubuntu `curl` downloads from Kali HTTP |
| Push/upload | Source client sends a file to a destination service | Windows copies a file to Kali SMB |

> [!question]- Checkpoint: can the file and connection move in different directions?
> Yes. In an HTTP download, the client connection starts from Ubuntu or Windows toward Kali, but the file content moves from Kali back to the client. Always describe both connection direction and file direction.

## 2. Authorization and Stop Conditions

The M02 laboratory uses:

```text
Network: 10.10.8.0/24
Gateway: none
DNS:     none
Internet: none
```

Typical systems:

| System | Role | Address |
|---|---|---:|
| Kali | Source system and temporary service host | `10.10.8.30` |
| Ubuntu 20.04 `ubu-ws` | Linux endpoint | `10.10.8.10` |
| Windows 10 Pro `WINDOWS-TRANSFER` | Windows endpoint | `10.10.8.20` |

Do not depend on a particular VirtualBox adapter name. Verify the interface that actually has the approved address.

> [!danger] Stop work immediately when
> - the source or destination is not the assigned system;
> - a temporary listener would bind beyond the isolated lab network;
> - a route reaches an unintended network;
> - an unexpected file appears;
> - the destination SHA-256 does not match the approved source;
> - evidence contains passwords, private keys, tokens, or unrelated personal data;
> - endpoint protection reports unexpected content or behavior;
> - a target becomes unstable; or
> - you cannot explain the authorization, direction, or destination.

Do not disable endpoint protection or weaken controls. Notify an instructor and preserve minimum relevant evidence.

## 3. Method-Selection Model

Use the following sequence:

```text
Authorization
→ Source file
→ Destination system and path
→ Operating systems
→ Available client tools
→ Available or permitted service
→ Connection direction
→ Port and route
→ Authentication
→ Permissions
→ File size/type/sensitivity
→ Integrity and evidence
→ Cleanup
```

### Core method comparison

| Method | Systems | Service | Authentication | Direction | Strongest use in M02 |
|---|---|---|---|---|---|
| HTTP | Linux and Windows clients | Temporary Python service on Kali | None in the core lab | Client pulls from Kali | Fast, simple, repeatable baseline |
| SCP | Linux; Windows where OpenSSH is present | SSH service | Username/password in LAB-01 | Push or pull | Authenticated and encrypted Linux workflow |
| SMB | Windows and Linux clients | Temporary Impacket share on Kali | Disposable username/password | Push or pull | Windows paths, shares, and later AD relevance |

> [!tip] Prefer the simplest approved method that fits
> More complex does not mean better. Choose a method that is available, permitted, understandable, verifiable, and easy to clean up.

### Example selection

**Situation:** A file is on Kali. Ubuntu can connect to Kali TCP/8000. No credentials are needed. The file is benign and must be placed in `/home/ubuntu/CODEC-M02/`.

**Selection:** Python HTTP plus `curl`.

**Why:** The service and client are available, the connection direction is permitted, the destination path is writable, and SHA-256 can verify the result.

**Not selected:** SCP is possible but adds authentication and remote-path complexity that is not required for this transfer.

## 4. Exercise Files and Workspace

The controlled package contains:

| File | Purpose |
|---|---|
| `m02-transfer-note.txt` | Small text transfer and content check |
| `m02-transfer-sample.bin` | Binary transfer and size/hash check |
| `m02-transfer-script.ps1` | Benign script-shaped file; transfer only |
| `m02-transfer-script.sh` | Benign script-shaped file; transfer only |
| `m02-transfer-bundle.zip` | Optional archive workflow |
| `SHA256SUMS` | Approved source hashes |

On Kali, the instructor prepares:

```bash
export M02_ROOT="$HOME/CODEC-M02"
mkdir -p "$M02_ROOT"/{http,smb,ftp,uploads,received,evidence,certs}
```

Check the supplied source files:

```bash
cd "$M02_ROOT/http"
sha256sum -c SHA256SUMS
```

Representative output:

```text
m02-transfer-note.txt: OK
m02-transfer-sample.bin: OK
m02-transfer-script.ps1: OK
m02-transfer-script.sh: OK
m02-transfer-bundle.zip: OK
```

> [!warning] Source verification first
> A destination hash is meaningful only when you have a trusted expected source hash or a verified source copy.

## 5. Core Workflow 1 — Temporary HTTP Service

Python provides a small temporary HTTP server suitable for this isolated laboratory. It is not a production web server.

### Start the service on Kali

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.30 \
  --directory "$HOME/CODEC-M02/http"
```

Command breakdown:

| Part | Meaning |
|---|---|
| `python3 -m http.server` | Run Python’s built-in HTTP server module |
| `8000` | Listen on TCP/8000 |
| `--bind 10.10.8.30` | Bind only to the approved host-only address |
| `--directory ...` | Serve only the controlled source directory |

Expected output:

```text
Serving HTTP on 10.10.8.30 port 8000 (http://10.10.8.30:8000/) ...
```

Keep this terminal visible. Each request creates a log line similar to:

```text
10.10.8.10 - - [03/Aug/2026 14:20:00] "GET /m02-transfer-note.txt HTTP/1.1" 200 -
```

> [!danger] Binding control
> Do not omit `--bind`. Python otherwise normally listens on all available interfaces. Stop if the approved address is not present or the service is exposed outside the lab network.

### Check the service on Kali

In another terminal:

```bash
curl --fail --show-error \
  http://10.10.8.30:8000/m02-transfer-note.txt
```

Check the listener when needed:

```bash
ss -lntp | grep ':8000'
```

Stop the service with `Ctrl+C` when the HTTP workflows are complete.

## 6. Core Workflow 2 — Linux HTTP Download

### Prepare the Ubuntu destination

```bash
mkdir -p ~/CODEC-M02
```

### Download with `curl`

```bash
curl --fail --show-error --location \
  http://10.10.8.30:8000/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note.txt
```

Command breakdown:

| Option | Meaning |
|---|---|
| `--fail` | Return an error for HTTP failure status instead of saving an error page as a successful file |
| `--show-error` | Show the error when used with quiet/fail behavior |
| `--location` | Follow an approved redirect if one is present |
| `--output` | Write to the exact destination path |

### Validate the destination

```bash
ls -l ~/CODEC-M02/m02-transfer-note.txt
file ~/CODEC-M02/m02-transfer-note.txt
wc -c ~/CODEC-M02/m02-transfer-note.txt
sha256sum ~/CODEC-M02/m02-transfer-note.txt
```

Expected SHA-256:

```text
4060fb0093bdf6713b5e8e638045d2bec1a3c84b006e5c7eb89f0dfd35eeeda7
```

### Compare `wget`

```bash
wget \
  http://10.10.8.30:8000/m02-transfer-note.txt \
  -O ~/CODEC-M02/m02-transfer-note-wget.txt
```

`curl --output` and `wget -O` both set the destination filename. The option letter case matters.

> [!example] What success proves
> A `200 OK` or a zero exit code suggests the HTTP transfer completed. It does not prove that you selected the intended file, wrote it to the intended path, or received identical content. Path, size, and SHA-256 complete the validation.

### Linux common errors

| Symptom | Likely issue | Next check |
|---|---|---|
| `Connection refused` | service not running or wrong bound address/port | Kali service process and `ss -lntp` |
| Timeout | wrong address, route, or blocked path | first-contact address and route validation |
| `404 File not found` | wrong URL or served directory | exact filename and Python `--directory` |
| `Permission denied` | destination directory not writable | `ls -ld` on the destination; use approved writable path |
| HTML error page saved | client did not fail on HTTP error | use `curl --fail` and inspect file type/content |
| Hash mismatch | wrong, partial, or altered file | stop, compare source manifest, remove suspect copy, repeat when directed |

> [!question]- Checkpoint: which side initiates this connection?
> Ubuntu initiates a connection to the Python service on Kali. The file then moves from Kali to Ubuntu.

## 7. Core Workflow 3 — Windows HTTP Download

The delivered Windows system uses Windows PowerShell 5.1.

### Prepare the destination

```powershell
$M02 = 'C:\Users\Public\Documents\CODEC-M02'
New-Item -ItemType Directory -Path $M02 -Force | Out-Null
```

### Download with `Invoke-WebRequest`

```powershell
Invoke-WebRequest -UseBasicParsing `
  -Uri 'http://10.10.8.30:8000/m02-transfer-sample.bin' `
  -OutFile "$M02\m02-transfer-sample.bin"
```

Command breakdown:

| Part | Meaning |
|---|---|
| `Invoke-WebRequest` | Windows PowerShell web client |
| `-UseBasicParsing` | Uses basic response handling and avoids full page parsing behavior in Windows PowerShell 5.1 |
| `-Uri` | Approved source URL |
| `-OutFile` | Exact Windows destination |
| Backtick `` ` `` | PowerShell line continuation; it must be the final character on the line |

### Validate

```powershell
Get-Item "$M02\m02-transfer-sample.bin" |
  Select-Object FullName,Length,LastWriteTime

Get-FileHash `
  -Algorithm SHA256 `
  -Path "$M02\m02-transfer-sample.bin"
```

Expected SHA-256:

```text
33BC8AAB40703678C3EBE94D2DD8F2AFFF285DD901F9234E841E4679F8204FD5
```

### Distinguish `curl.exe`

Windows 10 also includes the external `curl.exe` client:

```powershell
curl.exe --fail --show-error `
  --output "$M02\m02-transfer-note-curl.txt" `
  http://10.10.8.30:8000/m02-transfer-note.txt
```

Use `curl.exe` when you intend the executable. Windows PowerShell 5.1 may use `curl` and `wget` as aliases for `Invoke-WebRequest`; PowerShell 7 behavior differs. Explicit naming prevents ambiguity.

### Windows common errors

| Symptom | Likely issue | Next check |
|---|---|---|
| Parsing/Internet Explorer error | Windows PowerShell 5.1 parsing dependency | include `-UseBasicParsing` |
| Cannot find path | destination directory absent or typo | create and display `$M02` |
| Access denied | destination not writable | use approved Public Documents path |
| `curl` options rejected by PowerShell | alias resolved to IWR | use `curl.exe` explicitly |
| Hash differs | wrong source/destination or incomplete transfer | stop and compare controlled manifest |

> [!tip] Quote Windows paths
> Use quotes around paths, especially when they contain spaces or variables. Display the final path before transferring when uncertain.

## 8. Required Demonstration — `certutil`

The instructor demonstrates a benign local HTTP download:

```cmd
certutil.exe -urlcache -split -f http://10.10.8.30:8000/m02-transfer-note.txt C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt
```

Verify in PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt'
```

> [!info] Living off the land
> A living-off-the-land method uses a utility already present on a system for a capability outside or adjacent to its normal purpose. Native does not mean invisible, automatically permitted, or preferable.

`certutil` may be logged or blocked. M02 does not teach changing user agents, bypassing controls, or using unusual binaries to hide activity.

> [!warning] Preferred method first
> Use the approved normal client when it works. A fallback utility does not remove authorization, integrity, evidence, or cleanup requirements.

## 9. Core Workflow 4 — SCP

SCP transfers files through SSH. It is authenticated and encrypted in transit.

SCP syntax follows the same source-then-destination pattern as `cp`:

```text
scp SOURCE DESTINATION
```

A remote path adds:

```text
username@address:/remote/path
```

### Prepare Ubuntu

From Kali:

```bash
ssh ubuntu@10.10.8.10 'mkdir -p /home/ubuntu/CODEC-M02'
```

LAB-01 uses the disposable account:

```text
Username: ubuntu
Password: ubuntu
```

Do not reuse this password elsewhere.

### Required direction: Kali to Ubuntu

```bash
scp \
  "$HOME/CODEC-M02/http/m02-transfer-script.sh" \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/
```

Expected progress:

```text
m02-transfer-script.sh                 100%  177   200.0KB/s   00:00
```

### Host-key prompt

On first connection, SSH may show a host-key fingerprint and ask whether to continue.

Do not accept automatically. Confirm that:

- the address is the assigned Ubuntu host;
- the expected system was reset or deployed as described; and
- the instructor has not reported a host-key change or conflict.

An unexpected key for an established host is a stop and verification condition.

### Validate on Ubuntu

```bash
ssh ubuntu@10.10.8.10 \
  'ls -l /home/ubuntu/CODEC-M02/m02-transfer-script.sh && sha256sum /home/ubuntu/CODEC-M02/m02-transfer-script.sh'
```

Expected SHA-256:

```text
9ebbd113b16212d99e02d764d5bc07385c7f30162e57cd1f81b5e430cbd66db0
```

### Reverse direction

```bash
scp \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/m02-transfer-script.sh \
  "$HOME/CODEC-M02/received/m02-transfer-script-from-ubuntu.sh"
```

Source is on the left; destination is on the right.

### SCP common errors

| Symptom | Likely issue | Next check |
|---|---|---|
| Timeout or refused | SSH service/path unavailable | host address, route, TCP/22, SSH service |
| Permission denied | credential or destination permission | exact account, password, remote directory ownership |
| `No such file or directory` | wrong local/remote path | identify which side owns each path |
| Host-key warning | changed or mismatched identity | stop and verify with instructor; do not delete keys blindly |
| Transfer succeeds but file absent | destination was not what you assumed | read final SCP path and list exact destination |

> [!question]- Checkpoint: how do you reverse an SCP transfer?
> Swap the source and destination while retaining the correct remote `username@address:/path` notation. Do not merely change the word upload or download.

## 10. Core Workflow 5 — Authenticated SMB

SMB is common in Windows environments. LAB-01 uses an authenticated temporary SMB2-capable share on Kali.

### Start the share on Kali

First ensure another approved SMB service is not already using TCP/445:

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
```

Start the foreground Impacket service:

```bash
sudo impacket-smbserver \
  share \
  "$HOME/CODEC-M02/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

Share path:

```text
\\10.10.8.30\share
```

The credentials are disposable service credentials only.

### Connect from Windows

In Command Prompt or PowerShell:

```cmd
net use Z: \\10.10.8.30\share /user:ubuntu ubuntu
```

Expected result:

```text
The command completed successfully.
```

### Download from Kali share to Windows

```cmd
copy Z:\m02-transfer-bundle.zip C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip
```

Validate:

```powershell
Get-Item 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip' |
  Select-Object FullName,Length

Get-FileHash -Algorithm SHA256 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip'
```

Expected SHA-256:

```text
DB11800E3BC24C2E821CAA94D013DB6216A777C98BC6580EE353E0EEBB68E2F0
```

### Upload from Windows to Kali share

Create a benign student identifier file. Do not use a real name or sensitive information.

```powershell
$StudentId = 'STUDENT-ID'
$Upload = "C:\Users\Public\Documents\CODEC-M02\$StudentId-m02-upload.txt"
"$StudentId M02 controlled upload $(Get-Date -Format o)" |
  Set-Content -Encoding UTF8 -Path $Upload

Copy-Item -Path $Upload -Destination 'Z:\'
Get-FileHash -Algorithm SHA256 -Path $Upload
```

On Kali:

```bash
find "$HOME/CODEC-M02/smb" \
  -maxdepth 1 \
  -type f \
  -name '*-m02-upload.txt' \
  -ls

sha256sum "$HOME/CODEC-M02/smb/"*-m02-upload.txt
```

Compare the Windows and Kali SHA-256 values.

### Disconnect and stop

Windows:

```cmd
net use Z: /delete /y
```

Kali: return to the Impacket terminal and press `Ctrl+C`.

Confirm the temporary service stopped:

```bash
sudo ss -lntp | grep ':445' || echo 'No temporary TCP/445 listener remains'
```

### SMB common errors

| Error | Meaning to investigate | Safe response |
|---|---|---|
| System error 53 | path/share/listener not found | verify approved address, share name, service state, and TCP/445 |
| System error 86 | credential rejected | retry the disposable lab credential |
| System error 1219 | conflicting existing connection | remove stale approved mappings, then reconnect |
| Access denied | share or filesystem permission | use the approved path; do not grant broad permissions |
| Impacket cannot bind | another process owns TCP/445 | identify owner and stop only the approved conflicting service |

> [!warning] Credentials and evidence
> Record that authenticated SMB was used, but do not place the password in screenshots, copied output, or evidence reports.

## 11. Transfer Verification

A transfer is complete only after validation.

### Linux checks

```bash
ls -l FILE
file FILE
stat FILE
sha256sum FILE
```

### Windows checks

```powershell
Get-Item 'C:\Path\FILE' |
  Select-Object FullName,Length,LastWriteTime,Attributes

Get-FileHash -Algorithm SHA256 'C:\Path\FILE'
```

### What to check

| Check | Question |
|---|---|
| Existence | Is there a file at the exact destination? |
| Exact path | Did it arrive where required, not merely somewhere writable? |
| Size | Does the destination size match the source? |
| Type | Is the file type consistent with the expected content? |
| Ownership/permissions | Can the approved user read or manage it without unsafe permission changes? |
| SHA-256 | Does content match the trusted source? |
| Archive integrity | Can the archive be listed or tested without execution? |
| Overwrite behavior | Was an existing file replaced, preserved, or renamed intentionally? |
| Partial file | Did failure leave an incomplete destination that must be removed? |

> [!danger] Hash mismatch
> Stop. Do not execute, open unnecessarily, or continue distributing the file. Record the mismatch, verify the source manifest, remove or quarantine the suspect lab copy as directed, and repeat only after the cause is understood.

### Binary and text data

HTTP, SCP, and SMB carry both text and binary files. Do not copy binary content through a terminal or text editor. Use a transfer method that preserves bytes and verify SHA-256.

### Quoting and escaping

- Linux paths with spaces require quotes or escaping.
- PowerShell strings may use single or double quotes; variables expand in double-quoted strings.
- A PowerShell backtick used for line continuation must be the final character on its line.
- UNC paths begin with two backslashes: `\\server\share`.
- SCP remote paths use a colon after the host: `user@host:/path`.

## 12. Evidence Workflow

Use the course-wide lightweight evidence report.

Required M02 context:

- student identifier;
- module and date/time;
- source system and relevant address/interface context;
- destination system and exact path;
- transfer direction;
- method and service/listener context;
- authentication context without a password or secret;
- exact command or action;
- relevant output or raw-output reference;
- result, size, and SHA-256;
- observation;
- interpretation;
- limitation or uncertainty;
- corrective action where relevant;
- material assistance;
- cleanup and final state.

Evidence filename pattern:

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
03-08-2026_14-25_kali-windows_smb_transfer.md
```

### Observation versus interpretation

**Observation:**

> `Get-FileHash` returned `33BC...FD5` for `C:\Users\Public\Documents\CODEC-M02\m02-transfer-sample.bin`, and the controlled source manifest contains the same SHA-256.

**Interpretation:**

> The destination file content matches the approved source file at the time of verification.

Do not write “the transfer was safe” merely because a hash matched. The hash confirms content integrity, not authorization, provenance, absence of malware, or cleanup.

> [!tip] Prefer text evidence
> Copy exact command output or use tool-native output. Use a screenshot only for GUI state or a transient condition that text cannot preserve adequately.

## 13. Systematic Troubleshooting

Use the same sequence every time:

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

### A symptom is not a diagnosis

| Symptom | Possible causes |
|---|---|
| Timeout | wrong address, no route, filtered port, service bound elsewhere |
| Connection refused | correct host reached but no service is listening on the port |
| Authentication failure | wrong account/password, stale mapping, unsupported method |
| Permission denied | destination ownership, share permission, NTFS permission, wrong path |
| HTTP 404 | service works but requested file/path is wrong |
| Hash mismatch | wrong source, wrong destination, partial transfer, altered content |
| File exists but tool reports failure | prior stale file or partial/overwrite behavior |
| Listener cannot start | port already in use or insufficient privilege |

### First-contact checks

Check addressing and reachability when you first interact with a host, service, or port. Do not repeat the entire network checklist before every command unless evidence changes.

Kali or Ubuntu:

```bash
ip -brief address
ip route
ping -c 2 10.10.8.30
```

Windows:

```powershell
Get-NetIPConfiguration
Test-Connection 10.10.8.30 -Count 2
Test-NetConnection 10.10.8.30 -Port 8000
```

Service checks:

```bash
ss -lntp
curl --fail http://10.10.8.30:8000/
```

> [!question]- Checkpoint: should you immediately switch tools after one failure?
> No. Identify whether the failure concerns authorization, source, destination, service, network path, authentication, permissions, progress, or integrity. Change methods only when an identified constraint justifies the change.

## 14. Cleanup and Final State

### Kali

Stop foreground services with `Ctrl+C`.

Check common temporary ports:

```bash
sudo ss -lntp | grep -E ':(445|8000|8080|8443|2121)\b' || true
```

Remove temporary received files when directed:

```bash
rm -f "$HOME/CODEC-M02/received/"*
rm -f "$HOME/CODEC-M02/uploads/"*
```

### Ubuntu

```bash
rm -rf ~/CODEC-M02
```

### Windows

```cmd
net use Z: /delete /y
```

```powershell
Remove-Item -Recurse -Force 'C:\Users\Public\Documents\CODEC-M02'
```

Do not delete evidence that the instructor has directed you to retain. Follow the approved evidence path first.

> [!success] Ready-to-proceed criteria
> - You can explain source, destination, client, service, push/pull, and connection direction.
> - You completed and verified the required HTTP, SCP, and SMB workflows.
> - You completed one cross-platform HTTP and one authenticated workflow with references rather than step-by-step prompting.
> - You used SHA-256 and exact-path validation.
> - You diagnosed one failure systematically.
> - You submitted one sufficient evidence entry.
> - Temporary services, mappings, and files are removed or retained only as directed.

# Optional Expansion Workflows

The following workflows are complete references but are not required for M02 readiness. Use them only when the instructor directs and after core cleanup and evidence are complete.

## 15. Optional — Archive Transfer

Archives package several files into one transfer object. An archive is not automatically encrypted.

### Linux create and list

```bash
cd "$HOME/CODEC-M02/http"
tar -czf "$HOME/CODEC-M02/m02-linux-bundle.tar.gz" \
  m02-transfer-note.txt \
  m02-transfer-script.sh

tar -tzf "$HOME/CODEC-M02/m02-linux-bundle.tar.gz"
sha256sum "$HOME/CODEC-M02/m02-linux-bundle.tar.gz"
```

Transfer the archive with an approved core method, then validate before extraction.

```bash
mkdir -p ~/CODEC-M02/extracted
tar -xzf ~/CODEC-M02/m02-linux-bundle.tar.gz \
  -C ~/CODEC-M02/extracted
find ~/CODEC-M02/extracted -maxdepth 1 -type f -ls
```

### Windows ZIP validation

```powershell
Get-FileHash -Algorithm SHA256 "$M02\m02-transfer-bundle.zip"
Expand-Archive -LiteralPath "$M02\m02-transfer-bundle.zip" `
  -DestinationPath "$M02\extracted" `
  -Force
Get-ChildItem "$M02\extracted"
```

> [!warning] Archive boundaries
> List or inspect an archive before extraction. Use a controlled destination. Do not assume an archive contains only the names shown by its filename.

## 16. Optional — Base64 Text-Safe Transfer

Base64 converts binary data to text characters. It is useful when only a text-safe channel is available.

> [!danger] Encoding is not encryption
> Base64 does not protect confidentiality. Anyone who receives it can decode it. Do not use it to hide sensitive content or bypass controls.

### Linux encode and decode

```bash
base64 -w 0 m02-transfer-note.txt > m02-transfer-note.b64
base64 --decode m02-transfer-note.b64 > m02-transfer-note-decoded.txt
sha256sum m02-transfer-note.txt m02-transfer-note-decoded.txt
```

### Windows encode and decode

```powershell
$Bytes = [IO.File]::ReadAllBytes("$M02\m02-transfer-note.txt")
$Encoded = [Convert]::ToBase64String($Bytes)
Set-Content -Encoding ASCII -Path "$M02\m02-transfer-note.b64" -Value $Encoded

$Decoded = [Convert]::FromBase64String(
  (Get-Content -Raw "$M02\m02-transfer-note.b64")
)
[IO.File]::WriteAllBytes("$M02\m02-transfer-note-decoded.txt", $Decoded)
Get-FileHash -Algorithm SHA256 "$M02\m02-transfer-note-decoded.txt"
```

Use only small files. Base64 increases size and is error-prone when copied through channels that insert line breaks or alter characters.

## 17. Optional — Controlled FTP

FTP is useful for protocol and service troubleshooting, but normal FTP does not protect credentials or file content in transit. Use only inside the isolated lab with disposable credentials.

### Start pyftpdlib on Kali

```bash
python3 -m pyftpdlib \
  --interface 10.10.8.30 \
  --port 2121 \
  --directory "$HOME/CODEC-M02/ftp" \
  --username ubuntu \
  --password ubuntu \
  --write
```

If the installed package exposes different option names, stop and use `python3 -m pyftpdlib --help`; do not improvise an anonymous writable service.

### Linux download

```bash
curl --fail --show-error \
  --user ubuntu:ubuntu \
  ftp://10.10.8.30:2121/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note-ftp.txt

sha256sum ~/CODEC-M02/m02-transfer-note-ftp.txt
```

### Windows download with `curl.exe`

```powershell
curl.exe --fail --show-error `
  --user ubuntu:ubuntu `
  --output "$M02\m02-transfer-note-ftp.txt" `
  ftp://10.10.8.30:2121/m02-transfer-note.txt
```

Stop the server with `Ctrl+C`, remove temporary files, and record that FTP was unencrypted.

## 18. Optional — Raven HTTP Upload

Python’s basic HTTP server supports downloads but not an upload workflow. Raven adds a temporary HTTP upload receiver.

### Start Raven on Kali

For a Windows upload:

```bash
raven 10.10.8.30 8080 \
  --allowed-ip 10.10.8.20 \
  --upload-dir "$HOME/CODEC-M02/uploads" \
  --organize-uploads
```

### Upload from Windows

```powershell
curl.exe --fail --show-error `
  -F "file=@C:\Users\Public\Documents\CODEC-M02\m02-transfer-note.txt" `
  http://10.10.8.30:8080/
```

### Validate on Kali

```bash
find "$HOME/CODEC-M02/uploads" -type f -ls
sha256sum "$(find "$HOME/CODEC-M02/uploads" -type f -name 'm02-transfer-note.txt' -print -quit)"
```

Stop Raven with `Ctrl+C`.

> [!note] Version-sensitive form field
> The expected LAB-01 workflow uses Raven’s `file` multipart field. If the installed package differs, follow instructor direction and the validated lab guide. Do not download an external upload helper.

## 19. Optional — Raven over HTTPS with Stunnel

Raven provides the upload service. Stunnel provides the TLS layer.

### Create a controlled self-signed certificate on Kali

```bash
mkdir -p "$HOME/CODEC-M02/certs"
openssl req -x509 -newkey rsa:2048 -nodes -sha256 -days 7 \
  -keyout "$HOME/CODEC-M02/certs/raven.key" \
  -out "$HOME/CODEC-M02/certs/raven.crt" \
  -subj '/CN=10.10.8.30'

cat "$HOME/CODEC-M02/certs/raven.key" \
    "$HOME/CODEC-M02/certs/raven.crt" \
  > "$HOME/CODEC-M02/certs/raven.pem"
chmod 600 "$HOME/CODEC-M02/certs/raven.pem"
```

### Run Raven locally

```bash
raven 127.0.0.1 8080 \
  --upload-dir "$HOME/CODEC-M02/uploads" \
  --organize-uploads
```

### Stunnel configuration

```bash
cat > /tmp/m02-raven-stunnel.conf <<EOF
foreground = yes
pid =

[raven-https]
accept = 10.10.8.30:8443
connect = 127.0.0.1:8080
cert = $HOME/CODEC-M02/certs/raven.pem
EOF

stunnel4 /tmp/m02-raven-stunnel.conf
```

### Controlled upload

```powershell
curl.exe --fail --show-error -k `
  -F "file=@C:\Users\Public\Documents\CODEC-M02\m02-transfer-note.txt" `
  https://10.10.8.30:8443/
```

`-k` accepts the known self-signed laboratory certificate for this optional exercise only.

> [!warning] Trust is not solved by `-k`
> `-k` disables normal server-certificate verification for that command. It is not the preferred production solution and must not become a default habit. The secure design is to validate and trust the correct certificate through an approved process.

Stop both foreground processes and remove `/tmp/m02-raven-stunnel.conf` when directed.

## 20. Optional — Windows SCP

The LAB-01 Windows image includes OpenSSH client and server. This is an optional challenge because Windows path and service state add complexity.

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

Validate on both sides and handle host-key changes as identity questions, not as prompts to delete known-host records automatically.

## 21. Reference-Only Alternatives

| Method | What it provides | Why it is not core |
|---|---|---|
| SFTP | Interactive file navigation and transfer over SSH | Overlaps SCP and consumes more practice time |
| `System.Net.WebClient` | Legacy PowerShell/.NET HTTP, HTTPS, or FTP access | Obsolete for new development; retained for compatibility awareness |
| BITS / `Start-BitsTransfer` | Background Windows transfer with service-managed state | Adds job/service troubleshooting beyond fundamentals |
| Netcat/Ncat | Raw listener and byte stream | No authentication or built-in integrity; direction/redirection errors are common |
| Bash `/dev/tcp` | Shell-built-in TCP connection where supported | Manual protocol handling is error-prone |
| OpenSSL `s_server`/`s_client` | Raw or TLS-protected stream | Certificate and stream handling are more advanced |
| PHP/Apache/IIS | Alternative HTTP service implementations | Python provides the required temporary service with less setup |
| Samba/Windows shares | Persistent SMB service implementations | Impacket provides the temporary required workflow |
| `vsftpd`/IIS FTP | Persistent FTP services | pyftpdlib provides the controlled optional workflow |
| Browser download | GUI HTTP client | Weak command/evidence value for the readiness check |
| LOLBAS/GTFOBins catalogues | Reference for native utility capabilities | Method use still requires authorization, validation, and environment checks |

M02 excludes WebDAV practical configuration, TFTP, RDP redirection, VirtualBox shared folders, Windows administrative shares, pivot transfers, and download-to-execution techniques.

## 22. Common Mistakes

- Starting a service before verifying the approved address.
- Describing a transfer as “upload” without saying relative to which system or service.
- Confusing the client connection direction with file movement.
- Downloading into the current directory and assuming the path.
- Omitting quotes around Windows paths.
- Using `curl` in Windows PowerShell 5.1 when `curl.exe` was intended.
- Accepting an SSH host-key change without verification.
- Saving an HTTP error page as if it were the intended file.
- Treating file existence as integrity proof.
- Recording a password in evidence.
- Leaving Python, Impacket, Raven, FTP, or Stunnel running.
- Forgetting to disconnect a mapped SMB drive.
- Switching tools randomly instead of diagnosing the failure.
- Treating base64 as encryption.
- Executing a transferred script during M02.

## 23. Summary

- File source/destination and connection client/service are different perspectives.
- Method choice follows authorization, systems, tools, direction, service, authentication, permissions, integrity, evidence, and cleanup.
- Python HTTP plus Linux and Windows clients provides the baseline.
- SCP provides an authenticated encrypted Linux workflow.
- SMB provides an authenticated Windows share workflow and supports both directions.
- A success message is not enough; verify exact path, size, and SHA-256.
- Living-off-the-land methods remain observable and controlled.
- Troubleshoot in a fixed order and stop when scope, integrity, identity, or safety becomes uncertain.
- Close the activity by stopping services, disconnecting mappings, removing temporary files, and recording final state.

## 24. Self-Check

1. Explain the difference between source/destination and client/service.
2. In an HTTP pull from Kali to Windows, which direction does the TCP connection start and which direction does the file move?
3. Why must Python HTTP use `--bind 10.10.8.30` in LAB-01?
4. What does `curl --fail` protect you from?
5. Why is `curl.exe` written explicitly in Windows PowerShell 5.1?
6. Construct an SCP command that copies a local file to `/home/ubuntu/CODEC-M02/`.
7. What two permission layers may matter when using a Windows SMB share?
8. What does a matching SHA-256 prove, and what does it not prove?
9. What should you do after an SSH host-key warning for an established system?
10. Which information belongs in an M02 evidence entry?
11. Why is base64 not a protected transfer method?
12. List the required cleanup actions after Python HTTP and SMB practice.

> [!question]- Suggested self-check answers
> 1. Source/destination describes file location; client/service describes connection roles.
> 2. Windows connects to Kali; file content moves from Kali to Windows.
> 3. To restrict the listener to the approved isolated address.
> 4. It prevents an HTTP failure response from being treated as a normal successful download.
> 5. To avoid alias ambiguity and select the external executable.
> 6. `scp FILE ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/`.
> 7. Share permission and underlying filesystem/NTFS permission.
> 8. It proves source and destination content match at verification time; not authorization, provenance, safety, or cleanup.
> 9. Stop and verify identity with the instructor; do not delete the record blindly.
> 10. Source, destination, direction, method/service, command, result, size/hash, observation, interpretation, limitation, assistance, cleanup, final state.
> 11. It is reversible encoding with no confidentiality.
> 12. Stop the service, disconnect the mapping, remove temporary files as directed, preserve approved evidence, confirm no temporary listener remains.
