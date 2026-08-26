---
id: M02-REFS
title: M02 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [file-transfer, technical-reference, version-sensitive]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 References

## Repository-Authoritative Sources

| Source                                                                                                                                      | Use in M02                                                                                                       | Authority                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ |
| [[../../00-course/course-objectives#CO-03 — File Transfers\|CO-03 — File Transfers]]                                                        | Required capability, integrity, safeguards, troubleshooting, evidence, and cleanup                               | Course objective                                 |
| [[../../01-program/program-of-instruction#Day 02 — M01 Information Gathering, M02 File Transfers, M03 Scanning and Enumeration\|Day 2 POI]] | `P1-M02-01` 45-minute concept block and `P1-M02-LAB` 105-minute practical block                                  | Scheduling                                       |
| [[../../01-program/module-sequence\|Module sequence]]                                                                                       | M00 prerequisite, M01 research/evidence discipline, M02 non-blocking context boundary, M03 downstream dependency | Program sequence                                 |
| [[../../03-labs/LAB-01-file-transfers/01-lab-guide\|LAB-01 guide]]                                                                          | Topology, accounts, services, snapshots, reset, and backend validation                                           | Laboratory                                       |
| [[../../04-assessments/reporting/lightweight-evidence-report\|Lightweight evidence report]]                                                 | Course-wide evidence structure                                                                                   | Assessment/reporting                             |


## External Primary Technical References

| Source | Version or date checked | Use in module | Last validated |
|---|---|---|---|
| Python documentation — `http.server` command-line interface | Python 3.11–3.14 documentation | `-m http.server`, default TCP/8000, `--bind`, and `--directory`; security limitation of a development server | 2026-08-03 |
| Microsoft Learn — `Invoke-WebRequest`, Windows PowerShell 5.1 | Current documentation checked 2026-08-03 | `-Uri`, `-OutFile`, `-UseBasicParsing`, and Windows PowerShell alias behavior | 2026-08-03 |
| Microsoft Learn — `Get-FileHash` | Current documentation checked 2026-08-03 | SHA-256 verification on Windows | 2026-08-03 |
| Microsoft Learn — OpenSSH for Windows overview | Last updated 2025-02-20 | Windows `ssh`, `sshd`, `scp`, and `sftp` availability and optional-feature dependency | 2026-08-03 |
| OpenSSH manual — `scp` | Current OpenBSD manual | Local/remote path syntax and SSH transport | 2026-08-03 |
| curl manual | Current manual checked 2026-08-03 | `--fail`, `--show-error`, `--location`, `--output`, FTP, and multipart upload syntax | 2026-08-03 |
| Kali Linux Tools — Impacket | Current Kali package documentation | Impacket availability; exact `smbserver` CLI remains delivery-image validated | 2026-08-03 |
| Kali Linux Tools — Raven 1.1.0 | Updated 2025-12-09 | `lhost`, `lport`, `--allowed-ip`, `--upload-dir`, and `--organize-uploads` | 2026-08-03 |
| pyftpdlib documentation — command-line usage | Current documentation checked 2026-08-03 | `--interface`, `--port`, `--directory`, `--username`, `--password`, and `--write` | 2026-08-03 |
| Microsoft Learn — `certutil` | Current documentation checked 2026-08-03 | Native utility awareness and version-sensitive URL-cache behavior | 2026-08-03 |
| Microsoft Learn — BITS / `Start-BitsTransfer` | Current documentation checked 2026-08-03 | Reference-only Windows background-transfer awareness | 2026-08-03 |
| OpenSSL documentation | Delivered version to be recorded | Optional certificate and Stunnel preparation | Delivery validation required |
| Stunnel documentation | Delivered version to be recorded | Optional TLS termination in front of Raven | Delivery validation required |

## Version-Sensitive Notes

### Windows PowerShell 5.1

The delivered Windows shell is Windows PowerShell 5.1. M02 writes `Invoke-WebRequest -UseBasicParsing` explicitly. Current Microsoft guidance also uses `-UseBasicParsing` to avoid full page parsing behavior in Windows PowerShell 5.1. PowerShell 7 differences are explained but not made a delivery dependency.

In Windows PowerShell 5.1, `curl` and `wget` can resolve to `Invoke-WebRequest` aliases. M02 writes `curl.exe` when the external executable is intended.

### Python HTTP

Python binds to all interfaces by default. M02 always specifies `--bind 10.10.8.30` and a controlled `--directory`. The server is used only in the isolated laboratory and is stopped after activity. Symbolic links or uncontrolled files must not be placed in the served directory.

### Impacket SMB server

The course workflow expects support for:

```text
impacket-smbserver SHARE PATH -smb2support -user USER -password PASSWORD
```

The exact package command, executable name, option order, authentication behavior, SMB2 negotiation, write access, and cleanup must be smoke-tested on the delivered Kali image. Do not substitute anonymous guest access.

### Raven

Kali Raven 1.1.0 documents the listener, allowed-client, upload-directory, and organization options used in M02. The installed package’s accepted multipart field and response path must be validated before optional delivery. The current course workflow expects the `file` field. If the delivered package differs, update student notes, lab guide, quick reference, and validation record together.

### FTP

pyftpdlib command-line authentication and write options are version-sensitive. The optional workflow uses TCP/2121, an explicit bound address, a controlled directory, and disposable credentials. Anonymous writable FTP is not approved.

### `certutil`

The `certutil` URL download syntax is a required instructor demonstration only and must be tested on the delivered Windows 10 image. Security controls may log or block it. Do not disable controls or introduce another native binary when the demonstration is unavailable; use prepared output and explain the limitation.

### Windows OpenSSH

The approved Windows image includes OpenSSH client and server. Windows SCP remains optional. Validate service state, account mapping, destination-path syntax, and host-key behavior before using the challenge.

### Optional HTTPS

Raven itself provides HTTP upload. Stunnel provides the TLS layer. The optional self-signed workflow uses `curl.exe -k` only for the known isolated-lab certificate. It must be presented as a controlled exception, not a normal trust model.

## Technical Validation Record Required Before Delivery

Record in the LAB-01 validation checklist:

- Kali, Python, curl, OpenSSH, Impacket, Raven, pyftpdlib, OpenSSL, and Stunnel versions;
- Windows build, Windows PowerShell version, `curl.exe` version, OpenSSH state, and `certutil` result;
- exact controlled file hashes;
- Python listener binding and served-directory behavior;
- SCP in the required direction;
- authenticated SMB download/upload and cleanup;
- Raven multipart field if optional Raven may be delivered;
- optional FTP authentication and write behavior if selected; and
- student/cadre export and presentation-build results.

