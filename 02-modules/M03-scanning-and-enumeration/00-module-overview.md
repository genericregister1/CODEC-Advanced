---
id: M03-OVERVIEW
title: M03 — Scanning & Enumeration
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-26
tags: [scanning, enumeration, nmap, service-detection, evidence, vulnerability-research]
module: M03
phase: phase-1
capability_area: enumeration
optional: false
duration_minutes: 210
concept_minutes: 75
demonstration_practice_minutes: 135
delivery_segments_minutes: [75, 10, 15, 20, 18, 18, 15, 25, 10, 4]
primary_course_objective: CO-04
reinforced_course_objectives: [CO-01, CO-02, CO-03]
course_objectives: [CO-04, CO-01, CO-02, CO-03]
poi_activities: [P1-M03-01, P1-M03-LAB]
labs: [LAB-02]
prerequisites: [M00, M02]
enables: [M04, M12, P2-OPS]
module_objectives: [M03-LO-01, M03-LO-02, M03-LO-03, M03-LO-04, M03-LO-05, M03-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M03 — Scanning & Enumeration

## Purpose

M03 converts an instructor-issued authorized network scope into an accurate, evidence-supported inventory of reachable systems and exposed services. Students confirm the source path, discover systems, conduct selected and complete TCP scanning, interpret port and service states, perform focused unauthenticated enumeration, research approved vulnerability candidates, preserve exact results, and produce the Kioptrix handoff required by M04.

The module develops a dependable decision model rather than an exhaustive catalogue of Nmap flags or service-enumeration tools. Every practical action remains inside the isolated LAB-02 network and stops before authentication attacks or exploitation.

## Operational Relevance

A scan command is not the objective. Professional scanning and enumeration require the operator to establish authorization, express scope correctly, select appropriate coverage, understand what generated each result, identify uncertainty, preserve exact values, and choose a justified follow-up. Missing, filtered, inconsistent, or ambiguous output is part of the assessment—not an invitation to overstate a conclusion.

## Scope

### Required capability

- Confirm the approved source system, interface, address, direct route, target range, target list, scan objective, evidence location, and stop conditions.
- Distinguish host discovery, port discovery, service identification, version detection, operating-system estimation, service-specific enumeration, candidate research, and exploitation.
- Discover the expected LAB-02 systems on `10.10.7.0/24` and respond correctly to unexpected systems.
- Conduct selected-port, common-port, and complete TCP scanning with saved normal, grepable, and XML output.
- Use privileged TCP SYN scanning as the normal laboratory method and explain TCP connect scanning as a demonstrated fallback.
- Interpret host status, latency, protocol, port state, state reason, service, product, version, extra information, script output, operating-system confidence, and inconsistencies between scans.
- Enumerate the approved Windows 10, LinuxServices, and Kioptrix service families without credentials.
- Observe selected UDP scanning and explain `open|filtered` ambiguity.
- Observe the controlled LinuxServices TCP/8080 SYN-versus-SYN+URG comparison and explain why one scan does not establish complete knowledge.
- Research the two M04 Kioptrix candidate paths from exact observed fingerprints using Searchsploit and approved supplementary sources.
- Preserve one lightweight evidence record, a target/service inventory, a material failure or limitation where encountered, and the final M04 handoff.
- Apply systematic troubleshooting, stop-work, cleanup, and final-state discipline.

### Required demonstration

- TCP SYN versus TCP connect behavior and privilege requirements.
- Operating-system detection and confidence limitations.
- Selected Windows UDP scanning.
- Targeted, reviewed, non-intrusive NSE use.
- Vulnerability-assessment output as a source of candidates rather than proof.
- LinuxServices TCP/8080 normal SYN versus SYN+URG behavior.
- One scan-speed versus completeness comparison.
- Packet trace or packet capture when the delivery state and time permit.

### Optional expansion

- Student-side packet capture and packet-level interpretation.
- Broader Windows RPC, NetBIOS, and unauthenticated SMB client observation.
- Additional FTP, SSH, SMTP, HTTP, HTTPS, and TLS manual interactions.
- Broader selected UDP scanning.
- XML-assisted Searchsploit research.
- Output parsing, result comparison, and repeated-scan consistency analysis.
- Additional troubleshooting scenarios after core readiness is reached.

Optional expansion does not contribute to the normal readiness standard.

### Reference-only awareness

- Detailed Nmap timing, retry, rate, timeout, parallelism, and scan-order controls.
- The wider Nmap scan-technique inventory.
- The six-layer enumeration methodology beyond the accessible-services layer.
- GUI scanners and broader service-enumeration frameworks.
- Later authenticated enumeration methods.

### Explicit exclusions

- Scanning any public, external, organizational, or unassigned system.
- Credential guessing, password spraying, brute force, credential stuffing, or account enumeration.
- Authenticated SMB, FTP, SSH, RDP, WinRM, SMTP, or web testing in M03 core activity.
- Exploit execution, exploit NSE categories, payloads, persistence, access expansion, or post-access collection.
- Denial-of-service, destructive, intrusive, brute, exploit, fuzzer, or malware NSE categories.
- Broad vulnerability scanners or unreviewed automation.
- General-purpose stealth, concealment, spoofing, decoys, fragmentation, proxy scanning, idle scanning, FTP bounce, or firewall-bypass instruction.
- Directory brute forcing, broad web-content discovery, or web-application enumeration owned by M13.
- Treating a service banner, Nmap guess, NSE result, Searchsploit result, or public proof of concept as proof of vulnerability.

## Nominal Duration

**210 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M03-01` | Authorization, discovery, scanning, enumeration, interpretation, vulnerability-research, evidence, and troubleshooting model | 75 min |
| `P1-M03-LAB` | LAB-02 readiness, demonstration, guided and independent practice, evidence, remediation, and M04 handoff | 135 min |

Breaks, M02-to-M03 transition, daily integration, and closeout remain controlled by the POI.

## Prerequisites and M01 Boundary

Students require:

- M00 authorization, stop-work, workstation, Linux, networking, evidence, and troubleshooting discipline; and
- M02 source-system terminology, path handling, exact-value preservation, output storage, integrity awareness, and cleanup discipline.

M01 research and evidence discipline supports M03, but M03 does not depend on a student-generated M01 target record. The instructor supplies the minimum input: approved source, target range, assigned targets, scanning objective, permitted techniques, evidence location, and stop conditions. Any M01-derived research note is contextual only unless explicitly accepted by the instructor.

## Module Learning Objectives

| ID            | Objective                                                             | Condition                                                                                                                                   | Standard                                                                                                                                                                                                                                                  | Primary evidence                                                             |
| ------------- | --------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| **M03-LO-01** | Confirm scope and select an appropriate discovery or scanning method. | Given an instructor-issued LAB-02 scope, scanning objective, bare-metal Kali workstation, references, and evidence location.                | Verifies source interface/address, direct route, target expression, authorized systems, scan purpose, privilege requirement, evidence path, and stop conditions before execution; selects a method appropriate to the objective without broadening scope. | Method-selection explanation, source-path record, and instructor questioning |
| **M03-LO-02** | Discover hosts and conduct required TCP scanning.                     | Given LAB-02 at `10.10.7.0/24`, the three approved targets, and Nmap.                                                                       | Discovers expected systems, conducts selected/common-port and complete TCP scans, saves `-oA` output, identifies unexpected results, and does not treat missing discovery response as proof that a target is absent.                                      | Host inventory and saved discovery/full-scan output                          |
| **M03-LO-03** | Interpret scan and fingerprint output accurately.                     | Given representative and live Nmap output containing responsive, open, closed, filtered, ambiguous, version, OS, and script results.        | Distinguishes observation from inference; explains host and port states, state reasons, service/product/version output, OS confidence, incomplete results, and material inconsistencies without overstating certainty.                                    | Output-interpretation record and immediate-feedback responses                |
| **M03-LO-04** | Perform focused unauthenticated service enumeration.                  | Given approved Windows, LinuxServices, and Kioptrix targets and a validated tool/script allowlist.                                          | Uses focused Nmap and approved manual checks to collect service-specific details, records exact output and uncertainty, stops at the authentication or exploitation boundary, and selects a justified follow-up.                                          | Windows/Linux guided records and Kioptrix independent record                 |
| **M03-LO-05** | Research and prioritize candidate vulnerabilities.                    | Given exact Kioptrix Samba and Apache/mod_ssl fingerprints, Searchsploit, approved supplementary research, and the M04 handoff requirement. | Uses precise search terms, inspects candidate metadata, compares assumptions with observed evidence, identifies match/mismatch/uncertainty, prioritizes the two approved M04 paths, and does not execute code.                                            | Candidate-research records and applicability rationale                       |
| **M03-LO-06** | Troubleshoot, document, and hand off M03 results.                     | Given one routine scanning/enumeration fault, the course evidence model, and M04 handoff template.                                          | Applies the authorized troubleshooting sequence, corrects or safely escalates the fault, records commands/results/limitations/material assistance, confirms final state, and produces an M04-ready Kioptrix summary.                                      | Practical observation, evidence record, and M04 handoff                      |

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-04 — Network Discovery, Scanning, and Enumeration\|CO-04]] |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01 — Authorization, Scope, Safety, and Evidence Discipline\|CO-01]]; [[../../00-course/course-objectives#CO-02 — Information Collection, Analysis, and Communication\|CO-02]]; [[../../00-course/course-objectives#CO-03 — File Transfers\|CO-03]] |
| Required POI activities | `P1-M03-01`; `P1-M03-LAB` |
| Direct laboratory | [[../../03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference\|LAB-02 — Scanning, Enumeration & Exploitation]] |

## M03-to-M04 Handoff

The M03 evidence package must contain:

1. Kioptrix target identity and observed address;
2. complete TCP coverage result;
3. Samba exposure and the best available fingerprint, including the explicit limitation that the validated Nmap output did not establish an exact Samba version;
4. Apache `1.3.20`, mod_ssl `2.8.4`, and OpenSSL `0.9.6b` evidence from TCP/80 and TCP/443;
5. exact Searchsploit queries and candidate source records for the approved Samba and mod_ssl paths;
6. applicability rationale, mismatch checks, and unresolved uncertainty;
7. confirmation that no exploit code was executed in M03; and
8. evidence paths and final lab state.

M03 owns discovery, enumeration, initial candidate research, evidence quality, and prioritization. M04 owns exploit revalidation, configuration, execution, troubleshooting, access validation, and exploitation evidence.

## Completion and Readiness Criteria

A student is ready for M04 when the instructor has observed that the student can:

- remain within the assigned source, target, time, and technique boundary;
- identify the correct host-only interface and direct route;
- discover the expected LAB-02 systems;
- conduct selected and complete TCP scanning;
- interpret open, closed, filtered, and ambiguous states;
- perform focused unauthenticated enumeration;
- preserve exact commands and output;
- distinguish fact, inference, candidate, and uncertainty;
- research the two approved Kioptrix candidate paths;
- troubleshoot one routine failure;
- produce the required M04 handoff; and
- stop before authentication attacks or exploitation.

Use the course observation states:

- `Observed independently`
- `Observed with support`
- `Needs practice`
- `Not observed`
- `Infrastructure prevented observation`

These observations provide formative readiness information and do not create a separate numeric grade.

## Student Navigation

- [[02-modules/M03-scanning-and-enumeration/02-student-notes|M03 student notes]]
- [[../../03-labs/LAB-02-scanning-enumeration-exploitation/02-quick-reference|LAB-02 quick reference]]
- Use the instructor-provided presentation package and exercise files.
- Preserve the final M03 evidence package for M04.
