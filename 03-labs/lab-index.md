---
id: DOC-041
title: Lab Index
type: lab-index
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [labs, index, deployment, validation]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# Labs Index

> [!abstract] Practical lab repository
> Central navigation for prepared VirtualBox appliances, per-lab guide files, lab-specific student quick references, cadre validation checklists, lab scripts, and course-wide shared quick references.

## Repository Navigation

| Area                            | Location                                                                                                          | Purpose                                                  |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| Lab home                        | [[03-labs/README\|Laboratories]]                                                                                  | Lab governance and delivery boundary                     |
| Course-wide common cheat sheets | [[06-resources/shared-quick-reference/common-cheatsheets/00-common-cheatsheets-index\|Common Cheat Sheets Index]] | Student-safe reusable references across modules and labs |
| Lab export manifest             | [[03-labs/lab-export-manifest\|Laboratory Student Export Manifest]]                                               | Lab-specific student package allowlist                   |
| Shared lab support              | [[03-labs/shared/README\|LAB Shared Support]]                                                                     | Cross-lab deployment and automation support              |

## Lab Documentation

| Lab                                           | Overview                                                                       | Cadre guide                                                              | Student quick reference                                                                  | Cadre validation                                                                                   | Scripts                                                                      |
| --------------------------------------------- | ------------------------------------------------------------------------------ | ------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| LAB-01 — File Transfers                       | [[03-labs/LAB-01-file-transfers/00-lab-overview\|Overview]]                    | [[03-labs/LAB-01-file-transfers/01-lab-guide\|Guide]]                    | [[03-labs/LAB-01-file-transfers/02-quick-reference\|Quick reference]]                    | [[03-labs/LAB-01-file-transfers/03-validation-checklist\|Validation checklist]]                    | [[03-labs/LAB-01-file-transfers/scripts/README\|Scripts]]                    |
| LAB-02 — Scanning, Enumeration & Exploitation | [[03-labs/LAB-02-scanning-enumeration-exploitation/00-lab-overview\|Overview]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\|Guide]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference\|Quick reference]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/03-validation-checklist\|Validation checklist]] | [[03-labs/LAB-02-scanning-enumeration-exploitation/scripts/README\|Scripts]] |
| LAB-03 — Play Ground                          | [[03-labs/LAB-03-play-ground/00-lab-overview\|Overview]]                       | [[03-labs/LAB-03-play-ground/01-lab-guide\|Guide]]                       | [[03-labs/LAB-03-play-ground/02-quick-reference\|Quick reference]]                       | [[03-labs/LAB-03-play-ground/03-validation-checklist\|Validation checklist]]                       | [[03-labs/LAB-03-play-ground/scripts/README\|Scripts]]                       |
| LAB-04 — Proving Grounds                      | [[03-labs/LAB-04-proving-grounds/00-lab-overview\|Overview]]                   | [[03-labs/LAB-04-proving-grounds/01-lab-guide\|Guide]]                   | [[03-labs/LAB-04-proving-grounds/02-quick-reference\|Quick reference]]                   | [[03-labs/LAB-04-proving-grounds/03-validation-checklist\|Validation checklist]]                   | [[03-labs/LAB-04-proving-grounds/scripts/README\|Scripts]]                   |
| LAB-05 — Web Application                      | [[03-labs/LAB-05-web-app/00-lab-overview\|Overview]]                           | [[03-labs/LAB-05-web-app/01-lab-guide\|Guide]]                           | [[03-labs/LAB-05-web-app/02-quick-reference\|Quick reference]]                           | [[03-labs/LAB-05-web-app/03-validation-checklist\|Validation checklist]]                           | [[03-labs/LAB-05-web-app/scripts/README\|Scripts]]                           |

## Module-to-Lab Mapping

| Module | Lab | Status |
|---|---|---|
| M00 — Course Introduction | No dedicated lab | Student workstation and local readiness only |
| M01 — Information Gathering | No current lab dependency | TBD by module workstream |
| M02 — File Transfers | LAB-01 | In review |
| M03 — Scanning & Enumeration | LAB-02 | In review |
| M04 — Exploitation Basics | LAB-02 | In review |
| M05 — Active Directory Introduction | No dedicated lab | Theory/classroom module |
| M06 — AD Initial Attack Vectors | LAB-03 | In review |
| M07 — AD Post-Compromise Enumeration | LAB-03 | In review |
| M08 — AD Post-Compromise Attacks | LAB-03 | In review |
| M09 — AD Domain Compromise | LAB-03 | In review |
| M10 — Additional AD Attacks | LAB-03 | In review |
| M11 — Pivoting and Persistence | LAB-03 | In review |
| M12 — Final Practical: Phase 1 | LAB-04 | In review |
| M13 — Web Application Enumeration | LAB-05 | In review |
| M14 — Common Web Vulnerabilities | LAB-05 | In review |

## Appliance Download Register

> [!warning] Placeholder links and checksums
> Appliance filenames are the current authoritative names. Download links and SHA-256 values are placeholders until final release verification.

