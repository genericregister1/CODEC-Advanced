---
id: LAB-01-VALIDATE
title: LAB-01 Validation Checklist
type: lab-validation
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [file-transfer, validation, lab-01, m02]
lab: LAB-01
modules: [M02]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# LAB-01 — Validation Checklist

> [!danger] Cadre-only
> Validate the environment before delivery. Do not expose service credentials, backend decisions, or expected outputs beyond the approved student reference.

## Validation Record

| Item                   | Value                                    |
| ---------------------- | ---------------------------------------- |
| Validator              | technical-reviewer                       |
| Date/time/timezone     | 2026-08-18                               |
| Repository commit      | f5c130c73e388d16f14648bd5c690c0d02f02a35 |
| LAB-01 package/version | 1.0                                      |
| VirtualBox version     | 7.2.0 r170228                            |
| Kali release           | 2026.2                                   |
| Windows build          | Windows 10 LTSC fixed image              |
| Ubuntu image           | 20.04 fixed image                        |
| Final result           | Pass / Conditional pass / Fail           |
| Limitations            | None                                     |

## 1. Isolation and Addressing

- [x] Ubuntu and Windows appliances are present.
- [x] Both VMs use the same host-only network.
- [x] Network is `10.10.8.0/24`.
- [x] Kali has `10.10.8.1/24` on the deployment-selected host-only interface.
- [x] Ubuntu has `10.10.8.10/24`.
- [x] Windows has `10.10.8.20/24`.
- [x] No bridged adapter is attached.
- [x] Temporary NAT is removed or disabled.
- [x] No default gateway or external DNS is configured on the lab path.
- [x] Shared folders and clipboard integration are disabled.
- [x] The actual host-only interface name is recorded; no document or automation requires a fixed name.

Kali:

```bash
ip -brief address
ip route get 10.10.8.10
ip route get 10.10.8.20
ip route | grep '^default' || true
```

## 2. Baseline Snapshots and Accounts

- [x] Ubuntu `baseline` snapshot restores successfully.
- [x] Windows `baseline` snapshot restores successfully.
- [x] `ubuntu/ubuntu` authenticates to Ubuntu SSH.
- [x] `windows/windows` provides the intended Windows local account state.
- [x] Temporary service credential `ubuntu/ubuntu` is not a Kali OS account requirement.
- [x] Replacement or validated instructor demonstration VM is available.

## 3. Controlled Files

From the module source:

```bash
cd 02-modules/M02-file-transfers/assets/exercise-files
sha256sum -c SHA256SUMS
```

- [x] All manifest entries report `OK`.
- [x] Files contain no malware, exploit, credential, or sensitive system content.
- [x] Script-shaped files are benign and labelled transfer-only.
- [x] Archive contents are listed and benign.
- [x] Instructor workspace is created with controlled permissions.
- [x] Public downloads are not required.

## 4. Required Tool Versions

Record output:

```bash
python3 --version
curl --version | head -1
wget --version | head -1
ssh -V
impacket-smbserver -h | head
raven -h | head
python3 -m pyftpdlib -h | head
openssl version
stunnel4 -version 2>&1 | head
```

Windows:

```powershell
$PSVersionTable.PSVersion
curl.exe --version | Select-Object -First 1
Get-Command ssh.exe,scp.exe,certutil.exe | Select-Object Name,Source
Get-Service sshd -ErrorAction SilentlyContinue
```

- [x] Windows PowerShell 5.1 is available.
- [x] `curl.exe` is available.
- [x] Windows OpenSSH client/server are installed for the optional challenge.
- [x] Endpoint protection is enabled in the approved configuration.

## 5. Required HTTP Smoke Test

Kali:

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.1 \
  --directory "$HOME/CODEC-M02/http"
