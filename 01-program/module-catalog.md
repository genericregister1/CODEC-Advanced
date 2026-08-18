---
id: DOC-022
title: CODEC Advanced Module Catalog
type: module-catalog
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-17
tags: [modules, catalog, planning, maturity]
phase: course-wide
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# CODEC Advanced Module Catalog

## Catalog Use

This catalog records the approved program architecture, reference-day placement, net planning allocation, and current implementation maturity of each module source. The linked module-overview files are authoritative for module names and paths. The POI owns actual scheduling.

Reference durations exclude prior-day recap, cross-module transitions, immediate-feedback checks, daily closeout, flexible breaks, remediation, and cohort-specific adaptations.

> [!warning] Module-development status
> The program mapping is approved for the 0.9.0 review baseline. M00 through M14 now have 0.9.0 in-review implementations. M13 and M14 share LAB-05: M13 owns web enumeration and handoff, while M14 owns vulnerability validation. Final release still requires technical rehearsal, export validation, and scenario integration review.

## Module Catalog

| ID  | Authoritative module                                                                                                         | Reference placement | Phase                       | Primary CO | Net planning time | Required | Authoritative lab / environment                                                         | Source status | Source version |
| --- | ---------------------------------------------------------------------------------------------------------------------------- | ------------------- | --------------------------- | ---------- | ----------------: | -------- | --------------------------------------------------------------------------------------- | ------------- | -------------- |
| M00 | [[02-modules/M00-course-introduction/00-module-overview\|Course Introduction]]                                               | Day 1               | Phase 1                     | CO-01      |               8 h | Yes      | Classroom, bare-metal Kali workstation, approved services, embedded readiness practical | in-review     | `0.9.0`        |
| M01 | [[02-modules/M01-information-gathering/00-module-overview\|Information Gathering]]                                           | Day 2               | Phase 1                     | CO-02      |             1.5 h | Yes      | Approved public resources and classroom systems                                         | in-review     | `0.9.0`        |
| M02 | [[02-modules/M02-file-transfers/00-module-overview\|File Transfers]]                                                         | Day 2               | Phase 1                     | CO-03      |             2.5 h | Yes      | LAB-01                                                                                  | in-review     | `0.9.0`        |
| M03 | [[02-modules/M03-scanning-and-enumeration/00-module-overview\|Scanning & Enumeration]]                                       | Day 2               | Phase 1                     | CO-04      |             3.5 h | Yes      | LAB-02                                                                                  | in-review     | `0.9.0`        |
| M04 | [[02-modules/M04-exploitation-basics/00-module-overview\|Exploitation Basics]]                                               | Day 3               | Phase 1                     | CO-05      |               3 h | Yes      | LAB-02                                                                                  | in-review     | `0.9.0`        |
| M05 | [[02-modules/M05-active-directory-overview/00-module-overview\|Active Directory Overview]]                                   | Day 3               | Phase 1                     | CO-06      |            45 min | Yes      | Classroom; no dedicated lab                                                             | in-review     | `0.9.0`        |
| M06 | [[02-modules/M06-ad-initial-attack-vectors/00-module-overview\|AD Initial Attack Vectors]]                                   | Day 3               | Phase 1                     | CO-07      |             3.5 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M07 | [[02-modules/M07-ad-post-compromise-enumeration/00-module-overview\|AD Post-Compromise Enumeration]]                         | Day 4               | Phase 1                     | CO-08      |               3 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M08 | [[02-modules/M08-ad-post-compromise-attacks/00-module-overview\|AD Post-Compromise Attacks]]                                 | Day 4               | Phase 1                     | CO-09      |             4.5 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M09 | [[02-modules/M09-ad-domain-compromise/00-module-overview\|AD Domain Compromise]]                                             | Day 5               | Phase 1                     | CO-10      |               3 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M10 | [[02-modules/M10-additional-ad-attacks/00-module-overview\|Additional AD Attacks]]                                           | Day 5               | Phase 1                     | CO-11      |               2 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M11 | [[02-modules/M11-pivoting-and-persistence/00-module-overview\|Pivoting and Persistence]]                                     | Day 5               | Phase 1                     | CO-12      |               2 h | Yes      | LAB-03                                                                                  | in-review     | `0.9.0`        |
| M12 | [[02-modules/M12-final-practical-phase-1/00-module-overview\|Final Practical: Phase 1]]                                      | Day 7               | Phase 1 final practical     | CO-13      |       8 h maximum | Yes      | LAB-04                                                                                  | in-review     | `0.9.0`        |
| M13 | [[02-modules/M13-web-application-enumeration/00-module-overview\|Web Application Enumeration]]                               | Day 9               | Phase 2 instructional pause | CO-14      |               4 h | Yes      | LAB-05                                                                                  | in-review     | `0.9.0`        |
| M14 | [[02-modules/M14-find-and-exploit-common-web-vulnerabilities/00-module-overview\|Find & Exploit Common Web Vulnerabilities]] | Day 9               | Phase 2 instructional pause | CO-15      |               4 h | Yes      | LAB-05                                                                                  | in-review     | `0.9.0`        |