| Lab    | Prepared appliances                                                                                                                                                                                  | Supporting package                                                                    | Cadre guide                                                              |
| ------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| LAB-01 | [FT-ubuntu20_04_workstation.ova](<DOWNLOAD LINK>)<br>[FT-win10_file_transfer.ova](<DOWNLOAD LINK>)                                                                                                   | None                                                                                  | [[03-labs/LAB-01-file-transfers/01-lab-guide\|Guide]]                    |
| LAB-02 | [SEE-Kioptrix.ova](<DOWNLOAD LINK>)<br>[SEE-linuxservices.ova](<DOWNLOAD LINK>)<br>[SEE-win10_workstation.ova](<DOWNLOAD LINK>)                                                                      | [LAB-02 supporting files](<DOWNLOAD LINK>)                                            | [[03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\|Guide]] |
| LAB-03 | [LOS-hermanos-dc.ova](<DOWNLOAD LINK>)<br>[LOS-heisenberg.ova](<DOWNLOAD LINK>)<br>[LOS-capncook.ova](<DOWNLOAD LINK>)<br>[LOS-printer.ova](<DOWNLOAD LINK>)<br>[LOS-m11-pivot.ova](<DOWNLOAD LINK>) | LAB-specific scripts in [[03-labs/LAB-03-play-ground/scripts/README\|LAB-03 scripts]] | [[03-labs/LAB-03-play-ground/01-lab-guide\|Guide]]                       |
| LAB-04 | [COM-DC01.ova](<DOWNLOAD LINK>)<br>[COM-TEMP01.ova](<DOWNLOAD LINK>)<br>[COM-FIELD01.ova](<DOWNLOAD LINK>)                                                                                           | None                                                                                  | [[03-labs/LAB-04-proving-grounds/01-lab-guide\|Guide]]                   |
| LAB-05 | [LAB05-FailSafe.ova](<DOWNLOAD LINK>)                                                                                                                                                                | FailSafe source in [[03-labs/LAB-05-web-app/scripts/failsafe/README\|LAB-05 scripts]] | [[03-labs/LAB-05-web-app/01-lab-guide\|Guide]]                           |

## Integrity Information

### LAB-01 — File Transfers

| VM | Version | SHA-256 |
|---|---:|---|
| FT-ubuntu20_04_workstation.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| FT-win10_file_transfer.ova | `1.0.0` | `<SHA256 CHECKSUM>` |

### LAB-02 — Scanning, Enumeration & Exploitation

| VM | Version | SHA-256 |
|---|---:|---|
| SEE-Kioptrix.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| SEE-linuxservices.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| SEE-win10_workstation.ova | `1.0.0` | `<SHA256 CHECKSUM>` |

### LAB-03 — Play Ground

| VM | Version | SHA-256 |
|---|---:|---|
| LOS-hermanos-dc.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| LOS-heisenberg.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| LOS-capncook.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| LOS-printer.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| LOS-m11-pivot.ova | `1.0.0` | `<SHA256 CHECKSUM>` |

### LAB-04 — Proving Grounds

| VM | Version | SHA-256 |
|---|---:|---|
| COM-DC01.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| COM-TEMP01.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| COM-FIELD01.ova | `1.0.0` | `<SHA256 CHECKSUM>` |

### LAB-05 — Web Application

| VM / package | Version | SHA-256 |
|---|---:|---|
| LAB05-FailSafe.ova | `1.0.0` | `<SHA256 CHECKSUM>` |
| FailSafe source package | `0.9.0` | `<SHA256 CHECKSUM>` |

## Lab Environment Summary

### LAB-01 — File Transfers

| Item | Value |
|---|---|
| Network | `10.10.8.0/24` |
| Kali source | `10.10.8.1/24` |
| Ubuntu | `10.10.8.10/24` |
| Windows | `10.10.8.20/24` |
| Gateway/DNS/Internet | None on lab path |
| Required module | M02 |

### LAB-02 — Scanning, Enumeration & Exploitation

| Item | Value |
|---|---|
| Network | `10.10.7.0/24` |
| Kali source | `10.10.7.1/24` |
| Windows target | `10.10.7.10/24` |
| LinuxServices target | `10.10.7.20/24`, Ubuntu Server 24.04 LTS |
| Modified Kioptrix target | `10.10.7.30/24` |
| Gateway/DNS/Internet | None on lab path |
| Required modules | M03, M04 |

### LAB-03 — Play Ground

| Item | Value |
|---|---|
| Primary network | `10.10.10.0/24` |
| Domain | `lospollos.local` |
| NetBIOS | `LOSPOLLOS` |
| DNS | `10.10.10.10` |
| Domain controller | `hermanos-dc`, `10.10.10.10/24` |
| Workstation | `heisenberg`, `10.10.10.20/24` |
| Workstation | `capncook`, `10.10.10.30/24` |
| Printer emulator | `los-printer`, `10.10.10.50/24` |
| M11 pivot target | Debian target, `172.16.0.1/24` |
| DC internal interface | `lab03`, `172.16.0.13/24` |
| Required modules | M06–M11 |

### LAB-04 — Proving Grounds

| Item | Value |
|---|---|
| Network | `10.77.10.0/24` |
| Domain | `temps-commission.local` |
| NetBIOS | `TEMPS-COMMISSIO` |
| DC | `COM-DC01`, `10.77.10.10/24` |
| Workstation | `COM-TEMP01`, `10.77.10.20/24` |
| Workstation | `COM-FIELD01`, `10.77.10.30/24` |
| Student starting condition | No credentials, no IP list, no hostnames, no expected path |
| Required module | M12 |

### LAB-05 — Web Application

| Item | Value |
|---|---|
| Network | `10.10.9.0/24` |
| Kali source | `10.10.9.1/24` |
| Debian FailSafe VM | `10.10.9.10/24`, Debian 12 |
| Application | Docker-hosted FailSafe deliberately vulnerable password-manager app |
| Student URL | `http://10.10.9.10:8080/` |
| API path | `http://10.10.9.10:8080/api` through frontend reverse proxy |
| Gateway/DNS/Internet | None on lab path in final state |
| Required modules | M13, M14 |

## Manual Lab Deployment

Manual deployment guidance is stored in each lab folder as `01-lab-guide.md`. There is no active `labs/shared/guides/` path.

## Export Rules

Student packages may include lab quick references and explicitly approved assets. Lab guides, validation checklists, setup details, credentials, intended paths, and scripts remain cadre-only.
