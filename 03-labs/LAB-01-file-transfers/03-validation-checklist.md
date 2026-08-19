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

| Item | Value |
|---|---|
| Validator |  |
| Date/time/timezone |  |
| Repository commit |  |
| LAB-01 package/version |  |
| VirtualBox version |  |
| Kali release |  |
| Windows build |  |
| Ubuntu image | 20.04 fixed image |
| Final result | Pass / Conditional pass / Fail |
| Limitations |  |

## 1. Isolation and Addressing

- [ ] Ubuntu and Windows appliances are present.
- [ ] Both VMs use the same host-only network.
- [ ] Network is `10.10.8.0/24`.
- [ ] Kali has `10.10.8.1/24` on the deployment-selected host-only interface.
- [ ] Ubuntu has `10.10.8.10/24`.
- [ ] Windows has `10.10.8.20/24`.
- [ ] No bridged adapter is attached.
- [ ] Temporary NAT is removed or disabled.
- [ ] No default gateway or external DNS is configured on the lab path.
- [ ] Shared folders and clipboard integration are disabled.
- [ ] The actual host-only interface name is recorded; no document or automation requires a fixed name.

Kali:

```bash
ip -brief address
ip route get 10.10.8.10
ip route get 10.10.8.20
ip route | grep '^default' || true
```

## 2. Baseline Snapshots and Accounts

- [ ] Ubuntu `baseline` snapshot restores successfully.
- [ ] Windows `baseline` snapshot restores successfully.
- [ ] `ubuntu/ubuntu` authenticates to Ubuntu SSH.
- [ ] `windows/windows` provides the intended Windows local account state.
- [ ] Temporary service credential `ubuntu/ubuntu` is not a Kali OS account requirement.
- [ ] Replacement or validated instructor demonstration VM is available.

## 3. Controlled Files

From the module source:

```bash
cd 02-modules/M02-file-transfers/assets/exercise-files
sha256sum -c SHA256SUMS
```

- [ ] All manifest entries report `OK`.
- [ ] Files contain no malware, exploit, credential, or sensitive system content.
- [ ] Script-shaped files are benign and labelled transfer-only.
- [ ] Archive contents are listed and benign.
- [ ] Instructor workspace is created with controlled permissions.
- [ ] Public downloads are not required.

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

- [ ] Windows PowerShell 5.1 is available.
- [ ] `curl.exe` is available.
- [ ] Windows OpenSSH client/server are installed for the optional challenge.
- [ ] Endpoint protection is enabled in the approved configuration.

## 5. Required HTTP Smoke Test

Kali:

```bash
python3 -m http.server 8000 \
  --bind 10.10.8.1 \
  --directory "$HOME/CODEC-M02/http"
```

- [ ] Listener binds only to `10.10.8.1:8000`.
- [ ] Only the controlled directory is served.
- [ ] Ubuntu `curl` downloads the note file.
- [ ] Ubuntu `wget` comparison command works.
- [ ] Windows `Invoke-WebRequest -UseBasicParsing` downloads the binary file.
- [ ] Windows `curl.exe` comparison command works.
- [ ] Source and destination SHA-256 values match.
- [ ] HTTP 404 and wrong destination-path behavior are understood and documented.
- [ ] Service stops cleanly.

## 6. Required `certutil` Demonstration

- [ ] Benign local HTTP file downloads with the documented syntax on the delivered Windows image, or prepared fallback output is approved.
- [ ] Endpoint-control response is recorded.
- [ ] No control is disabled or bypassed.
- [ ] Destination SHA-256 is verified.
- [ ] Temporary file is removed.

## 7. Required SCP Smoke Test

- [ ] Ubuntu SSH is listening on TCP/22.
- [ ] Kali can authenticate using `ubuntu/ubuntu`.
- [ ] Required Kali-to-Ubuntu transfer succeeds.
- [ ] Reverse-direction syntax is validated.
- [ ] Host-key behavior is documented.
- [ ] Destination permissions are appropriate.
- [ ] Source and destination SHA-256 values match.
- [ ] Student directory can be removed or reset.

## 8. Required SMB Smoke Test

