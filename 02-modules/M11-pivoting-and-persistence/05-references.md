---
id: M11-REFS
title: M11 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-07
tags: [references, provenance, technical-validation, pivoting, ligolo-ng, proxychains, chisel, portproxy, persistence-awareness]
module: M11
---

# M11 References

## Source Authority

Use references in this order:

1. course-wide authorization, safety, evidence, export, and stop-work controls;
2. the authoritative LAB-03 build, validation, and reset baseline;
3. the proven M11 Ligolo-ng, proxychains, and port-forwarding rehearsal guides supplied for this module;
4. official tool documentation for the delivered versions;
5. instructor-captured fallback outputs when live tooling drifts; and
6. secondary walkthroughs only for troubleshooting context, never as execution authority.

## Internal Sources

| Source | Authority and use | Last reviewed |
|---|---|---:|
| [[../../00-course/course-policies|Course Policies]] | Authorization, scope, source-system, Internet-use, evidence, recording, and stop-work controls | 2026-08-07 |
| [[../../00-course/assessment-strategy|Assessment Strategy]] | Formative observations, support, and evidence interpretation | 2026-08-07 |
| [[../../04-assessments/evidence-requirements|Evidence Requirements]] | Minimum sufficient evidence and handling | 2026-08-07 |
| [[../../03-labs/LAB-03-play-ground/01-lab-guide|LAB-03 Lab Guide]] | Authoritative topology, credentials, lab state, and infrastructure controls | 2026-08-07 |
| [[../../03-labs/LAB-03-play-ground/03-validation-checklist|LAB-03 Validation Checklist]] | Delivery readiness, internal-only target validation, and final-state controls | 2026-08-07 |
| [[../../01-program/program-of-instruction|Program of Instruction]] | Two-hour allocation and activity ownership | 2026-08-07 |
| [[assets/demonstrations/m11-persistence-demo-flow|M11 Persistence Demo Flow]] | Placeholder-governed persistence demonstration framing | 2026-08-07 |
| [[assets/demonstrations/m11-creator-ps1-placeholder|M11 Creator PS1 Placeholder]] | Instructor-only placeholder wrapper for the approved demo artifact | 2026-08-07 |

## Validated Lab Guides Supplied for M11 Build

| Source | Use in M11 | Incorporation rule |
|---|---|---|
| `ligolo step by step.md` | Authoritative proven Ligolo-ng practical path | Preserve the working route-based path in instructor/lab-specific files; do not use autoroute multi-selection; validate with HTTP/curl |
| `M11-Proxychains-and-Port-Forwarding-pivot-setup.md` | Authoritative proxychains/Chisel and portproxy comparison demos | Preserve working commands in instructor/lab-specific files; treat as instructor quick demos in the two-hour module |
| `m11-persistence-demo-sanitized.md` | Placeholder-governed persistence-awareness flow | Preserve exact placeholders; do not generate script content or expand into tradecraft |
| `M11-pivoting-and-persistence-notes-skeleton.md` | Conceptual ordering and student-facing framing | Broaden into complete notes while replacing pivot placeholders with proven commands in instructor/lab files and preserving persistence placeholders |

## External Technical Sources

| Source | Version/date control | Use in M11 | Validation requirement |
|---|---|---|---|
| Ligolo-ng documentation and built-in help | Delivered Kali package version | Proxy/agent model, TUN interface behavior, session and tunnel commands | Rehearse `ligolo-proxy`, agent connection, `ifcreate`, `add_route`, `tunnel_start`, `tunnel_list`, and cleanup before each delivery |
| Linux `iproute2` documentation / built-in help | Delivered Kali version | Route inspection and route replacement | Confirm `ip route get 172.16.0.1` shows `dev ligolo` |
| Evil-WinRM documentation and built-in help | Delivered Kali version | Authorized remote shell and file upload into LAB-03 | Confirm upload and command behavior against `hermanos-dc` |
| curl documentation and built-in help | Delivered Kali and Windows versions | HTTP health-page validation | Confirm `--http1.1 --no-keepalive` behavior against the M11 v1.1 target |
| proxychains4 documentation and local package help | Delivered Kali version | Per-tool TCP proxying demonstration | Confirm local configuration file and proxied curl behavior |
| Chisel documentation and built-in help | Delivered package version | Reverse SOCKS quick demonstration | Confirm approved Windows AMD64 binary and `R:socks` behavior |
| Microsoft `netsh interface portproxy` documentation / built-in help | Delivered Windows Server version | Single-service port-forwarding demonstration | Confirm v4tov4 rule creation, listener, firewall rule, validation, and cleanup |
| Windows Firewall / `netsh advfirewall` documentation / built-in help | Delivered Windows Server version | Portproxy inbound allowance | Confirm `CODEC-M11-Portproxy-8081` creation and deletion |
| Windows Task Scheduler / registry / ADUC documentation | Delivered Windows Server version | Persistence-awareness indicator explanation only | Keep script and setup content placeholder-governed; validate cleanup or lab retirement |

