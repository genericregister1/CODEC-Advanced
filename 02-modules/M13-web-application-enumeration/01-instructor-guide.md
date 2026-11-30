---
id: M13-INSTRUCTOR
title: M13 Instructor Guide
type: instructor-guide
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [web-security, web-enumeration, instructor-delivery, lab-05, failsafe, cadre-only]
module: M13
duration_minutes: 240
concept_minutes: 85
demonstration_practice_minutes: 155
delivery_segments_minutes: [20, 40, 35, 35, 55, 35, 20]
poi_activities: [P2-M13-01]
labs: [LAB-05]
---

# M13 Instructor Guide

> [!danger] Cadre-only delivery guide
> This guide contains the full teaching sequence, expected observations, validation cues, expected LAB-05 endpoint behavior, and handoff-check criteria. Do not export or distribute it to students.

## Delivery Intent

Deliver M13 as a four-hour enumeration and request-mapping module. Students should leave with a clear M14-ready handoff packet, not with vulnerability findings. The professional standard is controlled discovery, evidence discipline, request literacy, and authorization awareness.

M13 must establish three messages:

1. **Enumerate before testing.** The later M14 exploit paths are only defensible when the student understands the application surface.
2. **LAB-05 is primary hands-on.** The local target is `http://10.10.9.10:8080/` and `/api` through the frontend proxy.
3. **Public recon is authorization-bound.** Domain/subdomain examples may be demonstrated only against a cadre-selected target whose legal scope explicitly permits the demonstrated activity.

## Instructor Preparation

Complete before delivery:

1. Review [[02-modules/M13-web-application-enumeration/00-module-overview]], [[02-modules/M13-web-application-enumeration/02-student-notes]], and [[02-modules/M13-web-application-enumeration/04-instructor-checks]].
2. Validate LAB-05 with [[../../03-labs/LAB-05-web-app/03-validation-checklist|LAB-05 validation checklist]].
3. Confirm source/target addressing:
   - Kali/source: `10.10.9.1/24`;
   - Debian FailSafe VM: `10.10.9.10/24`;
   - student URL: `http://10.10.9.10:8080/`;
   - API base: `http://10.10.9.10:8080/api`.
4. Confirm final LAB-05 state has no gateway, no DNS, no NAT/bridged route, and no direct MySQL exposure.
5. Confirm external service exposure from Kali:
   - TCP/8080 reachable;
   - TCP/4000 not required externally;
   - TCP/3306 not exposed externally.
6. Confirm Burp Suite is installed and usable. Students should use Burp as mandatory module tooling. OWASP ZAP may be discussed as an alternative but is not the standard handoff format.
7. Confirm `nmap`, `curl`, `whatweb`, `ffuf`, and browser DevTools are available on student Kali systems.
8. Confirm Kali/SecLists path, preferably `/usr/share/seclists/Discovery/Web-Content/common.txt`.
9. Confirm optional tooling availability if demoed: `httpx`, `httprobe`, `gowitness`, Wappalyzer, OWASP ZAP.
10. Prepare a cadre-approved public target only if conducting the live domain/subdomain demonstration. Record the program scope before class.
11. Build and preview the M13 reveal.js presentation.
12. Prepare an example handoff packet for instructor reference.

## Required Environment State

| Component | Required state |
|---|---|
| Source system | Bare-metal Kali with LAB-05 host-only address `10.10.9.1/24`; interface name deployment-variable |
| Target VM | Debian 12, `10.10.9.10/24`, host-only only, no gateway, no external DNS, no NAT/bridged adapter in final state |
| Application | FailSafe Docker Compose stack running; frontend exposed on TCP/8080; backend and MySQL internal to Compose |
| Student URL | `http://10.10.9.10:8080/` |
| API URL | `http://10.10.9.10:8080/api` through nginx proxy |
| Student evidence workspace | `$HOME/CODEC-M13/{notes,requests,outputs,screenshots}` or cohort-approved equivalent |
| Public domain demo | Optional; cadre-selected, documented, legal-scope only; no unsupervised student scanning |

## Cadre Expected LAB-05 Observations

> [!warning] Do not publish as a student answer key
> These observations support instructor validation and coaching. Student notes should teach discovery methodology without disclosing the complete expected map.

