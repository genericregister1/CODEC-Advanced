---
id: LAB-05-GUIDE
title: LAB-05 Lab Guide
type: lab-guide
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [lab-05, web-application, failsafe, docker, debian-12, guide, cadre-only]
lab: LAB-05
modules: [M13, M14]
---

# LAB-05 — Cadre Lab Guide

> [!danger] Cadre-only
> This file contains setup, reset, seed-data, validation, and troubleshooting context. Do not distribute it to students.

## Purpose

Build and operate the LAB-05 web application environment for M13 and M14. LAB-05 is a Debian 12 VM running the English-only FailSafe training application through Docker Compose on the isolated `10.10.9.0/24` host-only network.


## Course Content Placement

LAB-05 follows the same governance pattern as the other CODEC labs:

- lab files define topology, build, reset, validation, and operating controls;
- module files define the teaching sequence and learner-facing content;
- application source under `scripts/` is deployment material, not the primary course lesson surface.

For M13, the authoritative step-by-step enumeration workflow is maintained in [[../../02-modules/M13-web-application-enumeration/01-instructor-guide|M13 Instructor Guide]]. For M14, the authoritative step-by-step exploit walkthroughs are maintained in [[../../02-modules/M14-find-and-exploit-common-web-vulnerabilities/01-instructor-guide|M14 Instructor Guide]]. The FailSafe source package is retained under `scripts/failsafe/` for Docker deployment, seed data, and source review. Do not place student or instructor lesson flow under `scripts/failsafe/labs/`.

## Approved Design Decisions

| Decision | Approved value |
|---|---|
| Lab network | `10.10.9.0/24` host-only |
| Kali/source address | `10.10.9.1/24` |
| Debian VM address | `10.10.9.10/24` |
| Gateway/DNS | None in final state |
| DHCP | Disabled in final state |
| VM OS | Debian 12 |
| Application | FailSafe, English-only source package |
| App source location | `03-labs/LAB-05-web-app/scripts/failsafe/` |
| Student app URL | `http://10.10.9.10:8080/` |
| API access | `/api` through frontend nginx proxy |
| Exposed ports | TCP/8080 required; backend and MySQL internal in approved baseline |
| XSS capture | Local Kali listener on `10.10.9.1`; no public callback service in hands-on delivery |
| Student spoilers | No seed credentials, seed share codes, precomputed hashes, or exact answer keys in student files |

## Required Source Material

Prepare:

1. Debian 12 VM installation media.
2. Oracle VirtualBox host-only network for `10.10.9.0/24`.
3. Bare-metal Kali source system configured as `10.10.9.1/24` on the LAB-05 segment.
4. FailSafe application source under:

   ```text
   03-labs/LAB-05-web-app/scripts/failsafe/
   ```

5. Docker and Docker Compose Plugin packages available during VM build.
6. Course validation checklist plus M13 and M14 instructor guides.

## VirtualBox Network Configuration

Create or select a host-only network for LAB-05. The VirtualBox interface label is deployment-variable; record the local label in the validation notes but do not place it in student materials.

Required final network characteristics:

```text
Network:        10.10.9.0/24
Kali/source:    10.10.9.1/24
Debian target:  10.10.9.10/24
Gateway:        none
DNS:            none
DHCP:           disabled
Internet:       no final NAT or bridged adapter
```

During Debian package installation, a temporary NAT adapter may be used if required by the build environment. Remove it before validation and snapshot.

## Debian 12 VM Build

Recommended VM baseline:

| Setting | Value |
|---|---|
| Name | `LAB05-FailSafe` or cohort equivalent |
| OS | Debian 12 64-bit |
| CPU | 2 vCPU minimum |
| Memory | 4 GB recommended |
| Disk | 25 GB minimum |
| Network adapter 1 | LAB-05 host-only |
| Temporary adapter | NAT only during setup, removed before final snapshot |
| Snapshot | `LAB05_FAILSAFE_READY` after validation |

### Install packages

On the Debian VM, while temporary Internet access is available during build:

```bash
sudo apt update
sudo apt install -y docker.io docker-compose-plugin git curl ca-certificates openssh-server
sudo systemctl enable --now docker ssh
sudo usermod -aG docker "$USER"
```

Log out and back in after group membership changes, or use `sudo docker compose` for validation.

### Configure static host-only address

Identify the host-only interface name on Debian:

```bash
ip -brief link
ip -brief address
```

Configure the selected interface. Example using `/etc/network/interfaces.d/lab05`:

```bash
export LAB05_IFACE='<DEBIAN_HOST_ONLY_INTERFACE>'

sudo tee /etc/network/interfaces.d/lab05 >/dev/null <<EOF
allow-hotplug $LAB05_IFACE
iface $LAB05_IFACE inet static
    address 10.10.9.10
    netmask 255.255.255.0
EOF

sudo systemctl restart networking || sudo reboot
```

