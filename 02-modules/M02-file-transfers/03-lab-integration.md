---
id: M02-LABS
title: M02 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [lab-01, file-transfer, http, scp, smb, integration]
module: M02
labs: [LAB-01]
module_objectives: [M02-LO-01, M02-LO-02, M02-LO-03, M02-LO-04, M02-LO-05, M02-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Lab Integration

## Authoritative Laboratory

| Lab                                                                              | M02 role                                                                               | Student reference                                                                  | Cadre references                                                                                                                                                 |
| -------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[../../03-labs/LAB-01-file-transfers/00-lab-overview\|LAB-01 — File Transfers]] | Required HTTP, SCP, SMB, verification, troubleshooting, evidence, and cleanup practice | [[../../03-labs/LAB-01-file-transfers/02-quick-reference\|LAB-01 quick reference]] | [[../../03-labs/LAB-01-file-transfers/01-lab-guide\|LAB-01 guide]]; [[../../03-labs/LAB-01-file-transfers/03-validation-checklist\|LAB-01 validation checklist]] |

LAB-01 owns topology, accounts, service installation, snapshots, reset, validation, and infrastructure troubleshooting. M02 owns the instructional sequence, readiness standard, evidence expectations, and method classifications.

## Required Topology and Roles

| System | Expected address | Required M02 role |
|---|---:|---|
| Bare-metal Kali source system | `10.10.8.30/24` | Controlled file source; temporary Python HTTP and Impacket SMB service host |
| Ubuntu 20.04 `ubu-ws` | `10.10.8.10/24` | Linux HTTP client and authenticated SCP endpoint |
| Windows 10 Pro `WINDOWS-TRANSFER` | `10.10.8.20/24` | Windows HTTP client and authenticated SMB client |

The isolated path is `10.10.8.0/24` with no default gateway, DNS, or Internet. The actual host-only interface name is deployment-dependent and must not be hard-coded. Backend operators and the rangemaster identify the interface carrying `10.10.8.30/24` during validation.

## Required Service Baseline

| Component | Required state | Delivery use |
|---|---|---|
| Python 3 on Kali | Installed; TCP/8000 free before activity | Required HTTP service |
| Ubuntu OpenSSH | Running from the `baseline` snapshot | Required SCP endpoint |
| Impacket SMB server on Kali | Installed; TCP/445 free; Samba stopped when necessary | Required authenticated SMB workflow |
| Windows PowerShell 5.1 | Available | Required `Invoke-WebRequest` and hashing |
| Windows `curl.exe` | Available | Demonstration comparison and optional Raven/FTP use |
| Windows OpenSSH client/server | Installed | Optional Windows SCP challenge only |
| Hash tools | `sha256sum` and `Get-FileHash` available | Required integrity verification |
| Endpoint protection | Enabled in approved lab configuration | Benign-file control and stop-condition observation |

Existing FTP, WebDAV, Apache, IIS, Samba, Raven, Stunnel, or other LAB-01 components may remain installed or configured when they do not conflict. They are not part of the required M02 readiness baseline unless explicitly selected as optional expansion.

## Objective-to-Lab Mapping

| Objective | LAB-01 activity | Observable evidence |
|---|---|---|
| M02-LO-01 | Select a method for an instructor-provided source, destination, direction, and service condition | Correct role/direction explanation and justified selection |
| M02-LO-02 | Kali Python HTTP to Ubuntu and Windows | Bound listener, successful download, exact destination, size/hash, stopped service |
| M02-LO-03 | Kali-to-Ubuntu SCP; reverse direction explained or demonstrated | Correct local/remote path, host-key handling, transfer result, hash |
| M02-LO-04 | Authenticated Impacket SMB between Kali and Windows | Share start, connection, download/upload, hash, mapping disconnect, service stop |
| M02-LO-05 | Independent HTTP plus authenticated workflow | One complete lightweight evidence record |
| M02-LO-06 | One controlled failure | Ordered diagnosis, safe correction or stop/escalation, final validation |

## Controlled Exercise Files

