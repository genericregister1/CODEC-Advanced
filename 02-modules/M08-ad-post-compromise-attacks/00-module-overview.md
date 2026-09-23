---
id: M08-OVERVIEW
title: M08 — AD Post-Compromise Attacks
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-31
tags: [active-directory, post-compromise, credential-access, pass-the-hash, kerberoasting, token-impersonation]
module: M08
phase: phase-1
capability_area: active-directory-post-compromise-attacks
optional: false
duration_minutes: 270
concept_minutes: 75
demonstration_practice_minutes: 195
delivery_segments_minutes: [15, 50, 45, 10, 45, 45, 35, 10, 30, 25, 15]
primary_course_objective: CO-09
reinforced_course_objectives: [CO-01, CO-03, CO-06, CO-07, CO-08]
course_objectives: [CO-09, CO-01, CO-03, CO-06, CO-07, CO-08]
poi_activities: [P1-M08-01, P1-M08-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M04, M05, M06, M07]
enables: [M09, M10, M11, M12, P2-OPS]
module_objectives: [M08-LO-01, M08-LO-02, M08-LO-03, M08-LO-04, M08-LO-05, M08-LO-06, M08-LO-07, M08-LO-08, M08-LO-09, M08-LO-10, M08-LO-11]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-31
---

# M08 — AD Post-Compromise Attacks

## Purpose

M08 converts the M06 initial-access outcome and the M07 post-compromise enumeration record into controlled post-compromise attack validation inside the isolated LAB-03 Active Directory environment. Students use the same approved credential and foothold context produced by M06/M07, select appropriate technique families, execute guided workflows, interpret success, failure, and partial success, preserve evidence, and stop at the correct boundary before M09 domain-compromise activity.

The module is practical, but it is not an unrestricted attack manual. The instructional priority is disciplined decision-making:

```text
What do we have? → What can it legitimately test? → What proves the result?
→ What must be protected? → Where does M08 stop and M09 begin?
```

## Operational Relevance

Post-compromise work is where small identity mistakes become large operational mistakes. A plaintext password, an NT hash, a Kerberos service ticket, a Windows token, a saved credential, and a credential-dumping result are not interchangeable. Each has different prerequisites, evidence value, risk, and downstream consequence.

M08 teaches students to distinguish those materials and use them only in the assigned lab. The module reinforces that credential material is sensitive even when it comes from a course environment and that an attack result is not valid until identity, target, privilege, and scope are verified.

## Scope

### Required core

- Confirm the approved LAB-03 source, targets, credential context, evidence path, and stop conditions before execution.
- Use the M06/M07 handoff as the starting point without re-teaching initial access or broad enumeration.
- Execute pass-the-password validation with NXC and interpret `Pwn3d!` as an administrative-access indicator, not automatic domain compromise.
- Explain why pass-the-hash works in NTLM contexts and execute a bounded pass-the-hash workflow with approved lab material.
- Use both NXC and Impacket at the appropriate beginner level and explain why tool selection matters.
- Distinguish SAM, LSA, and LSASS as local account storage, security decision context, and live process context.
- Dump and crack approved lab hash material under instructor guidance, using fallback files when directed.
- Execute Kerberoasting at M08 depth and interpret the SPN, service-account, ticket, and cracking result.
- Execute token impersonation with the Metasploit/Incognito path under instructor direction and verify the controlled impact.
- Execute the approved LNK file attack workflow with a controlled lab trigger.
- Explain GPP `cPassword` exposure as reference-only awareness.
- Use Mimikatz in the intentionally weakened lab baselineand explain why normal endpoint protection would typically detect it.
- Preserve evidence without unnecessary credential exposure and prepare a bounded M09 handoff.

### Required demonstrations

- Instructor demonstration before each student execution path.
- NXC database awareness and result review.
- SAM/LSA/LSASS output-category interpretation.
- Fallback hash files and fallback credential handling.
- Controlled token/session setup for impersonation.
- NXC Slinky as a reference or instructor expansion when schedule allows.
- Mimikatz output interpretation.

### Optional expansion

- Additional comparison between NXC modules and Impacket utilities after the required workflows complete.
- NXC Slinky demonstration if the cohort is on schedule.
- Additional mitigation discussion for managed service accounts, local-admin password management, and LSASS protections where time permits.

### Reference only

- GPP `cPassword` decryption workflow and legacy artifact triage.
- Over-pass-the-hash, pass-the-ticket, silver-ticket, golden-ticket, DCSync, and NTDS.dit handling as later-module concepts.
- Production detection engineering, incident response, and enterprise hardening implementation sequencing.

