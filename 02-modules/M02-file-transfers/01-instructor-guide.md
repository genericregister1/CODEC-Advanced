---
id: M02-INSTRUCTOR
title: M02 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [file-transfer, delivery, demonstration, troubleshooting, readiness]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Instructor Guide

## Delivery Intent

M02 is a fundamentals module, not a transfer-technique catalogue. The required outcome is a repeatable selection, execution, validation, evidence, troubleshooting, and cleanup model supported by four dependable workflows:

1. Kali Python HTTP service to Ubuntu;
2. Kali Python HTTP service to Windows;
3. Kali and Ubuntu using SCP; and
4. Kali and Windows using authenticated SMB.

`certutil` is the only required living-off-the-land demonstration. FTP, Raven, Raven-plus-Stunnel, base64, archives, and Windows SCP are optional expansions. 

>[!important] Optional content
>Optional content remains fully documented in student notes but is not inserted into the scheduled core unless every student has reached readiness.
>
>If time permits - optional content should be included in lecture.


## Authority and Boundaries

- M02 maps to `LAB-01-file-transfers`; do not modify or use LAB-02 for this module.
- M00 is the only blocking module prerequisite.
- Transfer and verify only. Do not execute transferred scripts or binaries.
- Use the controlled local exercise files. Do not substitute public payloads or Internet downloads.
- Keep the isolated network at `10.10.8.0/24`, with no gateway, DNS, or Internet during delivery.
- Never rely on a fixed VirtualBox adapter name. Verify the address and route actually present on the host.
- Required temporary services run on Kali and bind only to the approved host-only address.
- Endpoint protection remains enabled. Students stop and report unexpected alerts rather than disabling or bypassing controls.
- Use the course-wide evidence framework. Do not invent an M02-only report format.

## Instructor Preparation

### Repository and presentation

- [ ] Review [[02-modules/M02-file-transfers/00-module-overview|M02 overview]], [[02-modules/M02-file-transfers/02-student-notes|student notes]], [[02-modules/M02-file-transfers/03-lab-integration|lab integration]], and [[02-modules/M02-file-transfers/04-instructor-checks|instructor checks]].
- [ ] Validate the presentation with `python 09-tools/presentations/validate_presentations.py`.
- [ ] Build or preview the student and cadre presentation profiles.
- [ ] Confirm the student export contains M02 student-safe files and LAB-01 quick reference but excludes this guide, instructor checks, speaker notes, and troubleshooting scenarios.

### Environment

- [ ] Kali has the approved `10.10.8.30/24` address on the isolated lab network.
- [ ] Ubuntu 20.04 `ubu-ws` is at `10.10.8.10/24` and the `baseline` snapshot is restorable.
- [ ] Windows 10 Pro `WINDOWS-TRANSFER` is at `10.10.8.20/24` and the `baseline` snapshot is restorable.
- [ ] No default gateway or external DNS is configured on the lab path.
- [ ] Ubuntu OpenSSH is running and the disposable `ubuntu:ubuntu` credential works.
- [ ] Windows PowerShell 5.1 and `curl.exe` are available.
- [ ] Windows OpenSSH client and server are installed for the optional Windows SCP challenge.
- [ ] Kali provides Python 3, `curl`, `wget`, OpenSSH client, Impacket SMB server, Raven, Stunnel, OpenSSL, and pyftpdlib.
- [ ] No stale process owns TCP/8000, TCP/445, TCP/8080, TCP/8443, or the selected optional FTP port.
- [ ] Kali Samba is stopped before starting the Impacket SMB server.
- [ ] One instructor-controlled replacement or validated demonstration VM is available.

### Exercise files

Copy the controlled module assets into the Kali workspace:

```bash
export M02_ROOT="$HOME/CODEC-M02"
mkdir -p "$M02_ROOT"/{http,smb,ftp,uploads,received,evidence,certs}
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/http/"
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/smb/"
cp 02-modules/M02-file-transfers/assets/exercise-files/* "$M02_ROOT/ftp/"
sha256sum -c "$M02_ROOT/http/SHA256SUMS"
```

The expected controlled hashes are recorded in `assets/exercise-files/SHA256SUMS`. Confirm that all files validate before delivery.

### Evidence and fallback

