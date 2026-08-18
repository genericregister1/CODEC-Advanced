---
id: M13-REFS
title: M13 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-18
tags: [web-security, web-enumeration, references]
module: M13
---

# M13 References

## Primary Course Sources

| Source | Version or date | Use in module | Last validated |
|---|---|---|---|
| Uploaded `1_Enumerating_HTTP_HTTPS-ENG.md` | 2026-08 source package | Source concept for HTTP/HTTPS service checks, headers, endpoint discovery, and TLS concept coverage | 2026-08-18 |
| Uploaded `2_Finding_Subdomains-ENG.md` | 2026-08 source package | Source concept for subdomain discovery adapted to authorization-controlled demo | 2026-08-18 |
| Uploaded `3_Identifying_Website_Technologies-ENG.md` | 2026-08 source package | Source concept for `whatweb`, headers, DevTools, and stack identification | 2026-08-18 |
| Uploaded `4_Information_Gathering_with_Burpsuite-ENG.md` | 2026-08 source package | Source concept for Burp Suite mapping, proxy setup, site map, history, and Repeater/Intruder orientation | 2026-08-18 |
| Uploaded `5_Finding_Alive_Domains-ENG.md` | 2026-08 source package | Source concept for liveness checks; adapted from localhost/direct backend assumptions to LAB-05 frontend path | 2026-08-18 |
| Uploaded `6_Screenshotting-ENG.md` | 2026-08 source package | Source concept for screenshotting as optional evidence enrichment | 2026-08-18 |
| Uploaded `7_Automating_Enumeration-ENG.md` | 2026-08 source package | Source concept for automation orientation; broad frameworks kept reference-only | 2026-08-18 |
| Uploaded `8_Additional_Resources-ENG.md` | 2026-08 source package | Source concept for supplementary tool/resource categories | 2026-08-18 |
| LAB-05 FailSafe package | `0.9.0 in-review` | Approved isolated target environment for M13 and M14 | 2026-08-18 |
| M14 module package | `0.9.0 in-review` | Defines downstream handoff requirements and vulnerability-validation boundary | 2026-08-18 |

## External References

| Source | Use in module | Notes |
|---|---|---|
| OWASP Web Security Testing Guide | Methodology reference for information gathering, configuration, and testing discipline | Use as a conceptual reference, not as a script to run wholesale |
| Burp Suite documentation and Web Security Academy | Proxy workflow, HTTP history, Repeater, Intruder orientation, and learning reinforcement | Burp is the mandatory M13 proxy baseline |
| OWASP ZAP documentation | Optional alternative proxy reference | Student practice is optional/enrichment |
| SecLists | Approved wordlist source already present on Kali in many builds | Use `/usr/share/seclists/Discovery/Web-Content/common.txt` or instructor-approved alternate |
| nmap NSE documentation | HTTP scripts and service detection reference | Use only approved target/scope |
| ProjectDiscovery `subfinder` and `httpx` documentation | Domain/subdomain and liveness concept references | Public demos require cadre-selected legal-scope target |
| WhatWeb documentation | Technology fingerprinting reference | Validate with manual observations |
| gowitness documentation | Optional screenshotting reference | Command syntax varies by version |

## Version-Sensitive Notes

- The source package originally used `localhost`, direct backend `:4000`, and direct MySQL visibility. CODEC M13 adapts the content to the approved LAB-05 model: `http://10.10.9.10:8080/` and `/api` through the frontend proxy, with MySQL internal-only.
- `httpx`, `httprobe`, `gowitness`, and Wappalyzer are natural module tools but optional for student hands-on practice.
- Broad automation platforms such as nuclei, reconFTW, Osmedeus, and rengine are reference-only in M13 and are not hands-on LAB-05 activities.
- Public bug-bounty-scope demonstrations are cohort-specific and must not be hardcoded into the repository.
- Burp Suite UI labels and proxy defaults may differ by version; instructor preparation should confirm exact classroom behavior.
- `ffuf` output and filters vary by app state; use status codes and response size interpretation rather than a single magic result.
