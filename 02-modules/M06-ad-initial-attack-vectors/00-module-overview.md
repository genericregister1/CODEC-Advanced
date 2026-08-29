---
id: M06-OVERVIEW
title: M06 — AD Initial Attack Vectors
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-28
tags: [active-directory, initial-access, llmnr, smb-relay, ipv6, passback, shell-access]
module: M06
phase: phase-1
capability_area: active-directory-initial-access
optional: false
duration_minutes: 210
concept_minutes: 60
demonstration_practice_minutes: 150
delivery_segments_minutes: [10, 30, 35, 40, 35, 25, 25, 10]
primary_course_objective: CO-07
reinforced_course_objectives: [CO-01, CO-02]
course_objectives: [CO-07, CO-01, CO-02]
poi_activities: [P1-M06-01, P1-M06-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M04, M05]
enables: [M07, M08, M09, M10, M11, M12, P2-OPS]
module_objectives: [M06-LO-01, M06-LO-02, M06-LO-03, M06-LO-04, M06-LO-05, M06-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M06 — AD Initial Attack Vectors

## Purpose

M06 places the student source system on the approved LAB-03 network as a non-domain-joined bare-metal Kali host. Students begin without domain credentials. The instructor may note that some corporate penetration tests begin with a low-privilege domain account, but the normal M06 operating condition is that the student must identify whether the environment itself exposes an initial route into Active Directory.

The module teaches selected, authorized Active Directory initial-access vectors in a deliberately isolated environment. Students learn why each vector works, what prerequisite must be present, what evidence proves the result, how mitigations change the outcome, and where the activity stops before M07 post-compromise enumeration.

## Operational Relevance

Internal Active Directory access is rarely a single technique. A student must distinguish name-resolution poisoning, credential capture, offline recovery, authentication relay, authenticated remote execution, IPv6-mediated relay, and application or device passback. M06 turns that distinction into a repeatable decision model:

```text
Observe conditions → Select least-disruptive valid method → Execute only the approved step
→ Validate result → Preserve evidence → Stop or hand off to M07
```

A foothold is the target outcome. Systematic enumeration, privilege expansion, lateral movement, persistence, and domain compromise are downstream modules.

## Scope

### Required core

- Confirm the approved LAB-03 scope, source system, evidence path, and stop conditions before any technique.
- Explain the difference between captured authentication material, cracked plaintext credentials, relayed authentication, and authenticated remote execution.
- Perform a controlled LLMNR poisoning workflow and classify captured NetNTLMv2-style challenge-response material.
- Perform a bounded offline cracking attempt and recover the deliberately recoverable laboratory password.
- Identify an SMB relay-eligible target from instructor-approved evidence and execute the approved SMB relay workflow.
- Interpret normal SMB relay outcomes, including expected protected-data output, a command-execution proof, and an interactive client option where demonstrated.
- Use approved credentials or approved captured authentication material to obtain shell access with Metasploit and PsExec methods, then stop after minimal identity validation.
- Execute the controlled IPv6 DNS takeover workflow with mitm6 and interpret DHCPv6/DNS influence, relay behavior, limited directory artifact, and domain-modification impact where the instructor authorizes it.
- Execute the approved printer passback workflow against the LAB-03 printer simulation and interpret exposed service-account credential behavior.
- Build an initial-attack strategy that prioritizes prerequisites, scope, evidence, disruption, mitigations, and M07 handoff.

### Required demonstrations

- Instructor demonstration before each student execution path.
- Fallback outputs for LLMNR capture, cracking, SMB relay, shell access, IPv6, and passback.
- SMB relay command-execution proof when time or lab state does not allow every optional branch.
- Metasploit session backgrounding and re-entry.
- PsExec, WMIExec, SMBExec, and Evil-WinRM comparison at decision level.
- IPv6 disruption and recovery considerations.

### Optional expansion

- Interactive SMB relay client follow-on after the required relay outcome.
- Alternate shell paths beyond the primary instructor sequence.
- Additional mitigated-state observations.
- Additional NBT-NS comparison where student understanding supports it.

### Reference only

- Password spraying and OSINT as possible information sources in other authorized contexts.
- Broader default-credential review outside approved LAB-03 web interfaces.
- WMIExec and SMBExec as fallback concepts.
- Enterprise hardening implementation sequencing beyond the required mitigation model.

### Explicit exclusions

- Activity against public, production, third-party, or unassigned systems.
- Starting M06 from provided domain credentials as the normal student condition.
- Systematic post-compromise enumeration; M07 owns that activity.
- Credential dumping beyond the exact approved relay outcome in the notes.
- Filesystem browsing, data collection, persistence, pivoting, lateral movement, privilege escalation, or domain compromise outside the explicit instructor-directed IPv6 demonstration outcome.
- Unbounded password spraying, external OSINT execution, social engineering, phishing, or coercion.
- Long-running poisoning or IPv6 interception.
- Unapproved tool options, command expansion, payload changes, or evasion behavior.
- Replacing course placeholders with working syntax in this module source.

## Authoritative Duration

**210 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M06-01` | Initial-access conditions, technique differences, safety framing, mitigation relationships, and strategy model | 60 min |
| `P1-M06-LAB` | Instructor demonstrations, individual student execution, evidence capture, troubleshooting, and M07 handoff | 150 min |

The AD foundation check before M06, Day 3 immediate checks, daily closeout, breaks, and snapshot restoration are controlled outside the M06 allocation by the POI and backend operator process.

## Delivery Schedule

| Segment | Time | Outcome |
|---|---:|---|
| Opening context and safety gate | 10 min | Confirm no initial domain credentials, bare-metal Kali source system, LAB-03 only, evidence path, and stop conditions |
| LLMNR poisoning and cracking | 30 min | Capture, classify, crack, preserve evidence, and explain mitigations |
| SMB relay | 35 min | Validate target eligibility, execute relay, interpret normal outputs, and explain defenses |
| Gaining shell access | 40 min | Demonstrate and practice Metasploit/password, Metasploit/hash, PsExec/password, and PsExec/hash at shallow depth |
| IPv6 attacks | 35 min | Execute short controlled mitm6 window, interpret relay and artifact outcomes, explain disruption and defenses |
| Passback attacks | 25 min | Use the printer simulation to demonstrate credential passback and defensive controls |
| Initial attack strategy | 25 min | Select methods by prerequisite, disruption, evidence, and stop condition |
| Readiness and handoff | 10 min | Confirm evidence sufficiency, cleanup direction, and M07 boundary |

## Prerequisites and Handoff

Students require:

- M00 authorization, scope, stop-work, safe lab conduct, workstation, and evidence discipline;
- M01 information-source and research discipline;
- M02 local file organization and controlled artifact handling;
- M03 host/service observation and prerequisite validation;
- M04 access validation, shell identity checks, supported troubleshooting, and exploitation boundaries; and
- M05 Active Directory identity, domain controller, domain member, DNS, authentication, authorization, NTLM, LDAP, SMB, RDP, and WinRM awareness.

The M06-to-M07 handoff must contain:

1. technique attempted and prerequisite evidence;
2. source system and LAB-03 target context;
3. captured authentication event or credential result where applicable;
4. relay or shell result where applicable;
5. identity and privilege observation;
6. mitigation or failure interpretation;
7. raw-output or screenshot reference under the approved evidence path;
8. cleanup or snapshot-restoration status; and
9. one clear next-step question for M07.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M06-LO-01** | Classify initial-access method families and select an authorized method. | Given LAB-03 scope, M05 AD foundations, M03/M04 observation discipline, and a technique menu. | Distinguishes capture, cracking, relay, credential use, shell access, IPv6-mediated relay, and passback; selects a method based on prerequisite evidence, disruption, mitigation state, expected output, and stop condition. | Strategy worksheet, oral questioning, and method-selection entry |
| **M06-LO-02** | Capture and recover credentials through the controlled LLMNR workflow. | Given the assigned isolated LAB-03 network, enabled LLMNR, a deterministic authentication event, and authorized placeholders. | Runs only the approved capture workflow, classifies the material correctly, recovers the deliberately recoverable laboratory password, preserves evidence, and explains mitigations. | Capture evidence, cracking result, interpretation, and mitigation note |
| **M06-LO-03** | Execute and interpret the approved SMB relay workflow. | Given an approved target list, an incoming authentication event, signing-state evidence, and the account/host relationship required by LAB-03. | Validates target eligibility, executes the authorized relay workflow, interprets protected-data, command-output, or interactive-client outcomes, records evidence, and explains relay defenses. | Relay eligibility record, relay output, and defense explanation |
| **M06-LO-04** | Obtain and validate initial shell access using approved credential or authentication-material paths. | Given an approved target, credential or hash material from the module flow, and instructor-directed placeholders. | Demonstrates or executes Metasploit and PsExec password/hash paths at shallow depth, validates only identity/host/privilege context, and stops before enumeration. | Shell confirmation evidence and stop-condition acknowledgement |
| **M06-LO-05** | Execute and control IPv6-mediated initial-access activity. | Given LAB-03 IPv6 state, instructor-controlled timing, authorized mitm6 and relay placeholders, and snapshot-restoration expectations. | Runs the approved short window, interprets DHCPv6/DNS influence and relay result, records bounded output, explains disruption risk and mitigations, and follows cleanup direction. | IPv6 workflow evidence, timing note, result interpretation, and cleanup status |
| **M06-LO-06** | Explain passback and produce an M07-ready handoff. | Given the LAB-03 printer simulation, service-account model, and the completed technique evidence set. | Executes or interprets the passback workflow, explains device/application credential risk, consolidates evidence, identifies what M07 owns next, and excludes post-compromise activity. | Passback evidence, consolidated evidence report, and M07 handoff note |

## Course and Program Mapping

| Relationship                 | Mapping                                                                                                                                                                                                          |
| ---------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Primary course objective     | [[../../00-course/course-objectives#CO-07\|CO-07]] — Active Directory Initial Access                                                                                                                             |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01\|CO-01]] authorization, scope, safety, and evidence discipline; [[../../00-course/course-objectives#CO-02\|CO-02]] information collection, analysis, and communication |
| Required POI activities      | `P1-M06-01`; `P1-M06-LAB`                                                                                                                                                                                        |
| Direct laboratory            | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]]                                                                                                                                    |
| Immediate prerequisite       | [[../M05-active-directory-overview/00-module-overview\|M05 — Active Directory Overview]]                                                                                                                         |
| Downstream handoff           | [[../M07-ad-post-compromise-enumeration/00-module-overview\|M07 — AD Post-Compromise Enumeration]]                                                                                                               |

## Laboratory Relationship

M06 uses LAB-03 as an individual local laboratory on each student machine. The student source system is the course-standard bare-metal Kali host connected to the approved host-only laboratory network. The module does not redefine LAB-03 infrastructure. It relies on the instructor and backend operators to provide the current LAB-03 build, validate the required states, and restore baseline snapshots where directed.

The M06-relevant LAB-03 state includes:

- `lospollos.local` domain context;
- `hermanos-dc` as the domain controller;
- `heisenberg` and `capncook` as domain workstations;
- `10.10.10.50` Debian/Samba/Winbind printer simulation with Flask web interface on TCP/8080;
- LLMNR enabled;
- SMB relay eligibility on the designated workstation target;
- required local-administrator relationships for the relay and shell-access exercises;
- IPv6 state that supports the controlled mitm6 workflow;
- intentionally unencrypted LDAP simple-bind behavior in the printer passback simulation;
- no Internet access during course lab operation; and
- baseline snapshot restoration by backend operators at the end of the day or controlled break when needed.

## Completion and Readiness Criteria

A student is ready for M07 when the instructor observes that the student can:

- explain why each attempted method was or was not appropriate;
- distinguish captured material, cracked password, relayed authentication, and shell access;
- preserve required evidence without exposing unnecessary secrets;
- validate one foothold or authentication outcome;
- stop after minimal identity and privilege confirmation;
- describe at least one mitigation for each technique family; and
- produce a concise M07 handoff note.

## Student Navigation

- [[02-modules/M06-ad-initial-attack-vectors/02-student-notes|Student notes]]
- Use the presentation package supplied for the cohort.
- Follow instructor direction for all LAB-03 activity.
- Use the repository-approved lightweight evidence model and local per-student evidence directory.