- [ ] TCP/445 is free before Impacket starts.
- [ ] Conflicting Samba service is stopped only when required.
- [ ] Documented `impacket-smbserver` syntax works on the delivered package.
- [ ] SMB2 support is negotiated.
- [ ] Disposable credentials are required; guest access is not used.
- [ ] Windows maps or accesses `\\10.10.8.1\share`.
- [ ] Windows downloads the controlled archive.
- [ ] Windows uploads a benign student-ID file.
- [ ] Source and destination hashes match in both directions.
- [ ] Mapping disconnects cleanly.
- [ ] Impacket stops and no temporary TCP/445 listener remains.

## 9. Required Troubleshooting Cases

Validate at least one safe correction for each class:

- [ ] wrong address or URL;
- [ ] service not running;
- [ ] wrong port;
- [ ] wrong destination path;
- [ ] permission denied;
- [ ] incorrect credential or stale mapping;
- [ ] partial or incorrect file/hash mismatch;
- [ ] port conflict;
- [ ] endpoint-control alert;
- [ ] listener exposed beyond approved address.

Corrections must not broaden permissions, bind all interfaces, disable controls, or delete identity records blindly.

## 10. Evidence and Cleanup

- [ ] Lightweight evidence report supports source, destination, direction, service context, result, size/hash, troubleshooting, cleanup, and final state.
- [ ] Student filename pattern is available.
- [ ] Passwords and keys are excluded from evidence.
- [ ] Screenshots are optional; text output is preferred.
- [ ] Python and Impacket processes stop.
- [ ] Windows mappings disconnect.
- [ ] Temporary Ubuntu and Windows directories are removed as directed.
- [ ] Kali upload/received directories are cleared or retained only through the approved evidence route.
- [ ] `baseline` reset procedure restores expected state.

## 11. Optional Expansion Validation

Complete only for methods that may be delivered.

### Archive

- [ ] ZIP/TAR creation, listing, extraction, and hash verification work with benign files.

### Windows SCP

- [ ] OpenSSH service/account/path behavior is validated on the fixed Windows image.

### Raven HTTP upload

- [ ] Raven binds to `10.10.8.1`.
- [ ] `--allowed-ip`, `--upload-dir`, and `--organize-uploads` work.
- [ ] Installed multipart field is recorded; the current course workflow expects `files`.
- [ ] Windows `curl.exe -F` upload succeeds.
- [ ] Uploaded file hash matches and cleanup succeeds.

### Raven plus Stunnel

- [ ] Raven binds to `127.0.0.1:8080` only.
- [ ] Stunnel binds to `10.10.8.1:8443`.
- [ ] Known self-signed certificate behavior is documented.
- [ ] `-k` is constrained to the optional lab exercise.
- [ ] Both processes and temporary certificate/configuration files clean up.

### FTP

- [ ] pyftpdlib binds to `10.10.8.1:2121`.
- [ ] Disposable authenticated account works.
- [ ] Anonymous write is disabled.
- [ ] Selected Linux or Windows workflow succeeds.
- [ ] Plaintext limitation is explicitly briefed.
- [ ] Service and files clean up.

### Base64

- [ ] Small benign file encodes and decodes on selected systems.
- [ ] Decoded SHA-256 matches.
- [ ] Student material states encoding is not encryption.

## 12. Presentation and Export

- [ ] Vault validator passes.
- [ ] Presentation validator passes.
- [ ] M02 app-import package builds.
- [ ] Student export builds.
- [ ] Student export includes M02 overview, student notes, presentation, exercise assets, and LAB-01 quick reference as intended.
- [ ] Student export excludes instructor guide, instructor checks, speaker notes, troubleshooting scenarios, lab guide, and validation checklist.
- [ ] Generated packages are manually inspected.

## Final Decision

| Gate | Result | Notes |
|---|---|---|
| Isolation and addressing | Pass / Conditional / Fail |  |
| Core HTTP | Pass / Conditional / Fail |  |
| SCP | Pass / Conditional / Fail |  |
| SMB | Pass / Conditional / Fail |  |
| Integrity and evidence | Pass / Conditional / Fail |  |
| Cleanup/reset | Pass / Conditional / Fail |  |
| Presentation/export | Pass / Conditional / Fail |  |
| Optional expansions selected | Pass / Not selected / Fail |  |

A conditional pass must identify the unavailable observation, approved fallback, owner, and resolution point. A fail blocks normal M02 practical delivery.