| Area | Expected observation |
|---|---|
| Frontend | `http://10.10.9.10:8080/` returns the FailSafe single-page application |
| Health | `GET /api/health` through `:8080` returns a JSON health response |
| Service exposure | TCP/8080 reachable; TCP/4000 and TCP/3306 are not required externally in the approved baseline |
| Frontend server | nginx or frontend reverse proxy server indicator may appear in headers/fingerprint results |
| Backend framework | Express/Node indicators may appear through proxied API behavior or headers |
| Frontend framework | React/Vite clues appear in page source, bundles, DevTools, or Wappalyzer output |
| Typical API paths | `/api/health`, `/api/register`, `/api/login`, `/api/me`, `/api/logout`, `/api/vault/items`, `/api/vault/unlock`, `/api/vault/items/{id}/share`, `/api/redeem` |
| Session observations | Students may observe cookies, bearer/session material, auth headers, or browser storage behavior depending on application state |
| M14 candidate areas | Login, vault item creation/viewing, sharing, redeeming, and session handling |

## Cadre Control for Public Domain/Subdomain Demonstration

A live public demonstration is optional and must be controlled. Use it only when a named target is within legal authorization. Acceptable target selection model:

- target belongs to a public bug bounty or vulnerability disclosure program;
- scope permits the exact activity being demonstrated;
- activity rate is low and non-disruptive;
- no vulnerability exploitation is performed;
- no authentication bypass, data collection, credential testing, or intrusive scanning is attempted;
- results are used for concept explanation only; and
- students do not independently repeat the activity unless the cadre explicitly authorizes a supervised practice window.

Use placeholders in course material:

```bash
export BB_DOMAIN='<CADRE_APPROVED_BUG_BOUNTY_DOMAIN>'
subfinder -d "$BB_DOMAIN" -all -silent | tee outputs/subdomains.txt
httpx -l outputs/subdomains.txt -silent -sc -title -td -o outputs/alive.txt
```

Do not name a real target in the repository. The cadre selects and validates the target for the cohort.

## Time-Boxed Delivery Flow

| Time | Segment | Method | Instructor responsibility | Student responsibility |
|---:|---|---|---|---|
| 0–20 min | Scope, route, workspace, M14 handoff model | Presentation and checks | Establish enumeration-only boundary and LAB-05 scope | Create workspace and confirm target health |
| 20–60 min | HTTP service and liveness validation | Demo then guided practice | Show service checks, status interpretation, expected external surface | Run route, curl, and nmap checks; record evidence |
| 60–95 min | Domains, subdomains, and alive domains | Concept and optional cadre demo | Explain passive/active discovery and legal boundaries | Observe demo; map concept to LAB-05 local services |
| 95–130 min | Technology identification | Demo then practice | Show headers, `whatweb`, DevTools, response clues | Produce technology fingerprint notes |
| 130–185 min | Burp mapping | Guided practice | Configure proxy, scope, and workflow capture | Browse app, capture flows, identify inputs and sessions |
| 185–220 min | Endpoint discovery and screenshots | Guided practice and optional enrichment | Run bounded `ffuf`, explain status codes, demo optional screenshots | Discover candidate paths and preserve outputs |
| 220–240 min | Handoff packet and checks | Review and coaching | Inspect evidence, remediate gaps, connect to M14 | Submit structured handoff packet |

# Delivery Sequence

## 1. Opening, boundary, and workspace — 0–20 minutes

Frame M13 as the discovery and handoff module for M14. Students may enumerate the approved web application, capture requests, and document candidate inputs. They may not validate vulnerabilities or test public systems during LAB-05 practical work.

Ask:

1. What target is in scope for hands-on enumeration?
2. What is the approved API path?
3. Why do we not connect directly to MySQL?
4. What does M13 provide to M14?
5. What changes when a target is public?

Expected indicators:

- `10.10.9.10` and `http://10.10.9.10:8080/` are the hands-on target;
- `/api` is accessed through `:8080`;
- MySQL is not part of student external enumeration and remains internal;
- M13 produces evidence, requests, endpoint inventory, and input mapping;
- public work requires explicit target scope and cadre direction.

Student workspace:

```bash
mkdir -p ~/CODEC-M13/{notes,requests,outputs,screenshots}
cd ~/CODEC-M13
export APP='http://10.10.9.10:8080'
export API="$APP/api"
date -Is | tee notes/source-state.txt
ip -brief address | tee -a notes/source-state.txt
ip route get 10.10.9.10 | tee outputs/route-to-lab05.txt
curl -i "$API/health" | tee outputs/healthcheck.txt
```

Stop if the health check fails or route evidence does not show the LAB-05 host-only path.

## 2. HTTP service and liveness validation — 20–60 minutes

### 2.1 Teaching model

Translate the uploaded “alive domains” concept into the approved LAB-05 environment. In LAB-05 there are no domains or subdomains. The local equivalent is: “Which approved HTTP services are alive and worth enumerating?”

### 2.2 Service checks

Run from Kali:

```bash
cd ~/CODEC-M13
nmap -n -Pn -sT --reason -p 80,443,8080,4000,3306 10.10.9.10 | tee outputs/lab05-service-check.txt
curl -i "$APP/" | tee outputs/frontend-headers.txt
curl -i "$API/health" | tee outputs/api-health-headers.txt
```

Expected instructor cues:

- TCP/8080 is the expected student-facing service.
- TCP/4000 and TCP/3306 are not required externally in the approved baseline.
- `GET /api/health` through the frontend proxy should return JSON.
- Students should record status codes, server indicators, content type, and unexpected behavior.

Optional `httpx` demonstration if installed:

```bash
printf '%s\n' "$APP" "$API/health" | httpx -sc -title -td -server -ip | tee outputs/httpx-lab05.txt
```

If `httpx` is unavailable, do not spend time installing it during the module. Use `curl` and `nmap` as the required baseline.

## 3. Domains, subdomains, and alive-domain concepts — 60–95 minutes

### 3.1 Concept coverage

Explain:

- domains and subdomains expand web attack surface;
- passive discovery uses public records without direct target interaction;
- active discovery sends requests or DNS queries and may be restricted by rules of engagement;
- liveness checks identify which names answer on HTTP/HTTPS;
- screenshots help prioritize large inventories;
- public work requires explicit permission, even if a tool is easy to run.

### 3.2 Optional legal-scope demonstration

Only if approved for the cohort:

```bash
cd ~/CODEC-M13
export BB_DOMAIN='<CADRE_APPROVED_BUG_BOUNTY_DOMAIN>'
subfinder -d "$BB_DOMAIN" -all -silent | tee outputs/demo-subdomains.txt
httpx -l outputs/demo-subdomains.txt -silent -sc -title -td -o outputs/demo-alive.txt
head -20 outputs/demo-alive.txt
```

Instructor controls:

- announce the target scope and why it is authorized;
- keep volume low;
- avoid vulnerability scans and exploitation;
- do not collect sensitive data;
- do not let students substitute their own targets.

### 3.3 LAB-05 mapping

Return to LAB-05:

```bash
printf '%s\n' "$APP" "$API/health" > outputs/lab05-live-urls.txt
cat outputs/lab05-live-urls.txt
```

Teaching point: public recon finds alive hostnames; LAB-05 enumeration validates alive services and application paths.

## 4. Technology identification — 95–130 minutes

Use multiple weak signals rather than one tool label.

```bash
cd ~/CODEC-M13
whatweb -a 3 "$APP" | tee outputs/whatweb-app.txt
curl -sI "$APP/" | tee outputs/header-app.txt
curl -sI "$API/health" | tee outputs/header-api-health.txt
curl -s "$APP/" | tee outputs/frontend-index.html
```

Browser DevTools procedure:

1. Open `http://10.10.9.10:8080/`.
2. Open Developer Tools.
3. Inspect Network, Sources, Storage/Application, and Console tabs.
4. Identify JavaScript bundle paths, API calls, cookies/storage, response content types, and error clues.
5. Record evidence without interpreting it as a vulnerability yet.

Expected instructor cues:

- frontend app is a single-page application;
- JS bundle names and page behavior point toward a modern frontend framework;
- API responses are JSON;
- error and header behavior may disclose implementation clues;
- missing security headers are observations, not automatically confirmed findings.

## 5. Burp Suite application mapping — 130–185 minutes

### 5.1 Burp setup

Recommended setup:

1. Start Burp Suite.
2. Confirm the proxy listener is active, commonly `127.0.0.1:8080` or another cohort-approved local listener.
3. If a listener port conflicts with the web app, use `127.0.0.1:8081`.
4. Configure the browser/FoxyProxy to the Burp listener.
5. Add target scope: `http://10.10.9.10:8080`.
6. Enable scope filtering to reduce unrelated browser noise.

Expected failure points:

- browser not proxying traffic;
- HTTPS-only browser setting forcing upgrade attempts;
- Burp certificate warnings from unrelated sites;
- target scope not set;
- intercept left on accidentally.

### 5.2 Application flow mapping

Have students browse the app and capture requests for:

1. load landing page;
2. register a lab account with dummy values;
3. log in;
4. view current user/session state;
5. create or view a vault item;
6. unlock or access the vault path when present;
7. create a share link/code for a dummy item;
8. redeem a share code from the intended workflow;
9. log out.

Expected API path families:

```text
/api/health
/api/register
/api/login
/api/me
/api/logout
/api/vault/items
/api/vault/unlock
/api/vault/items/{id}/share
/api/redeem
```

Do not hand students this full list at the start. Use it as an instructor answer key while checking their maps.

### 5.3 Capture requirements

Students should save or export representative requests for:

- one unauthenticated request;
- one registration or login request;
- one authenticated request;
- one vault item request;
- one share-related request;
- one redeem-related request; and
- one logout or session-ending request.

They may use Burp “Save item,” copy as raw HTTP, or paste sanitized request/response snippets into Markdown.

## 6. Content/API discovery and screenshots — 185–220 minutes

### 6.1 Bounded `ffuf` discovery

Use only the approved application path and course wordlist:

```bash
cd ~/CODEC-M13
ffuf -u "$APP/FUZZ" \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -mc 200,204,301,302,307,401,403,405 \
  -o outputs/ffuf-root.json -of json

ffuf -u "$API/FUZZ" \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -mc 200,204,301,302,307,401,403,405 \
  -o outputs/ffuf-api.json -of json
```

Teaching points:

- `401`, `403`, and `405` can be useful discovery signals;
- `404` noise can hide real paths;
- single-page apps often return the same frontend page for many root paths;
- API fuzzing can miss endpoints requiring specific methods or request bodies;
- Burp captures are often better than blind fuzzing for modern apps.

### 6.2 Optional screenshot enrichment

Use screenshotting only if tooling is ready:

```bash
gowitness single "$APP" --destination screenshots
```

If the installed `gowitness` version uses different syntax, use `gowitness --help` or skip the activity. Screenshotting is optional evidence enrichment for M13, not a completion gate.

## 7. Handoff packet and checks — 220–240 minutes

Students assemble a concise packet in `notes/m13-handoff.md`.

Required structure:

```markdown
# M13 Handoff Packet

## Scope and route

## Responsive services and health

## Technology fingerprint

## Application flows captured in Burp

## Endpoint and parameter inventory

## Session and state observations

## Candidate M14 test areas

## Evidence files

## Assumptions and unresolved questions
```

Assess the handoff qualitatively. It is a required practical activity artifact under the course assessment model, but not a separate numeric grade or isolated pass/fail event.

## Instructor Remediation Guidance

| Symptom | Intervention |
|---|---|
| Student attempts exploitation in M13 | Stop and redirect to evidence-only enumeration; explain that M14 owns validation |
| Student scans public target without approval | Stop-work; record policy issue; reset to LAB-05 only |
| Student cannot proxy through Burp | Pair with instructor, verify listener, browser proxy, and scope |
| Student lists endpoints without evidence | Require request/response sample or tool output for each key claim |
| Student treats missing header as a vulnerability finding | Reframe as observation requiring later validation/context |
| Student misses session material | Have them compare unauthenticated and authenticated Burp history |
| Student overuses automation | Require manual interpretation and cap fuzzing to approved paths/wordlists |

## End-of-Module Review

Close by tying the packet directly to M14:

- Which request should be used for SQLi validation?
- Which inputs might accept rendered content?
- Which share/redeem workflow needs access-control testing?
- Which auth/session observations are indicators, not yet findings?
- What evidence proves scope and route compliance?

Direct students to keep their M13 packet available for M14.
