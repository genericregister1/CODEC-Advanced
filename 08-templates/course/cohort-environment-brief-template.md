---
id: TPL-COURSE-ENVIRONMENT-BRIEF
title: Cohort Environment Brief Template
type: course-template
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [template, cohort, environment, scope, access]
phase: course-wide
---

# Cohort Environment Brief Template

Create a completed cohort-specific copy before M00 delivery. Replace every placeholder, remove unused rows, and review the final copy for student-safe distribution.

## Document Control

| Field | Value |
|---|---|
| Cohort | `<COHORT-ID>` |
| Hosting organization | `<HOSTING-ORGANIZATION>` |
| Course dates | `<START-DATE>` to `<END-DATE>` |
| Chief instructor | `<ROLE-OR-NAME>` |
| Backend/range lead | `<ROLE-OR-NAME>` |
| Version | `<VERSION>` |
| Approved by | `<APPROVAL-AUTHORITY>` |
| Student-safe copy location | `<LOCATION>` |

## High-Level Architecture

```text
Approved Internet / research services
              ▲
              │ approved interface/path
              │
      Bare-metal Kali workstation
        │              │
        │              └──── Approved internal classroom services
        │
        └──── VirtualBox isolated local laboratories

Phase 2 range access uses the separately approved cohort path and begins
only after the Phase 2 brief and go/no-go decision.
```

Add a cohort-specific diagram when useful. Do not include unnecessary sensitive network detail in the student copy.

## Student Workstation

| Item | Approved value |
|---|---|
| Hardware/build identifier | `<VALUE>` |
| Operating system | `<VALUE>` |
| Desktop environment | `<VALUE>` |
| Default shell | `<VALUE>` |
| VirtualBox version | `<VALUE>` |
| Browser | `<VALUE>` |
| Burp Suite | `<VALUE>` |
| Obsidian vault location | `<VALUE>` |
| Evidence root | `<VALUE>` |
| Submission route | `<VALUE>` |
| Minimum free storage | `20%` unless superseded by the build manifest |

## Network Interfaces and Roles

Do not assume interface names remain identical across hardware.

| Role | Expected address/prefix or selection method | Permitted use | Restrictions |
|---|---|---|---|
| Internet/classroom interface | `<VALUE>` | Approved research and services | Not an approved path to vulnerable local targets |
| Local lab host-only interface(s) | `<VALUE>` | Assigned local targets | No external routing/NAT unless a lab explicitly requires it |
| Phase 2 access interface/VPN | `<VALUE>` | Phase 2 after authorization | No changes by students |
| Other interface | `<VALUE>` | `<USE>` | `<RESTRICTION>` |

## Internet Access

| Item | Value |
|---|---|
| Approved research access | `<YES/NO/CONDITIONS>` |
| DNS/resolver expectations | `<VALUE>` |
| Proxy requirements | `<VALUE>` |
| VPN restrictions | `<VALUE>` |
| Prohibited external activity | Public/organizational/third-party testing and any additional cohort restrictions |

## Internal Classroom Services

| Service | Purpose | Access method | Account source | Data restrictions | Support owner |
|---|---|---|---|---|---|
| `<SERVICE>` | `<PURPOSE>` | `<URL/PATH/METHOD>` | `<METHOD>` | `<RESTRICTIONS>` | `<OWNER>` |

Include presentation access, collaboration, file share, submission, and other required services.

## Local Laboratory Packages

| Lab | Exact VM names | Network mode(s) | Approved snapshot(s) | Student actions | Backend owner |
|---|---|---|---|---|---|
| LAB-01 | `<VALUES>` | `<VALUES>` | `<VALUES>` | Inspect/start/restore as directed | `<OWNER>` |
| LAB-02 | `<VALUES>` | `<VALUES>` | `<VALUES>` | Inspect/start/restore as directed | `<OWNER>` |
| LAB-03 | `<VALUES>` | `<VALUES>` | `<VALUES>` | Inspect/start/restore as directed | `<OWNER>` |
| LAB-04 | `<VALUES>` | `<VALUES>` | `<VALUES>` | Inspect/start/restore as directed | `<OWNER>` |

The source system is bare-metal Kali. Remove any stale Kali-VM assumption from the cohort copy.

## Phase 2 Range Relationship

| Item | Approved value |
|---|---|
| Access begins | `<CONDITION/DATE>` |
| Access method | `<VALUE>` |
| Syndicate model | `<VALUE>` |
| Reporting route | `<VALUE>` |
| Range support | `<VALUE>` |
| Detailed topology location | `<CONTROLLED-REFERENCE>` |

Keep the M00 student view high level. Detailed range topology and scenario procedures remain scenario-controlled.

## Accounts and Credentials

| Account/service | Distribution method | Storage rule | Reset/escalation |
|---|---|---|---|
| `<VALUE>` | `<VALUE>` | `<VALUE>` | `<VALUE>` |

Do not place cleartext reusable credentials in this template or source repository.

## Authorization and Scope

State:

- approved source systems;
- approved target categories;
- permitted network paths;
- time windows;
- approved activities;
- prohibited activities;
- service-health limits;
- data-handling restrictions; and
- required final state.

Link to the approved cohort ROE brief: `<COHORT-ROE-LOCATION>`.

## Stop-Work and Escalation

```text
Stop → Preserve context → Avoid further change → Notify cadre
→ Follow instructor direction
```

| Situation | Student action | First contact | Technical owner | Decision authority |
|---|---|---|---|---|
| Unclear scope/source/target/path | Stop and preserve evidence | `<ROLE>` | `<ROLE>` | Chief instructor |
| Missing workstation application | Stop and report | `<ROLE>` | Backend | Chief instructor |
| Missing/wrong VM or snapshot | Stop and report | `<ROLE>` | Backend/range | Chief instructor |
| Unexpected external target traffic | Stop and preserve state | `<ROLE>` | Backend/range | Chief instructor |
| Account/credential issue | Stop repeated attempts | `<ROLE>` | `<ROLE>` | `<ROLE>` |
| Service outage | Record time and observed state | `<ROLE>` | `<ROLE>` | `<ROLE>` |

## Evidence and Submission

| Item | Approved value |
|---|---|
| Evidence root | `<VALUE>` |
| Filename convention | `DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>` |
| Handling marking | `CODEC Advanced — Controlled Training Material` |
| Submission route | `<VALUE>` |
| Retention/deletion owner | `<VALUE>` |
| Prohibited storage locations | `<VALUE>` |

## Student Acknowledgement

- [ ] I know the assigned source system and relevant interface roles.
- [ ] I know how local vulnerable targets are isolated.
- [ ] I know the approved Internet and internal-service access paths.
- [ ] I know where the cohort ROE and support contacts are located.
- [ ] I know the approved evidence root and submission route.
- [ ] I understand the stop-work and escalation process.