- [ ] Prepare one blank copy of [[../../04-assessments/reporting/lightweight-evidence-report|the lightweight evidence report]] per student.
- [ ] Review `assets/demonstrations/expected-core-output.txt`.
- [ ] Select one controlled failure from `assets/demonstrations/troubleshooting-scenarios.md`.
- [ ] Confirm how infrastructure-prevented observations will be recorded.

## Required Environment State

| Component | Required state | Why it matters |
|---|---|---|
| Network | `10.10.8.0/24`; no gateway; no DNS; no Internet | Prevents unintended routing and public dependencies |
| Kali | `10.10.8.30`; controlled workspace; temporary services stopped at start | Source system and service host |
| Ubuntu | `10.10.8.10`; SSH running; `ubuntu/ubuntu` works | Linux client and authenticated SCP endpoint |
| Windows | `10.10.8.20`; PowerShell 5.1; `curl.exe`; SMB client | Windows client and authenticated SMB endpoint |
| Files | Controlled M02 assets and validated `SHA256SUMS` | Benign provenance and integrity baseline |
| Evidence | Approved evidence root and filename pattern | Traceability and closeout |
| Reset | `baseline` snapshots and documented reset route | Recovery and final-state control |

Existing LAB-01 services that are not required for M02 may remain installed or configured if they do not conflict with the required ports or baseline. They are not part of the M02 readiness gate.

## Time-Boxed Delivery Flow

Consecutive interpretation occurs after short speaking units. Keep explanation compact, pause after two or three sentences, and avoid narrating long command blocks while students are typing.

### `P1-M02-01` — 45 minutes

| Segment | Time | Method | Instructor action | Student activity |
|---|---:|---|---|---|
| Purpose, authorization, and stop conditions | 5 min | instruction | Establish transfer-only boundary and approved systems | Identify one stop condition |
| Roles and direction | 10 min | diagram/questioning | Teach source/destination, client/service, push/pull, inbound/outbound | Label two example workflows |
| Selection model | 10 min | worked comparison | Apply OS, tools, port, credentials, permissions, integrity, cleanup | Select a method for two scenarios |
| Paths, permissions, service state | 5 min | demonstration | Show exact local/remote path construction and temporary listener risk | Interpret one command |
| Integrity, evidence, and cleanup | 5 min | worked example | Compare source and destination hash and evidence fields | State what successful transfer does not prove |
| Troubleshooting model | 5 min | questioning | Walk the diagnostic sequence | Identify next check from a symptom |
| `certutil` LOTL demonstration | 5 min | instructor demo | Download a benign local file, verify it, explain logging/control context | Observe and compare with IWR |

### `P1-M02-LAB` — 105 minutes

| Segment | Time | Method | Instructor action | Student activity |
|---|---:|---|---|---|
| First-contact readiness | 10 min | guided check | Confirm addresses, reachability, files, required tools, and stopped listeners | Verify only the hosts/services used next |
| Linux HTTP | 15 min | guided practice | Start Python service and coach `curl`; compare `wget` | Download, validate, record key output |
| Windows HTTP | 15 min | guided practice | Coach PowerShell 5.1 IWR and `curl.exe` distinction | Download, validate, compare behavior |
| SCP | 20 min | guided then referenced | Demonstrate path and host-key reasoning | Complete one direction; explain reverse |
| Authenticated SMB | 20 min | guided then referenced | Start Impacket share and coach mapping/UNC semantics | Download and upload, validate, disconnect |
| Independent check | 15 min | referenced performance | Assign one cross-platform HTTP and one authenticated workflow | Select, execute, validate, document |
| Evidence review and closeout | 10 min | review | Check evidence, stop services, remove files, record final state | Submit one evidence entry and clean up |

Do not consume the protected independent check or closeout period to add optional methods.

## Opening Script and Transition


> [!info] State
> "M02 is not about memorizing every way to move a file. It is about selecting one approved method that fits the systems and network, proving the file arrived intact, recording what happened, and leaving no unnecessary service behind."

>[!question] Ask
>- Which system currently has the file?
>- Which system must receive it?
>- Which side will run the service or listener?
>- Which side initiates the connection?
>- What evidence will prove the exact file arrived?

Expected responses must use source, destination, client, service, direction, and integrity language.

## Core Decision Model

Use this order consistently:

```text
Authorize
→ Identify source and destination
→ Identify operating systems and available tools
→ Determine permitted connection direction
→ Check service, port, route, and authentication
→ Confirm destination path and permissions
→ Transfer
→ Verify size and SHA-256
→ Record evidence
→ Remove temporary services and files
→ Confirm final state
```

