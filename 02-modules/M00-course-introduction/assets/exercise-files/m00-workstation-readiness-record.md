---
id: M00-ASSET-READINESS-RECORD
title: M00 Workstation Readiness Record
type: student-readiness-record
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-24
tags: [m00, readiness, workstation, virtualbox]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# CODEC Advanced — Controlled Training Material

# M00 Workstation Readiness Record

## Student and cohort

| Field | Entry |
|---|---|
| Student identifier |  |
| Cohort |  |
| Date and local time |  |
| Instructor |  |
| Cohort build manifest | `M00-PLH-004-COHORT-BUILD-MANIFEST` |
| Cohort environment brief | `M00-PLH-003-COHORT-ENVIRONMENT-BRIEF` |

## Policy acknowledgement

- [ ] I understand that administrative/root access is capability, not blanket authorization.
- [ ] I will use only approved systems, targets, interfaces, network paths, accounts, tools, and activities.
- [ ] I will stop, preserve context, and contact cadre when scope, route, system identity, data, or behavior is uncertain.
- [ ] I will not run a system-wide upgrade, change VPNs, create VirtualBox networks, or reconfigure the workstation without approval.

## Workstation state

| Check | Observed value | Baseline result | Notes/blocker owner |
|---|---|---|---|
| Kali release |  | Ready / Drift / Blocked |  |
| VirtualBox version |  | Ready / Drift / Blocked |  |
| Free storage |  | Ready if at least 20% |  |
| Terminal and shell |  | Ready / Blocked |  |
| Firefox ESR |  | Ready / Blocked |  |
| Burp Suite starts |  | Ready / Blocked |  |
| Obsidian vault opens |  | Ready / Blocked |  |
| Git |  | Ready / Blocked |  |
| Python 3 |  | Ready / Blocked |  |
| Common network tools |  | Ready / Blocked |  |
| Classroom/internal services |  | Ready / Blocked |  |
| Presentation access |  | Ready / Blocked |  |

## Browser baseline

- [ ] Firefox ESR starts.
- [ ] Approved downloads directory is known.
- [ ] Proxy state matches the cohort brief.
- [ ] Certificate state matches the cohort brief.
- [ ] Only approved extensions are present.
- [ ] Course credentials are not stored in the browser unless directed.

## Network awareness

| Destination/context | Selected interface/path | Result | Notes |
|---|---|---|---|
| Approved Internet research |  | Ready / Blocked |  |
| Approved internal service |  | Ready / Blocked |  |
| Approved local lab path |  | Ready / Blocked |  |

- [ ] I can identify the Internet-facing interface.
- [ ] I can identify the lab-facing interface.
- [ ] I can explain why vulnerable target VMs use isolated networks.

## VirtualBox inventory

| Lab package | Exact expected VM names | Present | Adapter modes checked | Snapshots checked |
| ----------- | ----------------------- | ------: | --------------------: | ----------------: |
| LAB-01      |                         |     [ ] |                   [ ] |               [ ] |
| LAB-02      |                         |     [ ] |                   [ ] |               [ ] |
| LAB-03      |                         |     [ ] |                   [ ] |               [ ] |
| LAB-04      |                         |     [ ] |                   [ ] |               [ ] |

Designated readiness VM: `M00-PLH-006-DESIGNATED-READINESS-VM`

| Check | Result | Notes |
|---|---|---|
| VM started from the GUI | Ready / Blocked / Infrastructure prevented observation |  |
| Expected boot state observed | Ready / Blocked / Infrastructure prevented observation |  |
| No unapproved adapter or route identified | Ready / Blocked |  |
| VM shut down or restored as directed | Complete / Not required / Blocked |  |

## Workspace

Approved evidence root: `M00-PLH-001-APPROVED-EVIDENCE-ROOT`

- [ ] Course workspace exists.
- [ ] `notes/`, `evidence/`, `downloads/`, `temporary/`, and `templates/` locations are available.
- [ ] The M00 note exists as `M00-course-introduction.md`.
- [ ] Regional screenshot capture is configured.
- [ ] The submission route is known: `M00-PLH-002-COHORT-SUBMISSION-ROUTE`.

## Blockers and remediation

| Blocker | Student or infrastructure | Owner | Required action | Review time |
|---|---|---|---|---|
|  |  |  |  |  |

## Instructor decision

| Field | Entry |
|---|---|
| Decision | Ready / Ready with remediation / Hold affected activity / Infrastructure recovery required |
| Critical restrictions |  |
| Remediation |  |
| Next review |  |
| Instructor initials |  |
