---
id: M13-LABS
title: M13 Lab Integration
type: lab-integration
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [web-security, lab-05, failsafe, integration]
module: M13
labs: [LAB-05]
lab_dependency_status: approved-for-m13
lab_dependency_note: LAB-05 FailSafe on Debian 12 is approved for M13 and provides the direct enumeration handoff into M14.
---

# M13 Lab Integration

## Laboratories Used

| Lab | Module objectives | Student reference | Cadre reference |
|---|---|---|---|
| [[../../03-labs/LAB-05-web-app/00-lab-overview|LAB-05 — Web Application]] | M13-LO-01 through M13-LO-06 | [[../../03-labs/LAB-05-web-app/02-quick-reference|LAB-05 quick reference]] | [[../../03-labs/LAB-05-web-app/01-lab-guide|LAB-05 lab guide]] and [[../../03-labs/LAB-05-web-app/03-validation-checklist|validation checklist]] |

## Required State

- Debian 12 LAB-05 VM is reachable at `10.10.9.10/24`.
- Kali/source host uses `10.10.9.1/24` on the host-only segment.
- VirtualBox host-only interface label is deployment-variable and must not be hardcoded.
- No LAB-05 gateway, external DNS, NAT, or bridged adapter is present in final delivery state.
- FailSafe is running from Docker Compose.
- Frontend is exposed on TCP/8080.
- Backend and MySQL remain internal to Docker Compose for normal delivery.
- Student access uses `http://10.10.9.10:8080/` and `/api` through the frontend reverse proxy.
- Student materials contain no seed credentials, seed share codes, precomputed hashes, or complete answer keys.

## Instructor Setup

1. Follow [[../../03-labs/LAB-05-web-app/01-lab-guide|LAB-05 lab guide]].
2. Validate with [[../../03-labs/LAB-05-web-app/03-validation-checklist|LAB-05 validation checklist]].
3. Confirm the M13 tool baseline on Kali: `nmap`, `curl`, browser DevTools, Burp Suite, `whatweb`, and `ffuf`.
4. Confirm `/usr/share/seclists/Discovery/Web-Content/common.txt` exists or provide the approved alternate wordlist.
5. Confirm optional demonstration tools only if you plan to show them: `httpx`, `httprobe`, `gowitness`, Wappalyzer, OWASP ZAP.
6. Prepare a cadre-approved public bug-bounty-scope target only if the domain/subdomain demonstration will be live.
7. Prepare a clean M13 handoff-packet example for instructor reference.

## Student Prerequisites

Students should be able to:

- confirm IP address and route selection from Kali;
- use `curl` and `nmap` to collect basic service evidence;
- use a browser and DevTools;
- configure an intercepting proxy under instructor direction;
- run bounded `ffuf` content discovery; and
- distinguish observation, assumption, candidate test area, and confirmed vulnerability.

## Expected Evidence

| Activity | Minimum evidence |
|---|---|
| Opening boundary | Source state, route to `10.10.9.10`, health-check response |
| HTTP service validation | `nmap` or `curl` evidence showing responsive web path and expected external exposure |
| Alive-domain concept | Student explains public liveness workflow and why LAB-05 uses local service validation |
| Technology identification | Header, `whatweb`, DevTools, or response evidence with interpretation |
| Burp flow mapping | Representative request/response captures for unauthenticated, authenticated, vault, share, redeem, and logout flows |
| Endpoint discovery | Bounded `ffuf` or equivalent output plus interpretation of status codes |
| Screenshotting | Optional screenshot or note that evidence enrichment was not required |
| Handoff packet | Structured packet ready for M14 without exploitation or spoiler leakage |

## Reset and Troubleshooting

Authoritative reset is owned by LAB-05:

```bash
cd /opt/failsafe
sudo docker compose down -v
sudo docker compose up -d --build
```

Do not duplicate full lab deployment in module files. Use LAB-05 documents for VM build, application deployment, reset, validation, and source package handling.

## Alternative Activity

If LAB-05 is unavailable, do not redirect students to public vulnerable applications. Use prepared sanitized instructor screenshots, headers, Burp captures, and endpoint-discovery output for decision discussion and handoff-packet drafting only. Mark any fallback evidence as demonstration material, not student execution proof.

A public domain/subdomain demonstration is not a fallback for LAB-05 exploitation or hands-on testing. It is a controlled concept demonstration only.