The authoritative benign files are under:

```text
02-modules/M02-file-transfers/assets/exercise-files/
```

Required package:

- `m02-transfer-note.txt`;
- `m02-transfer-sample.bin`;
- `m02-transfer-script.ps1` and `m02-transfer-script.sh`, transferred but not executed;
- `m02-transfer-bundle.zip` for optional archive work; and
- `SHA256SUMS`.

The instructor validates the source package before copying it into the Kali course workspace. Public payloads, externally hosted scripts, real credentials, and sensitive system files are prohibited.

## Required Practical Sequence

1. Confirm the first-contact state for the host, service, and port being used.
2. Start Python HTTP on Kali, bound to `10.10.8.30`, serving only the controlled directory.
3. Complete Linux HTTP download and validation.
4. Complete Windows PowerShell HTTP download and validation.
5. Complete one required SCP direction and explain the reverse.
6. Start an authenticated temporary SMB share on Kali.
7. Complete Windows SMB download and upload, then validate both copies.
8. Complete an independent HTTP workflow and one independently selected authenticated workflow.
9. Submit one lightweight evidence record.
10. Stop listeners, disconnect mappings, remove temporary files as directed, and confirm final state.

Do not reduce the independent check or closeout period to introduce optional methods.

## Optional Expansion Boundary

The following may be activated only after all students reach the required readiness standard:

| Expansion | LAB dependency | Validation requirement |
|---|---|---|
| Archive transfer | ZIP/TAR tooling | List contents, controlled extraction, source and destination hashes |
| Windows SCP | Windows OpenSSH client/server | Confirm service/account/path behavior on the delivered image |
| Raven HTTP upload | Raven on Kali | Confirm installed CLI and accepted multipart field before delivery |
| Raven plus Stunnel | Raven, Stunnel, OpenSSL | Confirm local-only Raven backend, bound TLS listener, known certificate behavior |
| FTP | pyftpdlib | Confirm authenticated read/write behavior on bound address and selected port |
| Base64 | Shell/PowerShell | Use small benign file; explicitly assess encoding-versus-encryption understanding |

WebDAV practical configuration, TFTP, RDP redirection, shared folders, administrative shares, intermediate hosts, pivoting, tunnelling, download-and-execute activity, and control-bypass techniques are outside M02.

## Evidence Requirements

Use [[../../04-assessments/reporting/lightweight-evidence-report|the course lightweight evidence report]]. The independent record must identify:

- source and destination systems;
- exact destination path;
- file direction and connection direction;
- method and service/listener context;
- authentication context without secrets;
- exact command or action;
- result, size, and SHA-256;
- observation and interpretation;
- limitation, corrective action, and material assistance where relevant;
- cleanup; and
- final state.

Screenshots are optional. Prefer copied text output for commands, paths, and hashes.

## Reset and Recovery

Use the `baseline` snapshot for Ubuntu and Windows. Reset is required when:

- a VM becomes unstable;
- a service or account state no longer matches the validated baseline;
- a student action materially changes required permissions or configuration;
- endpoint protection state changes unexpectedly; or
- cleanup cannot restore the required final state confidently.

Routine reset between required HTTP, SCP, and SMB workflows is not necessary when state remains controlled.

## Infrastructure-Prevented Alternative

When a required VM or service is unavailable:

1. pair the student temporarily for observable preparation and reasoning;
2. use `assets/demonstrations/expected-core-output.txt` and one controlled troubleshooting scenario;
3. require method selection, path/direction analysis, expected-hash comparison, and an evidence entry;
4. record `Infrastructure prevented observation`; and
5. complete focused re-observation later when feasible.

Prepared outputs support continuity but do not permanently replace feasible hands-on performance.

## Deferred Laboratory Work

The broader LAB-01 package retains optional and reference service variants. Full rationalization of every persistent service, packet-capture exercise, and cross-platform permutation remains deferred to the course-wide laboratory review. M02 implementation changes only the readiness baseline, student quick reference, validation focus, interface-name assumptions, and directly required backend controls.
