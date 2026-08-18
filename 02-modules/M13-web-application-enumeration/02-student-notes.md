---
id: M13-STUDENT
title: M13 Student Notes
type: student-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-18
tags: [web-security, web-enumeration, http, burp-suite, lab-05]
module: M13
labs: [LAB-05]
---

# M13 Student Notes — Web Application Enumeration

## Module Overview

M13 teaches how to enumerate a web application before testing it. You will confirm the approved LAB-05 target, identify responsive HTTP services, fingerprint the application stack, capture application traffic in Burp Suite, identify input points, perform bounded endpoint discovery, and prepare a handoff packet for M14.

M13 is not an exploitation module. You are collecting evidence and building an application map so that later vulnerability testing is targeted, controlled, and defensible.

> [!danger] Authorized use only
> Use the hands-on commands only against the assigned LAB-05 target during approved course activity. Do not scan public websites, company systems, classroom infrastructure, or any target that the cadre has not explicitly approved.

## Objectives

By the end of M13, you should be able to:

- confirm the approved web target, source route, and application health;
- identify responsive HTTP services and important status/header behavior;
- explain how domain, subdomain, and liveness discovery work in authorized assessments;
- identify application technologies from headers, DevTools, responses, and tooling;
- configure Burp Suite and capture representative application flows;
- perform bounded endpoint discovery with an approved wordlist; and
- produce an M14-ready handoff packet.

## LAB-05 Target Model

```text
Source system:      bare-metal Kali
Recommended source: 10.10.9.1/24
Target VM:          LAB-05 Debian web VM
Target address:     10.10.9.10/24
Application:        http://10.10.9.10:8080/
API base path:      http://10.10.9.10:8080/api
Gateway/DNS:        none on the lab segment
Interface label:    deployment-variable
```

Use only the student-facing application path. Do not connect directly to backend or database ports unless an instructor explicitly directs a cadre-only validation action.

## Workflow

```text
Confirm scope
  ↓
Validate route and health
  ↓
Identify responsive HTTP services
  ↓
Explain domain/subdomain liveness concepts
  ↓
Fingerprint technologies
  ↓
Map application flows in Burp
  ↓
Discover bounded content and API paths
  ↓
Build M14 handoff packet
```

## 1. Workspace, Route, and Health

```bash
mkdir -p ~/CODEC-M13/{notes,requests,outputs,screenshots}
cd ~/CODEC-M13
export APP='http://10.10.9.10:8080'
export API="$APP/api"
```

Record your source state:

```bash
date -Is | tee notes/source-state.txt
ip -brief address | tee -a notes/source-state.txt
ip route get 10.10.9.10 | tee outputs/route-to-lab05.txt
curl -i "$API/health" | tee outputs/healthcheck.txt
```

Expected outcome: the route uses the LAB-05 host-only path and the health check returns an application response.

> [!warning] Stop condition
> Stop and ask an instructor if the target route is missing, the health check fails, the target appears to require Internet access, or you see unexpected non-course data.

## 2. HTTP Service and Liveness Validation

On public assessments, “alive domain” checks identify which hostnames respond over HTTP or HTTPS. LAB-05 has no DNS and no subdomains, so your practical task is to confirm which approved local HTTP services are alive.

```bash
nmap -n -Pn -sT --reason -p 80,443,8080,4000,3306 10.10.9.10 | tee outputs/lab05-service-check.txt
curl -i "$APP/" | tee outputs/frontend-headers.txt
curl -i "$API/health" | tee outputs/api-health-headers.txt
```

Record:

- reachable web service ports;
- useful status codes;
- page titles or response body indicators;
- server/framework clues;
- unexpected exposed services; and
- anything that needs instructor clarification.

Optional, if available:

```bash
printf '%s\n' "$APP" "$API/health" | httpx -sc -title -td -server -ip | tee outputs/httpx-lab05.txt
```

## 3. Domain, Subdomain, and Alive-Domain Concepts

Real web targets may have many hostnames. Enumeration often follows this sequence:

```text
scope review → passive subdomain collection → active discovery if permitted → liveness checks → screenshots/manual triage
```

Common tools include `subfinder`, `amass`, `assetfinder`, certificate transparency searches, `httpx`, and `httprobe`.

> [!note] Public target demonstrations
> The instructor may demonstrate this workflow against a legally authorized target, such as a target covered by a public bug bounty program. Students do not choose their own public targets during this course activity.

Concept-only example using a cadre-approved placeholder:

```bash
export BB_DOMAIN='<CADRE_APPROVED_BUG_BOUNTY_DOMAIN>'
subfinder -d "$BB_DOMAIN" -all -silent | tee outputs/demo-subdomains.txt
httpx -l outputs/demo-subdomains.txt -silent -sc -title -td -o outputs/demo-alive.txt
```

