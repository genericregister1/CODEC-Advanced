---
id: M02-OVERVIEW
title: M02 — File Transfers
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-26
tags: [file-transfer, http, scp, smb, integrity, troubleshooting]
module: M02
phase: phase-1
capability_area: operations
optional: false
duration_minutes: 150
concept_minutes: 45
demonstration_practice_minutes: 105
delivery_segments_minutes: [45, 10, 15, 15, 20, 20, 15, 10]
primary_course_objective: CO-03
reinforced_course_objectives: [CO-01, CO-02]
course_objectives: [CO-03, CO-01, CO-02]
poi_activities: [P1-M02-01, P1-M02-LAB]
labs: [LAB-01]
prerequisites: [M00]
enables: [M03, M04, M10, M11, M12, P2-OPS]
module_objectives: [M02-LO-01, M02-LO-02, M02-LO-03, M02-LO-04, M02-LO-05, M02-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 — File Transfers

## Purpose

M02 establishes a small, dependable set of file-transfer workflows for Linux and Windows systems. Students learn to identify the source and destination, determine client and service roles, select a method based on operating system, connectivity, authentication, permissions, and connection direction, complete an approved transfer, verify the exact destination and SHA-256 integrity, preserve minimum sufficient evidence, troubleshoot routine failures, and remove temporary services and files.

The module deliberately prioritizes transferable reasoning and four rock-solid workflows over an exhaustive catalogue of transfer tools.

## Operational Relevance

Later course activity repeatedly requires students to move approved tools, scripts, evidence, archives, and other supporting files between the source system and authorized targets. A successful command alone is not sufficient. The operator must know where the file came from, where it was written, whether it arrived intact, what service or credential enabled the transfer, whether the connection direction was permitted, and whether the temporary infrastructure was removed.

## Scope

### Required capability

- Apply the M02 decision model: authorization, source, destination, operating systems, available tools, service state, direction, authentication, permissions, integrity, evidence, and cleanup.
- Start a temporary Python HTTP service on the approved Kali host-only address and TCP/8000.
- Download a benign file to Ubuntu using `curl`; compare the equivalent `wget` workflow.
- Download a benign file to Windows 10 using Windows PowerShell 5.1 `Invoke-WebRequest`; distinguish `curl.exe` from PowerShell aliases and PowerShell 7 behavior.
- Transfer files between Kali and Ubuntu using authenticated SCP in one required direction and explain the reverse direction.
- Transfer files between Kali and Windows using an authenticated Impacket SMB share and a Windows mapped-drive or UNC workflow.
- Verify exact destination, size, type where relevant, ownership or permissions where relevant, and SHA-256 integrity.
- Record one complete lightweight evidence entry for an independent transfer workflow.
- Troubleshoot routine service, route, port, authentication, permission, path, progress, and integrity failures.
- Stop temporary listeners, disconnect mappings, remove temporary files, and confirm final state.
- Observe one instructor demonstration of `certutil` as a Windows living-off-the-land transfer example without treating it as a default or bypass technique.

### Optional expansion

The student notes include complete optional workflows for:

- one controlled FTP transfer using `pyftpdlib`;
- Raven HTTP upload;
- Raven behind Stunnel for an instructor-controlled HTTPS extension;
- base64 text-safe transfer with explicit encoding-versus-encryption boundaries;
- archive creation, transfer, extraction, and integrity checking; and
- Windows SCP where the installed OpenSSH client/server state is validated.

Optional expansion is delivered only after all students reach the required readiness standard. It does not contribute to the scheduled 150-minute core allocation.

### Reference-only awareness

- SFTP as an interactive interface over SSH.
- PowerShell `System.Net.WebClient` as a legacy compatibility method.
- BITS and `Start-BitsTransfer`.
- Netcat/Ncat, Bash `/dev/tcp`, and OpenSSL raw transfer patterns.
- PHP, Apache, IIS, Samba, and `vsftpd` as alternative service implementations.
- Browser-based download and the LOLBAS/GTFOBins catalogues.

### Explicit exclusions

- Download-and-execute pipelines, fileless execution, or execution of transferred content.
- Public-Internet downloads during the assessed laboratory.
- Uncontrolled offensive payloads, real credential stores, sensitive system files, or unrelated personal data.
- User-agent modification, certificate-trust bypasses, or production-control evasion.
- Uncommon environment-specific native-binary transfer variants, WebDAV practical configuration, TFTP, RDP redirection, VirtualBox shared folders, and Windows administrative shares.
- Transfers through intermediate hosts, pivoting, tunnelling, persistence, lateral movement, or data-exfiltration exercises.
- Disabling endpoint protection or weakening system-wide security controls.

## Nominal Duration

**150 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M02-01` | Purpose, authorization, transfer roles, method-selection model, validation, evidence, troubleshooting, and `certutil` demonstration | 45 min |
| `P1-M02-LAB` | Readiness checks, HTTP, SCP, SMB, independent transfer, evidence, cleanup, and readiness decision | 105 min |

Cross-module transition, breaks, daily integration, and closeout remain controlled by the POI.

## Prerequisites and M01 Boundary

M00 is the only required module prerequisite. Students need:

- approved-scope and stop-work discipline;
- basic Linux and Windows command-line navigation;
- basic addressing, ports, routes, and connectivity interpretation;
- the course evidence model; and
- a prepared bare-metal Kali workstation with the assigned Ubuntu and Windows VMs.

M01 research and evidence discipline supports M02, but M02 does not depend on a student-generated M01 target record. The instructor supplies the minimum approved context: source system, destination system, addresses, file identity, transfer objective, permitted direction, and any required credentials.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M02-LO-01** | Select and justify an approved transfer method. | Given approved source and destination systems, a benign file, available connectivity and tools, and the M02 decision model. | Correctly identifies source, destination, client, service, push/pull relationship, connection direction, authentication, permissions, integrity requirement, stop conditions, and cleanup obligation before transfer. | Method-selection explanation and instructor questioning |
| **M02-LO-02** | Configure and use temporary HTTP transfer workflows for Linux and Windows. | Given Kali at the approved host-only address, Ubuntu, Windows 10, TCP/8000, and the controlled exercise files. | Starts a Python HTTP service bound only to the approved address; downloads to the exact Linux and Windows destinations using the approved clients; interprets representative output; verifies the result; and stops the service. | Service output, destination files, hashes, and cleanup observation |
| **M02-LO-03** | Transfer an approved file using authenticated SCP. | Given Kali, Ubuntu OpenSSH, the disposable `ubuntu/ubuntu` lab account, an approved remote path, and the controlled file set. | Constructs the correct local and remote paths, handles the host-key and password prompts appropriately, completes the assigned direction, verifies destination and SHA-256, and explains the reverse direction. | SCP result, destination validation, and instructor observation |
| **M02-LO-04** | Transfer an approved file using authenticated SMB. | Given Kali Impacket tooling, a temporary authenticated share, Windows 10, an approved destination, and disposable service credentials. | Starts or uses the approved share, authenticates without exposing credentials in evidence, downloads and/or uploads using the mapped or UNC path, verifies file integrity, disconnects the mapping, and stops the service. | SMB connection/output, destination/source hashes, and cleanup observation |
| **M02-LO-05** | Validate and document a completed transfer. | Given a required transfer workflow and the course lightweight evidence model. | Records exact source, destination, direction, method, service context, command, result, size, SHA-256, observation, interpretation, limitation, corrective action where relevant, material assistance, cleanup, and final state using minimum sufficient evidence. | One complete lightweight evidence entry |
| **M02-LO-06** | Diagnose and safely resolve routine transfer failures. | Given a failed or incomplete transfer caused by one approved fault. | Applies the sequence authorization → source file → destination path → tool → service → address/route → port → authentication → permissions → progress → integrity → cleanup; corrects the fault without broadening scope or weakening controls; or stops and escalates when required. | Instructor observation and troubleshooting explanation |

## Course and Program Mapping

| Relationship                 | Mapping                                                                                                                                                                                                              |
| ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Primary course objective     | [[../../00-course/course-objectives#CO-03 — File Transfers\|CO-03]]                                                                                                                                                  |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01 — Authorization, Scope, Safety, and Evidence Discipline\|CO-01]]; [[../../00-course/course-objectives#CO-02 — Information Collection, Analysis, and Communication\|CO-02]] |
| Required POI activities      | `P1-M02-01`; `P1-M02-LAB`                                                                                                                                                                                            |
| Direct laboratory            | [[../../03-labs/LAB-01-file-transfers/02-quick-reference\|LAB-01 — File Transfers]]                                                                                                                                  |

## Downstream Enablement

M02 directly prepares students to:

- retrieve and preserve approved scanning and enumeration files in M03;
- move controlled proof-of-concept source, compiled files, and evidence in M04;
- move approved tools and output during later exploitation and privilege-escalation modules;
- use authenticated Windows and Linux transfer channels in Active Directory activities;
- reason about transfer direction before later pivoting or tunnelling work;
- verify archives and supporting files in M12; and
- select safe, traceable transfer methods during Phase 2.

M02 does not teach pivoting, tunnelling, persistence, or data exfiltration.

## Completion and Readiness Criteria

A student is ready to proceed when the instructor has observed that the student can:

1. identify source, destination, client, service, push/pull, and connection direction;
2. select an approved method using the decision model;
3. complete the guided HTTP, SCP, and SMB workflows safely;
4. independently complete one cross-platform HTTP transfer and one authenticated workflow using references;
5. verify exact destination, size, and SHA-256;
6. diagnose one routine failure systematically;
7. submit one sufficient evidence entry;
8. remove temporary services, mappings, and files; and
9. state at least one method limitation and one stop condition.

An unresolved readiness gap blocks unsupervised file-transfer activity in later modules but does not automatically block attendance. Remediation targets only the missing component.

## Student Navigation

- [[02-modules/M02-file-transfers/02-student-notes|Student notes]]
- [[../../03-labs/LAB-01-file-transfers/02-quick-reference|LAB-01 quick reference]]
- [[../../04-assessments/reporting/lightweight-evidence-report|Lightweight evidence report]]
- Use the M02 presentation package supplied for the cohort.
