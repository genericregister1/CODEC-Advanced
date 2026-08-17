---
id: LAB-05-OVERVIEW
title: LAB-05 — Web Application
type: lab-overview
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [lab-05, web-application, failsafe, docker, debian-12]
lab: LAB-05
modules: [M14]
future_modules: [M13]
---

# LAB-05 — Web Application

## Purpose

LAB-05 provides the approved isolated web application environment for M14 — Find & Exploit Common Web Vulnerabilities. The lab uses a dedicated Debian 12 VM that hosts the Docker-based FailSafe training application on a host-only VirtualBox network.

M13 remains a `0.1.0` scaffold and will be developed later against the same LAB-05 environment. Until M13 is reworked, LAB-05 is authoritative for M14 only.

## Current Status

| Item | State |
|---|---|
| Status | `in-review` |
| Version | `0.9.0` |
| Delivery approval | Approved for M14 pre-release validation |
| Mapped modules | M14 now; M13 later |
| Platform | Dedicated Debian 12 VM |
| Application | FailSafe deliberately vulnerable password-manager app |
| Deployment | Docker Compose on Debian VM |
| Student URL | `http://10.10.9.10:8080/` |
| API path | `http://10.10.9.10:8080/api` through frontend reverse proxy |
| Credentials | Cadre-only seed data; students create/discover through exercises |
| Evidence model | Student quick reference and M14 notes |
| Export boundary | Student quick reference only; setup, validation, app source, seed data, and solution paths remain cadre-only |

## Topology

```text
Bare-metal Kali source
10.10.9.1/24 recommended
        |
        |  VirtualBox host-only network: 10.10.9.0/24
        |  gateway: none / DNS: none / DHCP: disabled in final state
        |
        +-----------------------------+
                                      |
                               10.10.9.10/24
                               Debian 12 LAB-05 VM
                               Docker-hosted FailSafe
                               exposed: TCP/8080
                               internal: backend + MySQL
```

## Environment Summary

| Item | Value |
|---|---|
| Network | `10.10.9.0/24` |
| Kali/source | `10.10.9.1/24` |
| Debian FailSafe VM | `10.10.9.10/24` |
| Gateway | None on lab segment |
| DNS | None in final delivery state |
| Internet | Not available to LAB-05 in final delivery state |
| VirtualBox interface label | Deployment-variable; do not hardcode |
| Final DHCP state | Disabled |
| Application exposure | TCP/8080 only required externally |
| Backend exposure | Internal to Compose in approved baseline |
| MySQL exposure | Internal to Compose only |

## Intended Learning Coverage

```text
M14 opening boundary
↓
route and application health validation
↓
SQL injection indicator and sqlmap workflow
↓
controlled hash dumping and cracking
↓
stored XSS with local Kali capture
↓
concept-only command injection / file upload / XXE
↓
optional authentication weakness checks
↓
IDOR share-code access-control validation
↓
evidence, remediation, reset
```

## Documents

- [[01-lab-guide|Cadre lab guide]]
- [[02-quick-reference|Student quick reference]]
- [[03-validation-checklist|Cadre validation checklist]]
- [[assets/README|Assets index]]
- [[scripts/README|Scripts and application source]]

## Student Export Boundary

Student packages may include [[02-quick-reference|LAB-05 quick reference]] and M14 student-facing module materials. Do not export:

- FailSafe source code;
- Docker Compose files;
- database seed files;
- seed credentials;
- seed share codes;
- validation checklist;
- cadre lab guide;
- solution walkthroughs; or
- exact expected outputs.

> [!danger] Isolation required
> LAB-05 contains intentionally vulnerable software. Run it only on the approved host-only lab network from approved source systems during authorized course activity.