Method-selection matrix:

| Condition | Preferred M02 response |
|---|---|
| Linux or Windows can initiate HTTP to Kali | Python HTTP service plus `curl`, `wget`, or IWR |
| Linux endpoint has SSH and approved credentials | SCP |
| Windows endpoint can reach TCP/445 and use disposable credentials | Authenticated SMB |
| Only a native Windows alternate is available | Instructor-approved `certutil` awareness; verify and document |
| Required service is blocked or absent | Troubleshoot once; select another approved method or stop |
| Hash differs | Stop, preserve minimal evidence, remove suspect copy, verify source, repeat only when directed |
| Listener would bind outside approved network | Do not start it; correct binding or stop |

## Demonstration 1 — Roles and Direction

Draw:

```text
HTTP pull
Kali service  <──── request ────  Ubuntu/Windows client
Kali file     ──── response ───▶  destination file

SMB upload
Kali SMB service  ◀──── Windows client copies local file
```

Teaching point: upload/download describes file movement relative to the speaker or service; inbound/outbound describes connection initiation relative to a system or boundary. Require students to name both explicitly.

## Demonstration 2 — Python HTTP and Linux Client

### Setup

```bash
export M02_ROOT="$HOME/CODEC-M02"
sha256sum "$M02_ROOT/http/m02-transfer-note.txt"
python3 -m http.server 8000 \
  --bind 10.10.8.30 \
  --directory "$M02_ROOT/http"
```

Expected start output:

```text
Serving HTTP on 10.10.8.30 port 8000 (http://10.10.8.30:8000/) ...
```

### Student action on Ubuntu

```bash
mkdir -p ~/CODEC-M02
curl --fail --show-error --location \
  http://10.10.8.30:8000/m02-transfer-note.txt \
  --output ~/CODEC-M02/m02-transfer-note.txt

ls -l ~/CODEC-M02/m02-transfer-note.txt
file ~/CODEC-M02/m02-transfer-note.txt
sha256sum ~/CODEC-M02/m02-transfer-note.txt
```

Expected SHA-256:

```text
4060fb0093bdf6713b5e8e638045d2bec1a3c84b006e5c7eb89f0dfd35eeeda7
```

Compare `wget` without requiring a second full practical:

```bash
wget \
  http://10.10.8.30:8000/m02-transfer-note.txt \
  -O ~/CODEC-M02/m02-transfer-note-wget.txt
```

### Ask

- What proves HTTP succeeded?
- What proves the expected file is in the expected path?
- What proves source and destination content match?

Correct answer: HTTP status or client success is only one observation; exact destination and matching SHA-256 are required.

### Common failures

| Symptom | Check | Correction |
|---|---|---|
| Connection refused | Python process and bound address | Start approved service or correct binding |
| Timeout | address, route, permitted path | Verify first-contact reachability; stop if path is unexpected |
| HTTP 404 | URL and served directory | Correct filename or `--directory` value |
| Output file missing | local `--output` path and permissions | Create approved destination and repeat |
| Hash mismatch | source manifest, partial file, wrong file | Stop, remove suspect copy, verify source, retransfer when directed |

## Demonstration 3 — Windows PowerShell HTTP

### Student preparation

```powershell
$M02 = 'C:\Users\Public\Documents\CODEC-M02'
New-Item -ItemType Directory -Path $M02 -Force | Out-Null
```

### Required Windows PowerShell 5.1 transfer

```powershell
Invoke-WebRequest -UseBasicParsing `
  -Uri 'http://10.10.8.30:8000/m02-transfer-sample.bin' `
  -OutFile "$M02\m02-transfer-sample.bin"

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

Explain:

- `-UseBasicParsing` is retained because the delivered shell is Windows PowerShell 5.1.
- In PowerShell 7, web parsing behavior differs and `curl` normally resolves to the external executable rather than the Windows PowerShell alias behavior.
- Use `curl.exe` when the executable is intended:

```powershell
curl.exe --fail --show-error `
  --output "$M02\m02-transfer-note-curl.txt" `
  http://10.10.8.30:8000/m02-transfer-note.txt
```

Do not teach alias ambiguity as a trick. Teach explicit command selection.

## Demonstration 4 — Required LOTL Example: `certutil`

Run only as an instructor demonstration using the benign local file:

```cmd
certutil.exe -urlcache -split -f http://10.10.8.30:8000/m02-transfer-note.txt C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt
```

Verify in PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-note-certutil.txt'
```