## Current Technical Baseline

| Component | Controlled value |
|---|---|
| Kali LAB-03 address | `10.10.10.1/24` |
| `hermanos-dc` LAB-03 address | `10.10.10.10/24` |
| `hermanos-dc` M11 internal-only address | `172.16.0.13/24` |
| Debian M11 pivot target | `172.16.0.1/24` |
| Health endpoint | `http://172.16.0.1/health.txt` |
| Success indicator | `CODEC-M11-PIVOT-TARGET:OK` |
| Debian web package | `codec-m11-pivot-web-full-setup-v1.1.zip` or later |
| Ligolo approved route | `172.16.0.1/32` only |
| Ligolo control network to avoid | `10.10.10.0/24` |
| Proxychains SOCKS listener | `127.0.0.1:1080` |
| Chisel server port | `9001/tcp` |
| Portproxy listener | `10.10.10.10:8081` |
| Portproxy target | `172.16.0.1:80` |

## Revalidation Triggers

Revalidate and update this file when:

- Kali, Ligolo-ng, Evil-WinRM, curl, proxychains4, Chisel, Windows Server, or VirtualBox changes;
- the Ligolo certificate behavior or package command syntax changes;
- the Windows Ligolo agent binary path changes;
- the approved Chisel Windows binary name or path changes;
- the M11 Debian web package changes;
- `curl` no longer consistently returns the health page;
- browser behavior is used as more than an optional demonstration;
- Windows `netsh interface portproxy` behavior changes;
- the IP Helper service or firewall baseline changes;
- LAB-03 topology is rebuilt;
- the persistence demonstration is changed, hosted, skipped, or converted to captured output; or
- any source introduces stealth, evasion, credential collection, persistence expansion, or activity beyond the approved target.

## Persistence Placeholder Register

These placeholders are intentionally preserved exactly and must not be expanded in repository source:

| Placeholder | Controlled meaning |
|---|---|
| `<PLACEHOLDER - CONTENT FOR PS1 persistence script>` | Body of the instructor-approved persistence demo artifact, stored outside exported course source |
| `<PLACEHOLDER - EVIL-WINRM , UPLOAD SCRIPT>` | Instructor-controlled upload step if a live demo is authorized |
| `<PLACEHOLDER - CODE FOR ADDING SCRIPT TO REGISTRY AND SCHEDULED TASKS>` | Instructor-controlled setup step for registry marker and scheduled execution |
| `<PLACEHOLDER - CODE FOR VALIDATION OF SUCCESS>` | Instructor-controlled validation of the demonstration behavior |
| `<PLACEHOLDER - CLEANUP, REMOVAL FROM REGISTRY>` | Instructor-controlled cleanup or lab-retirement handling |

No M11 persistence placeholder may be resolved in student notes, presentation slides, general lab quick references, or exported artifacts.

## Current Release Dependencies

- The M11 Debian target deployment package is referenced as authoritative but should be folded into the next LAB-03 rebuild package.
- The approved Windows Ligolo agent and Chisel binary paths must be confirmed against the delivered Kali image.
- The persistence demo remains placeholder-governed and should be operationalized only through instructor-controlled storage, such as shared Gitea, if student follow-along is ever authorized.
- Final technical rehearsal remains required before delivery.
