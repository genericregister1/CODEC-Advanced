<!-- slide-id: title -->

# M13 — Web Application Enumeration

Mapping the web surface before validation

---

<!-- slide-id: operating-boundary -->

## Operating Boundary

- Hands-on target: `http://10.10.9.10:8080/`
- API path: `http://10.10.9.10:8080/api`
- Source: Kali on the LAB-05 host-only segment
- Enumeration only in M13
- Vulnerability validation starts in M14

---

<!-- slide-id: module-output -->

## M13 Output

A handoff packet for M14:

- route and health evidence
- responsive service observations
- technology fingerprint
- Burp request/response captures
- endpoint and parameter inventory
- session/state observations
- candidate M14 test areas
- assumptions and limits

---

<!-- slide-id: workflow -->

## Workflow

```text
Confirm scope
  ↓
Validate route and health
  ↓
Enumerate HTTP services
  ↓
Fingerprint technologies
  ↓
Map flows in Burp
  ↓
Discover bounded paths
  ↓
Prepare M14 handoff
```

---

<!-- slide-id: route-health -->

## Route and Health

Start every web activity with proof:

```bash
export APP='http://10.10.9.10:8080'
export API="$APP/api"
ip route get 10.10.9.10
curl -i "$API/health"
```

No route, no health, no testing.

---

<!-- slide-id: http-service-liveness -->

## HTTP Service Liveness

LAB-05 has no DNS or subdomains.

Practical question:

> Which approved HTTP services and paths are alive?

Evidence sources:

- `nmap`
- `curl`
- browser response
- optional `httpx`

---

<!-- slide-id: expected-surface -->

## Expected Student Surface

```text
10.10.9.10:8080       student-facing web app
10.10.9.10:8080/api   proxied API path
```

Backend and database services are not part of the student external surface.

---

<!-- slide-id: domains-subdomains -->

## Domains and Subdomains

On real authorized targets:

```text
scope → passive collection → active discovery if allowed → liveness → triage
```

Examples:

- certificate transparency
- passive DNS
- `subfinder`
- `amass`
- `httpx`
- screenshots

---

<!-- slide-id: public-target-control -->

## Public Target Control

A live public demo is allowed only when cadre confirms:

- named target
- legal program scope
- permitted activity
- low request volume
- no exploitation
- supervised execution

Students do not choose substitute targets.

---

<!-- slide-id: tech-id -->

## Technology Identification

Use several clues:

- headers
- page source
- JavaScript bundles
- DevTools Network tab
- JSON response format
- `whatweb`
- error and status behavior

One tool label is not enough.

---

<!-- slide-id: burp-purpose -->

## Why Burp Matters

M14 needs requests, not just screenshots.

Burp helps you preserve:

- method and path
- headers
- cookies or tokens
- request body
- response body
- status codes
- flow sequence

---

<!-- slide-id: burp-flows -->

## Flows to Capture

Capture representative traffic for:

- application load
- register
- login
- current user/session
- vault interaction
- share creation
- share redemption
- logout

---

<!-- slide-id: input-inventory -->

## Input Inventory

For each candidate input, record:

```text
Flow:
Method/path:
Parameter or body field:
Authentication state:
Observed response:
Evidence reference:
Possible M14 relevance:
```

Candidate does not mean confirmed vulnerability.

---

<!-- slide-id: endpoint-discovery -->

## Bounded Endpoint Discovery

Use approved paths and wordlists:

```bash
ffuf -u "$APP/FUZZ" -w /usr/share/seclists/Discovery/Web-Content/common.txt
ffuf -u "$API/FUZZ" -w /usr/share/seclists/Discovery/Web-Content/common.txt
```

Interpret status codes and response sizes.

---

<!-- slide-id: screenshots -->

## Screenshotting

Screenshotting is optional evidence enrichment.

Useful when there are many live sites or visually distinct apps.

In LAB-05, one main app means Burp and HTTP evidence matter more.

---

<!-- slide-id: automation-boundary -->

## Automation Boundary

Reference-only in M13 LAB-05:

- nuclei templates
- reconFTW
- Osmedeus
- rengine
- aggressive fuzzing

Understand the pipeline. Do not automate beyond the assignment.

---

<!-- slide-id: handoff-packet -->

## Handoff Packet

Required sections:

- Scope and route
- Responsive services
- Technology fingerprint
- Burp flows
- Endpoint and parameter inventory
- Session observations
- Candidate M14 areas
- Assumptions and unresolved questions

---

<!-- slide-id: m14-connection -->

## M14 Connection

M13 asks:

> What exists and how does it behave?

M14 asks:

> Which behaviors are vulnerable, what is the impact, and how do we prove it safely?

---

<!-- slide-id: closeout -->

## Closeout Questions

- Can you prove route and scope?
- Can you explain the main app flows?
- Can you find your Burp captures?
- Can you identify candidate inputs without claiming findings?
- Can M14 start from your packet?