After reboot or restart:

```bash
ip -brief address
ip route
```

Confirm no default gateway is present on the LAB-05 final target state.

## Deploy FailSafe

Copy the English-only FailSafe source to the Debian VM. Use an approved transfer path such as SCP, a controlled shared folder, or manual package copy.

Recommended target path:

```bash
sudo mkdir -p /opt/failsafe
sudo chown "$USER:$USER" /opt/failsafe
```

From the source location containing the integrated course files, copy:

```text
03-labs/LAB-05-web-app/scripts/failsafe/*
```

Then on Debian:

```bash
cd /opt/failsafe
sudo docker compose up -d --build
sudo docker compose ps
```

Expected external exposure:

- `0.0.0.0:8080->80/tcp` for the frontend;
- no host-level MySQL exposure;
- backend is reachable through the frontend `/api` reverse proxy.

## Validate from Kali

From Kali:

```bash
ip route get 10.10.9.10
curl -i http://10.10.9.10:8080/api/health
nmap -n -Pn -sT --reason -p 8080,4000,3306 10.10.9.10 -oA lab05-port-check
```

Expected:

```text
TCP/8080 reachable
TCP/4000 not required externally
TCP/3306 not exposed externally
/api/health returns success
```

## Application Reset

Use this reset before each cohort, between lab sections when state becomes polluted, or after heavy IDOR enumeration:

```bash
cd /opt/failsafe
sudo docker compose down -v
sudo docker compose up -d --build
sudo docker compose ps
```

The `-v` option removes the database volume and reseeds the app from `db/init.sql`.

## Seed Data Control

The FailSafe source package contains seed users, intentionally weak password hashes, dummy vault items, and pre-created share codes. These are required for cadre validation and repeatable instruction.

Do not place this information in student-facing module notes, quick references, slides, or export manifests. Students should discover required values through the approved practical workflow.

## M13-Specific Validation Targets

| Area | Required behavior |
|---|---|
| Route and health | Kali can reach `http://10.10.9.10:8080/api/health` through the host-only network |
| HTTP service exposure | TCP/8080 is externally reachable; backend and MySQL are not required externally |
| Technology identification | Headers, DevTools, and `whatweb` provide useful application clues |
| Burp mapping | Register, login, vault, share, redeem, and logout flows are visible through the frontend path |
| Endpoint discovery | Bounded `ffuf` against `/` and `/api` produces interpretable status-code evidence |
| Handoff packet | Students can produce M14-ready route, flow, endpoint, input, and session observations without exploitation |
| Public domain concept | Any live public demo is cadre-selected, legal-scope, low-rate, and non-exploitative |

## M14-Specific Validation Targets

| Area | Required behavior |
|---|---|
| SQL injection | Login API exposes SQL error indicator and sqlmap can identify the injectable parameter |
| Hash cracking | Dumped lab hashes crack with the approved Kali wordlist |
| XSS | Vault item field can execute stored event-handler payload |
| Local capture | Payload can call Kali at `10.10.9.1:8000` |
| Authentication | Login responses allow optional username-enumeration discussion; weak hash/session behaviors align with M14 |
| IDOR | Share-code redemption lacks ownership validation; bounded enumeration finds valid codes in the seeded range |
| Concept-only topics | Command injection, file upload, and XXE are not implemented and must not be demonstrated against FailSafe |

## Troubleshooting

| Symptom | Check | Likely resolution |
|---|---|---|
| Kali cannot reach `10.10.9.10` | VirtualBox adapter, Debian IP, Kali route | Correct host-only adapter/addressing |
| `/api/health` fails | Docker Compose status and frontend logs | Restart stack; inspect nginx/backend logs |
| Frontend loads but API fails | nginx proxy and backend container | Check `docker compose logs backend frontend` |
| sqlmap does not detect | URL path, JSON quoting, `--ignore-code=401` | Use known-good request from M14 guide |
| XSS callback does not arrive | Kali listener, payload URL, route, browser session | Use `tcpdump`/listener check; confirm callback to `10.10.9.1` |
| ffuf results are noisy | Token, body, filter string, code range | Capture fresh token and validate one manual request |
| State is polluted | Database volume has prior exercise data | Reset with `docker compose down -v` |

## Acceptance Criteria

Accept LAB-05 for M13/M14 when:

- final topology has no gateway, DNS, NAT, or bridged route on the target VM;
- FailSafe is reachable from Kali at `http://10.10.9.10:8080/`;
- `/api/health` succeeds through the frontend proxy;
- MySQL is not reachable directly from Kali;
- M13 enumeration, Burp mapping, endpoint discovery, and handoff workflow behave as expected;
- SQLi, XSS local capture, optional authentication checks, and IDOR behave as expected;
- application reset restores the seeded baseline;
- student exports contain no spoilers; and
- the validation checklist is complete or remediation is recorded.