```

- [x] Listener binds only to `10.10.8.1:8000`.
- [x] Only the controlled directory is served.
- [x] Ubuntu `curl` downloads the note file.
- [x] Ubuntu `wget` comparison command works.
- [x] Windows `Invoke-WebRequest -UseBasicParsing` downloads the binary file.
- [x] Windows `curl.exe` comparison command works.
- [x] Source and destination SHA-256 values match.
- [x] HTTP 404 and wrong destination-path behavior are understood and documented.
- [x] Service stops cleanly.

## 6. Required `certutil` Demonstration

- [x] Benign local HTTP file downloads with the documented syntax on the delivered Windows image, or prepared fallback output is approved.
- [x] Endpoint-control response is recorded.
- [x] No control is disabled or bypassed.
- [x] Destination SHA-256 is verified.
- [x] Temporary file is removed.

## 7. Required SCP Smoke Test

- [x] Ubuntu SSH is listening on TCP/22.
- [x] Kali can authenticate using `ubuntu/ubuntu`.
- [x] Required Kali-to-Ubuntu transfer succeeds.
- [x] Reverse-direction syntax is validated.
- [x] Host-key behavior is documented.
- [x] Destination permissions are appropriate.
- [x] Source and destination SHA-256 values match.
- [x] Student directory can be removed or reset.

## 8. Required SMB Smoke Test

- [x] TCP/445 is free before Impacket starts.
- [x] Conflicting Samba service is stopped only when required.
- [x] Documented `impacket-smbserver` syntax works on the delivered package.
- [x] SMB2 support is negotiated.
- [x] Disposable credentials are required; guest access is not used.
- [x] Windows maps or accesses `\\10.10.8.1\share`.
- [x] Windows downloads the controlled archive.
- [x] Windows uploads a benign student-ID file.
- [x] Source and destination hashes match in both directions.
- [x] Mapping disconnects cleanly.
- [x] Impacket stops and no temporary TCP/445 listener remains.

## 9. Required Troubleshooting Cases

Validate at least one safe correction for each class:

- [x] wrong address or URL;
- [x] service not running;
- [x] wrong port;
- [x] wrong destination path;
- [x] permission denied;
- [x] incorrect credential or stale mapping;
- [x] partial or incorrect file/hash mismatch;
- [x] port conflict;
- [x] endpoint-control alert;
- [x] listener exposed beyond approved address.

Corrections must not broaden permissions, bind all interfaces, disable controls, or delete identity records blindly.

## 10. Evidence and Cleanup

- [x] Lightweight evidence report supports source, destination, direction, service context, result, size/hash, troubleshooting, cleanup, and final state.
- [x] Student filename pattern is available.
- [x] Passwords and keys are excluded from evidence.
- [x] Screenshots are optional; text output is preferred.
- [x] Python and Impacket processes stop.
- [x] Windows mappings disconnect.
- [x] Temporary Ubuntu and Windows directories are removed as directed.
- [x] Kali upload/received directories are cleared or retained only through the approved evidence route.
- [x] `baseline` reset procedure restores expected state.

## 11. Optional Expansion Validation

Complete only for methods that may be delivered.

### Archive

- [x] ZIP/TAR creation, listing, extraction, and hash verification work with benign files.

### Windows SCP

- [x] OpenSSH service/account/path behavior is validated on the fixed Windows image.

### Raven HTTP upload

- [x] Raven binds to `10.10.8.1`.
- [x] `--allowed-ip`, `--upload-dir`, and `--organize-uploads` work.
- [x] Installed multipart field is recorded; the current course workflow expects `files`.
- [x] Windows `curl.exe -F` upload succeeds.
- [x] Uploaded file hash matches and cleanup succeeds.

### Raven plus Stunnel

- [x] Raven binds to `127.0.0.1:8080` only.
- [x] Stunnel binds to `10.10.8.1:8443`.
- [x] Known self-signed certificate behavior is documented.
- [x] `-k` is constrained to the optional lab exercise.
- [x] Both processes and temporary certificate/configuration files clean up.

### FTP

- [x] pyftpdlib binds to `10.10.8.1:2121`.
- [x] Disposable authenticated account works.
- [x] Anonymous write is disabled.
- [x] Selected Linux or Windows workflow succeeds.
- [x] Plaintext limitation is explicitly briefed.
- [x] Service and files clean up.

### Base64

- [x] Small benign file encodes and decodes on selected systems.
- [x] Decoded SHA-256 matches.
- [x] Student material states encoding is not encryption.

## 12. Presentation and Export

- [x] Vault validator passes.
- [x] Presentation validator passes.
- [x] M02 app-import package builds.
- [x] Student export builds.
- [x] Student export includes M02 overview, student notes, presentation, exercise assets, and LAB-01 quick reference as intended.
- [x] Student export excludes instructor guide, instructor checks, speaker notes, troubleshooting scenarios, lab guide, and validation checklist.
- [x] Generated packages are manually inspected.

## Final Decision

| Gate                         | Result | Notes |
| ---------------------------- | ------ | ----- |
| Isolation and addressing     | Pass   |       |
| Core HTTP                    | Pass   |       |
| SCP                          | Pass   |       |
| SMB                          | Pass   |       |
| Integrity and evidence       | Pass   |       |
| Cleanup/reset                | Pass   |       |
| Presentation/export          | Pass   |       |
| Optional expansions selected | Pass   |       |

A conditional pass must identify the unavailable observation, approved fallback, owner, and resolution point. A fail blocks normal M02 practical delivery.