The M00–M11 reference allocations total **37.25 net module hours** across Days 1–5. M12 adds an eight-hour-maximum final-practical block on Day 7.

## Laboratory Relationship Baseline

| Laboratory                                                                                                             | Direct module relationship   | Program role                                                                                                        |
| ---------------------------------------------------------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| [[03-labs/LAB-01-file-transfers/02-quick-reference\|LAB-01 — File Transfers]]                                          | M02                          | Controlled file-transfer practice                                                                                   |
| [[03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference\|LAB-02 — Scanning, Enumeration & Exploitation]] | M03, M04                     | Network discovery, enumeration, vulnerability validation, and introductory exploitation                             |
| [[03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]]                                                | M06, M07, M08, M09, M10, M11 | Active Directory initial access through controlled pivoting, persistence awareness, cleanup, and LAB-03 final state |
| [[03-labs/LAB-04-proving-grounds/02-quick-reference\|LAB-04 — Proving Grounds]]                                        | M12                          | Dedicated individual full mission profile and reset state                                                           |
| LAB-05 — Web Application                                                                                               | M13; M14                     | Dedicated Debian 12 Docker-hosted FailSafe web application for enumeration and vulnerability validation             |

M05 has no dedicated lab relationship. Its classroom diagrams and oral checks establish the CO-06 foundation; the concepts are reinforced when students later operate in LAB-03, LAB-04, and Phase 2.

## Timing Control

- Day 2 follows the protected order M01 → M02 → M03.
- Day 3 follows M04 → M05 → M06; M05 is limited to a concise 45-minute AD foundation block.
- Day 4 follows M07 → M08 and includes a controlled spillover path into the opening of Day 5 when required.
- Day 5 follows M09 → M10 → M11. M10 enrichment is reduced before any mandatory core content; M11 preserves Ligolo-ng as the required practical and compresses proxychains, portproxy, and persistence into instructor quick demonstrations when required.
- M12 is fixed at eight hours maximum in the reference schedule.
- Day 9 protects four hours for M13 and four hours for M14.

## M10 Baseline Control

M10 is required and owns the primary implementation of CO-11. Its two-hour reference allocation contains the mandatory minimum core: AD CS ESC1 controlled validation, evidence and stop-condition enforcement, patch-state awareness, and the M11 handoff. Additional vulnerability examples, the `j.pinkman` comparison, or patch-state triage cards may be added as enrichment; enrichment is the first M10 content reduced when schedule pressure requires adaptation. The core may not be omitted from a normal delivery.


## M11 Baseline Control

M11 is required and owns the primary implementation of CO-12. Its two-hour reference allocation contains the mandatory minimum core: controlled post-access reachability, LAB-03 M11 topology validation, Ligolo-ng single-hop route-based pivoting, evidence capture, teardown, and final-state control. Proxychains through Chisel reverse SOCKS and Windows portproxy are instructor quick demonstrations for comparison. Persistence is theory plus an optional instructor-led awareness demonstration only; students do not author or modify persistence artifacts.

## M13/M14 Release Dependency

LAB-05 is now the approved dedicated web application environment for M13 and M14 pre-release review. It uses a Debian 12 VM on `10.10.9.10/24` with Docker-hosted FailSafe and an isolated host-only network. M13 produces the web-enumeration handoff packet; M14 consumes that packet for controlled vulnerability validation.

Remaining release work before `1.0.0`:

- validate LAB-05 delivery, reset, and student export boundaries for both M13 and M14;
- validate the M13 and M14 technical flows and presentation packages; and
- ensure every future Phase 2 scenario reserves an authorized web application requirement.

## Maturity Interpretation

| Status | Program interpretation |
|---|---|
| `draft / 0.1.0` | Module source remains under development; catalog mapping is not evidence that instructional content is complete. |
| `in-review` | Module content is complete enough for structured technical and editorial review. |
| `validated` | Module has required validation, reviewers, approval, and release evidence. |

The catalog document itself is `in-review / 0.9.0` because the program architecture is specified for review, while the listed source files retain their own independent maturity values.
