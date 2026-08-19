---
id: LAB-05-SCRIPTS-FAILSAFE-README
title: LAB-05 Scripts and Application Source
type: lab-scripts-index
status: in-review
version: 0.9.0
owner: TCOD
audience:
  - cadre
export: exclude
last_reviewed: 2026-08-17
tags:
  - lab-05
  - scripts
  - failsafe
  - docker
  - cadre-only
lab: LAB-05
modules:
  - M14
---

# FailSafe — LAB-05 Application Source

> [!danger] Cadre-only source package
> FailSafe is intentionally vulnerable and is approved only for the isolated CODEC Advanced LAB-05 environment. Never deploy it to a public, bridged, production, or otherwise untrusted network.

FailSafe is the English-only deliberately vulnerable password-manager application used for LAB-05 and M14.

## CODEC LAB-05 deployment boundary

| Item | Approved value |
|---|---|
| Target VM | Debian 12 LAB-05 VM |
| Target address | `10.10.9.10/24` |
| Network | `10.10.9.0/24` host-only |
| Source/Kali address | `10.10.9.1/24` |
| Gateway/DNS | None in final delivery state |
| Public exposure | Prohibited |

## Stack

| Layer | Technology | Exposure in CODEC baseline |
|---|---|---|
| Frontend | React + Vite served by nginx | Host TCP/8080 |
| Backend | Node.js + Express + mysql2 | Docker-internal; reachable through `/api` proxy |
| Database | MySQL 8 | Docker-internal only |

## Run and reset

From the Debian VM deployment directory, normally `/opt/failsafe`:

```bash
sudo docker compose up -d --build
sudo docker compose ps
```

Application paths:

```text
App: http://10.10.9.10:8080/
API: http://10.10.9.10:8080/api
Health: http://10.10.9.10:8080/api/health
```

Reset to the seeded baseline:

```bash
sudo docker compose down -v
sudo docker compose up -d --build
sudo docker compose ps
```

## Seed data

The database seed file `db/init.sql` contains the instructor validation users, intentionally weak password hashes, dummy vault items, and pre-created share codes. This data is required for repeatable cadre validation.

Do not place seed credentials, seed share codes, precomputed plaintexts, or exact answer keys in student-facing files.

## Intentional vulnerability map

| Area | Implemented in FailSafe | Authoritative course walkthrough |
|---|---|---|
| SQL injection | `backend/src/index.js`, `POST /api/login` and `POST /api/redeem` | `02-modules/M14-find-and-exploit-common-web-vulnerabilities/01-instructor-guide.md` |
| Weak password storage | `backend/src/index.js`, `db/init.sql` | M14 instructor guide, SQLi/hash-cracking segment |
| Stored XSS | `frontend/src/App.jsx`, vault item rendering; `POST /api/vault/items` | M14 instructor guide, local Kali capture segment |
| Client-readable session token | `backend/src/index.js`, non-HttpOnly `session` cookie | M14 instructor guide, XSS/authentication segment |
| Username enumeration | `backend/src/index.js`, `POST /api/login` response differences | M14 instructor guide, optional authentication segment |
| IDOR / share-code redemption | `backend/src/index.js`, `POST /api/redeem` | M14 instructor guide, IDOR segment |
| Command injection | Not implemented | Concept-only discussion in M14 |
| Insecure file upload | Not implemented | Concept-only discussion in M14 |
| XXE | Not implemented | Concept-only discussion in M14 |

## Authoring boundary

This directory is application source and deployment material. Do not create or maintain lesson walkthroughs under this directory. Course-authored instructional content belongs in the module and lab-guide files, especially the M14 instructor guide.