Teaching points:

- `certutil.exe` is primarily a certificate-management utility; this use illustrates living off the land.
- Native does not mean invisible, permitted, or preferable.
- Security controls may log or block the action.
- Students do not alter user agents, disable controls, or attempt bypasses.
- Integrity and destination verification remain mandatory.

Stop if the endpoint reports an unexpected alert. Preserve minimal evidence and notify cadre.

## Guided Practice — SCP

### Prepare Ubuntu destination

```bash
ssh ubuntu@10.10.8.10 'mkdir -p /home/ubuntu/CODEC-M02'
```

### Required direction: Kali to Ubuntu

```bash
scp \
  "$HOME/CODEC-M02/http/m02-transfer-script.sh" \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/
```

On first connection, students must compare the displayed host-key context with the assigned target before accepting. They must not accept an unexpected identity reflexively.

Validate:

```bash
ssh ubuntu@10.10.8.10 \
  'ls -l /home/ubuntu/CODEC-M02/m02-transfer-script.sh && sha256sum /home/ubuntu/CODEC-M02/m02-transfer-script.sh'
```

Expected SHA-256:

```text
9ebbd113b16212d99e02d764d5bc07385c7f30162e57cd1f81b5e430cbd66db0
```

Reverse-direction comparison:

```bash
scp \
  ubuntu@10.10.8.10:/home/ubuntu/CODEC-M02/m02-transfer-script.sh \
  "$HOME/CODEC-M02/received/m02-transfer-script-from-ubuntu.sh"
```

Required independent performance is one direction. The reverse direction becomes hands-on only when timing permits.

## Guided Practice — Authenticated SMB

### Prepare Kali share

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
sudo impacket-smbserver \
  share \
  "$HOME/CODEC-M02/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

Expected share:

```text
\\10.10.8.30\share
```

### Windows connection and download

Use a separate command prompt or PowerShell window:

```cmd
net use Z: \\10.10.8.30\share /user:ubuntu ubuntu
copy Z:\m02-transfer-bundle.zip C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip
```

Validate in PowerShell:

```powershell
Get-Item 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip' |
  Select-Object FullName,Length

Get-FileHash -Algorithm SHA256 'C:\Users\Public\Documents\CODEC-M02\m02-transfer-bundle.zip'
```

Expected SHA-256:

```text
DB11800E3BC24C2E821CAA94D013DB6216A777C98BC6580EE353E0EEBB68E2F0
```

### Windows upload

Students create a benign identifier file without personal data:

```powershell
$StudentId = 'STUDENT-ID'
$Upload = "C:\Users\Public\Documents\CODEC-M02\$StudentId-m02-upload.txt"
"$StudentId M02 controlled upload $(Get-Date -Format o)" |
  Set-Content -Encoding UTF8 -Path $Upload
Copy-Item -Path $Upload -Destination 'Z:\'
Get-FileHash -Algorithm SHA256 -Path $Upload
```

On Kali, verify the received file:

```bash
find "$HOME/CODEC-M02/smb" -maxdepth 1 -type f -name '*-m02-upload.txt' -ls
sha256sum "$HOME/CODEC-M02/smb/"*-m02-upload.txt
```

### Disconnect and stop

```cmd
net use Z: /delete /y
```

Stop the foreground Impacket service with `Ctrl+C`. Confirm TCP/445 is no longer owned by the temporary process.

### Common SMB failures

| Symptom | Likely cause | Safe action |
|---|---|---|
| System error 53 | wrong address/share or no listener | verify approved address, share name, and TCP/445 service |
| System error 86 | incorrect credentials | retry disposable lab credential; do not expose password in evidence |
| System error 1219 | conflicting cached connection | `net use * /delete /y`, then reconnect only to approved share |
| Access denied | share/filesystem permission | use approved share and path; do not weaken broad permissions |
| Port bind failure on Kali | Samba or stale service owns 445 | identify owner and stop only the approved conflicting service |

## Independent Readiness Check

Assign each student:

1. one cross-platform HTTP transfer selected from Linux or Windows; and
2. one authenticated workflow selected from SCP or SMB.

The student may use notes and quick references but does not receive step-by-step commands. Require a verbal method-selection rationale before execution.

Required evidence entry:

- source system and relevant address/interface context;
- destination system and exact path;
- transfer direction;
- method and service/listener context;
- authentication context without a secret;
- exact command/action;
- result, size, and SHA-256;
- observation and interpretation;
- limitation or corrective action where applicable;
- material assistance;
- cleanup and final state.

## Troubleshooting Model

Require the student to verbalize the next check before changing commands:

```text
Authorization
→ Source file
→ Destination path
→ Tool availability
→ Listener or service state
→ Address, interface, and route
→ Port reachability
→ Authentication
→ Permissions
→ Transfer progress
→ File integrity
→ Cleanup
```

Do not allow random tool switching. A method change must follow an identified constraint.

### Stop and escalate

Stop immediately when:

- the source or destination is not the assigned system;
- a listener is exposed beyond the isolated network;
- the route or connection reaches an unintended network;
- an unexpected file is received;
- SHA-256 differs after a completed transfer;
- evidence captures a password, private key, token, or unrelated personal data;
- endpoint protection reports unexpected content or behavior;
- the target becomes unstable; or
- the student cannot explain the authorization or path.

## Optional Expansion Governance

Optional workflows are documented in [[02-modules/M02-file-transfers/02-student-notes#Optional Expansion Workflows|student notes]]. Select only after core readiness.

| Expansion | Additional time | Required backend | Use when | Do not use when |
|---|---:|---|---|---|
| Archive transfer | 10–15 min | ZIP/TAR tooling | Students need multi-file packaging and validation | Core evidence or cleanup is incomplete |
| Windows SCP | 10–15 min | Validated Windows OpenSSH | Strong cohort and time remains | OpenSSH state is uncertain |
| Raven HTTP upload | 10–15 min | Raven on Kali | Reinforcing HTTP push after HTTP pull | TCP/8080 conflicts or core upload already consumed time |
| Raven plus Stunnel | 15–20 min more | Raven, Stunnel, OpenSSL | Advanced cohort; certificate lesson is desired | Students may confuse `-k` with normal trust practice |
| FTP | 15–20 min | pyftpdlib | Protocol/service troubleshooting extension | Anonymous write or active/passive complexity would dominate |
| Base64 text-safe transfer | 10–15 min | shell/PowerShell | Text-only channel concept is relevant | Students may treat encoding as encryption |

## Optional Raven Validation

The expected package workflow uses Raven’s `file` multipart field:

```bash
raven 10.10.8.30 8080 \
  --allowed-ip 10.10.8.20 \
  --upload-dir "$HOME/CODEC-M02/uploads" \
  --organize-uploads
```

Windows:

```powershell
curl.exe --fail --show-error `
  -F "file=@C:\Users\Public\Documents\CODEC-M02\m02-transfer-note.txt" `
  http://10.10.8.30:8080/
```

Before delivery, run `raven --help` and a smoke test against the installed package. If the installed form field or path differs, update the lab guide, quick reference, notes, and validation record together. Do not improvise a public upload script.

## Infrastructure-Prevented Fallback

When a VM or required service is unavailable:

1. pair the student temporarily for observable preparation and reasoning;
2. use the controlled expected-output file and one troubleshooting scenario;
3. require the student to select the method, identify the next diagnostic action, compare expected hashes, and complete an evidence entry;
4. record `Infrastructure prevented observation` for the unavailable performance component; and
5. schedule focused re-observation when feasible.

Prepared output supports continuity but does not permanently replace feasible hands-on readiness.

## Evidence Review

Reject or remediate evidence that:

- does not identify source and destination;
- describes an upload/download without connection direction;
- records only a success message and no destination/hash validation;
- contains a credential;
- merges observation and interpretation;
- omits a material failure or assistance event;
- omits cleanup when a temporary listener or mapped share was used; or
- claims readiness when the file or final state was not verified.

## End-of-Module Closeout

- [ ] Python, Impacket, Raven, FTP, Stunnel, or other temporary processes used during delivery are stopped.
- [ ] Windows mapped drives are disconnected.
- [ ] Temporary student files are removed from Ubuntu and Windows as directed.
- [ ] Kali upload and received directories are cleared or retained only through the approved evidence route.
- [ ] No NAT adapter, gateway, DNS, shared folder, or clipboard integration was introduced.
- [ ] Required evidence is submitted.
- [ ] Readiness or remediation state is recorded.
- [ ] The `baseline` snapshot is restored when directed.
- [ ] Issues are recorded in the AAR or improvement backlog.