Do not run this against any real domain unless the instructor confirms the exact target and allowed scope.

## 4. Technology Identification

Use several weak signals together. Do not rely on one tool label.

```bash
whatweb -a 3 "$APP" | tee outputs/whatweb-app.txt
curl -sI "$APP/" | tee outputs/header-app.txt
curl -sI "$API/health" | tee outputs/header-api-health.txt
curl -s "$APP/" | tee outputs/frontend-index.html
```

In browser DevTools, inspect:

- Network requests;
- Sources or bundled JavaScript files;
- Storage/Application tab;
- request and response headers;
- response formats and status codes; and
- console errors or clues.

Record technology observations as evidence-backed notes. Examples of useful categories:

| Category | What to look for |
|---|---|
| Web server | `Server` header, reverse proxy behavior, titles |
| Frontend | bundle paths, framework clues, page structure |
| Backend/API | JSON response shape, headers, API paths |
| Session state | cookies, local storage, authorization headers |
| Security headers | presence, absence, and context |

## 5. Burp Suite Application Mapping

Burp Suite is mandatory for M13 because M14 depends on captured requests.

Recommended setup:

1. Start Burp Suite.
2. Confirm the local proxy listener.
3. Configure your browser proxy or FoxyProxy profile.
4. Add target scope: `http://10.10.9.10:8080`.
5. Browse only the assigned application.
6. Keep useful requests and remove unrelated browser noise.

Capture representative flows for:

- application load;
- registration;
- login;
- current user/session state;
- vault navigation and item activity;
- share creation;
- share redemption; and
- logout.

For each flow, record:

```text
Method:
Path:
Status:
Authentication/session material observed:
Input parameters:
Purpose:
Evidence file or Burp entry:
Notes for M14:
```

> [!warning] No exploitation in M13
> Do not test SQL injection, XSS payloads, IDOR enumeration, or authentication weaknesses during M13. Identify candidate inputs and requests only.

## 6. Bounded Content and API Discovery

Use approved wordlists and stay on the LAB-05 application path.

```bash
ffuf -u "$APP/FUZZ" \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -mc 200,204,301,302,307,401,403,405 \
  -o outputs/ffuf-root.json -of json

ffuf -u "$API/FUZZ" \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -mc 200,204,301,302,307,401,403,405 \
  -o outputs/ffuf-api.json -of json
```

Useful interpretation cues:

- `200` may indicate content or an API response;
- `301`/`302`/`307` may indicate redirects;
- `401` means authentication may be required;
- `403` means access may be denied but the path may exist;
- `405` can indicate the path exists but your HTTP method is wrong;
- SPA applications may return the same page for many routes.

## 7. Optional Screenshot Evidence

Screenshots can support evidence, but they are optional for M13.

```bash
gowitness single "$APP" --destination screenshots
```

If your installed version uses different syntax, check `gowitness --help` or use browser screenshots/Greenshot as directed.

## 8. M13 Handoff Packet

Create `notes/m13-handoff.md`.

```markdown
# M13 Handoff Packet

## Scope and route
- Target:
- Source route:
- Health check evidence:

## Responsive services and health
- Service observations:
- Headers/status codes:

## Technology fingerprint
- Frontend clues:
- Backend/API clues:
- Supporting evidence:

## Application flows captured in Burp
| Flow | Method/path | Inputs | Session material | Evidence |
|---|---|---|---|---|

## Endpoint and parameter inventory
| Path | Method | Parameters/body | Auth required? | Evidence |
|---|---|---|---|---|

## Session and state observations

## Candidate M14 test areas

## Evidence files

## Assumptions and unresolved questions
```

This packet is a required practical activity artifact. It supports instructor observation, remediation, and M14 readiness. It is not a separate numeric grade.

## Common Errors

| Error | Correction |
|---|---|
| Starting with exploit payloads | M13 maps the surface; M14 validates vulnerabilities |
| Scanning public targets without approval | Use LAB-05 unless the instructor names an authorized demonstration target |
| Treating tool output as truth | Validate with request/response evidence |
| Ignoring route evidence | Always prove the target path before testing |
| Missing Burp captures | M14 needs requests, not just a list of paths |
| Over-fuzzing | Use approved wordlists, paths, and instructor time limits |
| Publishing secrets in notes | Use dummy lab data and minimum evidence |

## Self-Check

1. Can I prove the target and route were authorized?
2. Can I explain which HTTP services responded and what the important headers/status codes were?
3. Can I explain why LAB-05 uses local service liveness instead of subdomain liveness?
4. Can I identify the main technology clues and the evidence supporting them?
5. Can I find my Burp captures for login, vault, share, and redeem flows?
6. Can M14 use my handoff packet without asking me to repeat M13?
