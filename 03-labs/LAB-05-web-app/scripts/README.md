---
id: LAB-05-SCRIPTS-README
title: LAB-05 Scripts and Application Source
type: lab-scripts-index
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [lab-05, scripts, failsafe, docker, cadre-only]
lab: LAB-05
modules: [M14]
---

# LAB-05 Scripts and Application Source

This directory contains cadre-only deployment material for LAB-05.

## Contents

| Path | Purpose | Export |
|---|---|---|
| `failsafe/` | English-only Docker Compose FailSafe application package | Exclude |
| `failsafe/docker-compose.yml` | Approved Compose baseline with frontend TCP/8080 exposed and MySQL internal-only | Exclude |
| `failsafe/db/init.sql` | Seed schema and intentionally vulnerable training data | Exclude |
| `failsafe/backend/` | Node/Express API source used for source-code review and instructor validation | Exclude |
| `failsafe/frontend/` | React/nginx frontend source used for source-code review and instructor validation | Exclude |
| `failsafe/setup-lab05-debian.sh` | Cadre helper for Debian package setup and deployment validation | Exclude |

## Course Authoring Boundary

Course lesson content does not live under `scripts/`. M14 exploit walkthroughs, expected cues, and solution-control workflow are maintained in:

```text
02-modules/M14-find-and-exploit-common-web-vulnerabilities/01-instructor-guide.md
```

The earlier upstream-style `failsafe/labs/` instructional markdown has been omitted from the integrated course package to keep LAB-05 consistent with the rest of the repository. Use this directory for application deployment, reset, source inspection, and validation only.

## Controls

- Do not export this directory to students.
- Do not place this application on public infrastructure.
- Do not enable NAT or bridged access in final LAB-05 state.
- Do not expose MySQL unless temporarily required for cadre troubleshooting on a controlled build branch.
- Do not add non-English duplicate source files.
- Do not reintroduce standalone lab walkthroughs under `scripts/`; update the M14 instructor guide instead.

## Deployment Summary

On the Debian 12 LAB-05 VM:

```bash
sudo mkdir -p /opt/failsafe
sudo chown "$USER:$USER" /opt/failsafe
# copy the integrated failsafe/ package contents into /opt/failsafe
cd /opt/failsafe
sudo docker compose up -d --build
```

Reset:

```bash
cd /opt/failsafe
sudo docker compose down -v
sudo docker compose up -d --build
```