### Explicit exclusions

- Activity against public, production, third-party, or unassigned systems.
- Re-teaching M06 initial-access workflows or M07 enumeration workflows beyond short transitions.
- Uncontrolled lateral movement, broad data access, persistence, domain-wide compromise, or post-exploitation beyond the bounded M08 proofs.
- Bypass, evasion, stealth, obfuscation, payload mutation, antivirus bypass, EDR bypass, or control defeat.
- Full Mimikatz operator training.
- Full Kerberos theory, Windows internals, or AD administration coverage.

## Authoritative Duration

**270 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M08-01` | Post-compromise attack model, credential material, pass attacks, Kerberoasting, token, LNK, GPP, Mimikatz, mitigation, and strategy framing | 75 min |
| `P1-M08-LAB` | Instructor demonstrations, individual student execution, evidence capture, troubleshooting, reset, checks, and M09 handoff | 195 min |

Day 4 includes a controlled spillover decision block. Up to 30 minutes may move into the opening of Day 5 only for approved M08 evidence, checks, or safe reset.

## Delivery Schedule

| Segment | Time | Outcome                                                                                   |
|---|---:|---|
| Opening boundary and M07 handoff | 15 min | Confirm approved context, evidence root, and M08/M09 boundary                             |
| Pass attacks | 50 min | Execute pass-the-password and pass-the-hash; interpret NXC and Impacket results           |
| Windows credential storage and hash workflows | 45 min | Explain SAM/LSA/LSASS; dump and crack approved lab hash material                          |
| Pass-attack mitigations | 10 min | Connect local-admin reuse, password strength, least privilege, and PAM to observed risk   |
| Kerberoasting | 45 min | Execute ticket request and cracking workflow; interpret privileged service-account impact |
| Token impersonation | 45 min | Execute Metasploit/Incognito workflow and controlled proof under instructor supervision   |
| LNK file attacks | 35 min | Execute controlled file-trigger workflow and interpret capture conditions                 |
| GPP `cPassword` awareness | 10 min | Explain historical exposure and modern relevance without live decryption                  |
| Mimikatz | 30 min | Execute lab workflow; discuss detection and no-evasion boundary                           |
| Strategy, evidence, and M09 handoff | 25 min | Build method-selection and downstream handoff record                                      |
| Buffer, remediation, and reset | 15 min | Use fallback artifacts, resolve evidence gaps, and validate cleanup                       |

## Prerequisites and Handoff

Students require M00 authorization/evidence discipline, M02 file-transfer discipline, M03/M04 technical observation and access-validation discipline, M05 AD foundations, M06 initial-access results, and M07 enumeration outputs. M01 is not treated as an authoritative direct dependency while it remains scaffold maturity.

The normal M07-to-M08 handoff must contain an approved low-privileged domain credential context or fallback, current host and domain context, confirmed LAB-03 targets, selected NXC/LDAP/BloodHound or ldapdomaindump observations, candidate M08 questions, an evidence path, and no unresolved scope uncertainty.

## Module Learning Objectives

| ID            | Objective                                                                                 | Condition                                                                                            | Standard                                                                                                                                                                                                                                               | Primary evidence                                                         |
| ------------- | ----------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------ |
| **M08-LO-01** | Explain the M06/M07-to-M08 transition and select an authorized post-compromise technique. | Given LAB-03 scope, M06/M07 handoff evidence, and the M08 technique menu.                            | Distinguishes enumeration findings from attack execution, identifies source/target/credential context, selects a valid method, and states stop conditions before execution.                                                                            | Opening context check and method-selection entry                         |
| **M08-LO-02** | Execute and interpret pass-the-password validation.                                       | Given approved LAB-03 credentials, target range, NXC, and instructor direction.                      | Tests only assigned LAB-03 targets, interprets successful login and `Pwn3d!` indicators correctly, distinguishes local and domain identity, and records sufficient evidence.                                                                           | NXC result record and interpretation                                     |
| **M08-LO-03** | Execute and interpret pass-the-hash validation.                                           | Given approved NTLM hash material, target context, and allowed NXC/Impacket workflows.               | Explains why NTLM can authenticate without plaintext password, runs the approved workflow, validates resulting access, and records limitations.                                                                                                        | Hash-use result and privilege interpretation                             |
| **M08-LO-04** | Explain Windows credential storage and process context.                                   | Given instructor demonstration and output categories for SAM, LSA, and LSASS.                        | Describes SAM, LSA, and LSASS at beginner level, states what may or may not be present, and explains sensitive-output handling.                                                                                                                        | Oral check and evidence note                                             |
| **M08-LO-05** | Dump and crack approved lab hash material.                                                | Given approved lab-generated material, fallback files, and instructor-guided tool workflows.         | Extracts the required hash portion where directed, performs the authorized cracking step, records result or controlled failure, and avoids unnecessary secret exposure.                                                                                | Hash file reference, cracking result, and interpretation                 |
| **M08-LO-06** | Execute and interpret Kerberoasting at M08 depth.                                         | Given approved domain credentials, a LAB-03 SPN-backed account, Impacket, and cracking tool support. | Requests the approved service-ticket material, cracks or uses fallback result as directed, identifies service-account impact, and stops before broader domain-compromise activity.                                                                     | Kerberoast artifact, cracked result or fallback, and impact note         |
| **M08-LO-07** | Execute a controlled token impersonation workflow.                                        | Given an approved Windows host/session condition and the instructor-led Metasploit/Incognito path.   | Lists and selects only the instructed token, validates impersonated context, creates or validates the `ehrmantraut` proof account as a Backup Operators and Remote Management Users member, records evidence, and follows M09 handoff/reset direction. | Token observation, Backup Operators proof result, and handoff/reset note |
| **M08-LO-08** | Execute a controlled LNK file attack workflow.                                            | Given an approved share, controlled trigger, listener context, and instructor direction.             | Creates or places only the approved artifact, captures the expected authentication event or controlled absence, and records trigger/evidence details.                                                                                                  | LNK placement record and capture observation                             |
| **M08-LO-09** | Explain GPP `cPassword` exposure.                                                         | Given instructor explanation and LAB-03 reference context.                                           | Describes why historical GPP credential storage mattered, why old SYSVOL artifacts can remain relevant, and why live decryption is reference-only in M08.                                                                                              | Oral check                                                               |
| **M08-LO-10** | Use Mimikatz in a controlled lab workflow.                                                | Given an intentionally weakened LAB-03 host, instructor direction, and approved workflow.            | Explains what Mimikatz is, why it is sensitive, why normal endpoint protection often detects it, executes only the approved lab step, and excludes bypass/evasion.                                                                                     | Result summary and detection-boundary note                               |
| **M08-LO-11** | Produce a bounded M09 handoff.                                                            | Given all M08 results, limitations, and evidence.                                                    | Summarizes usable credentials/material, technique outcomes, the `ehrmantraut` Backup Operators and Remote Management Users proof-account state, mitigations, unresolved uncertainty, and next M09 questions without expanding into M09 execution.      | M09 handoff note                                                         |

## Course and Program Mapping

| Relationship                 | Mapping                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Primary course objective     | [[../../00-course/course-objectives#CO-09 — Active Directory Post-Compromise Attacks\|CO-09]] — controlled credential reuse, extraction, privilege abuse, and lateral-movement validation                                                                                                                                                                                                                                                                                                   |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01 — Course Authorization, Safety, and Operating Discipline\|CO-01]]; [[../../00-course/course-objectives#CO-03 — File Transfers and Artifact Handling\|CO-03]]; [[../../00-course/course-objectives#CO-06 — Active Directory Fundamentals\|CO-06]]; [[../../00-course/course-objectives#CO-07 — Active Directory Initial Attack Vectors\|CO-07]]; [[../../00-course/course-objectives#CO-08 — Active Directory Post-Compromise Enumeration\|CO-08]] |
| Required POI activities      | `P1-M08-01`; `P1-M08-LAB`                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| Direct laboratory            | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]]                                                                                                                                                                                                                                                                                                                                                                                                               |

## Downstream Enablement

M08 directly supports M09 domain-compromise validation, M10 additional AD attack decision-making, M11 pivoting and persistence boundary control and cleanup, M12 independent full-mission planning, and Phase 2 credential-use and attack-path reasoning.

## Completion Criteria

A student completes M08 when the instructor confirms that the student can identify approved source/target/material boundaries, execute required workflows inside LAB-03 under direction, explain the difference between password reuse, hash reuse, ticket exposure, token impersonation, file-triggered authentication, and credential dumping, preserve sufficient evidence, explain concise mitigations, document reset, and produce a bounded M09 handoff note.

## Student Navigation

1. Read [[02-modules/M08-ad-post-compromise-attacks/02-student-notes|M08 Student Notes]].
2. Use [[../../03-labs/LAB-03-play-ground/02-quick-reference|LAB-03 Quick Reference]] only as directed by the instructor.
3. Store evidence under `~/labs/play-ground/m08/`.
4. Use the Reveal.js presentation package for review and recap.
5. Stop when the instructor declares the M09 boundary reached.
