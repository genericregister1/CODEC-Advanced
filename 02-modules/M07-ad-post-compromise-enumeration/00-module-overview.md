---
id: M07-OVERVIEW
title: M07 — AD Post-Compromise Enumeration
type: module-overview
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-29
tags: [active-directory, post-compromise, enumeration, ldap, bloodhound, nxc, impacket]
module: M07
phase: phase-1
capability_area: active-directory-post-compromise-enumeration
optional: false
duration_minutes: 180
concept_minutes: 60
demonstration_practice_minutes: 120
delivery_segments_minutes: [10, 20, 35, 35, 20, 35, 15, 10]
primary_course_objective: CO-08
reinforced_course_objectives: [CO-01, CO-02, CO-06, CO-07]
course_objectives: [CO-08, CO-01, CO-02, CO-06, CO-07]
poi_activities: [P1-M07-01, P1-M07-LAB]
labs: [LAB-03]
prerequisites: [M00, M02, M03, M04, M05, M06]
enables: [M08, M09, M10, M11, M12, P2-OPS]
module_objectives: [M07-LO-01, M07-LO-02, M07-LO-03, M07-LO-04, M07-LO-05, M07-LO-06, M07-LO-07, M07-LO-08, M07-LO-09, M07-LO-10]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 — AD Post-Compromise Enumeration

## Purpose

M07 teaches controlled post-compromise enumeration in the authorized LAB-03 Active Directory environment. Students start with a low-privileged domain credential from M06, or an instructor-provided equivalent fallback, then confirm their current context, enumerate the local Windows host where applicable, collect domain information, generate structured LDAP and BloodHound artifacts, interpret bounded findings, and prepare a handoff for M08.

The module exists to slow students down after initial access. The professional outcome is not “run the next attack.” The outcome is to establish facts: who the student is, where that identity can authenticate, what host and domain relationships are visible, what evidence supports those conclusions, what remains uncertain, and what question should be tested next under M08 authority.

## Operational Relevance

Post-compromise enumeration is a recurring decision cycle. Every new credential, group membership, host session, network position, or access path can change what the student can see. M07 introduces the repeatable model:

```text
Confirm access context → Enumerate host → Enumerate domain → Collect structured data
→ Interpret bounded relationships → Preserve evidence → Hand off to M08
```

This module connects M06 initial-access outcomes to M08 post-compromise attacks. It intentionally stops before privilege escalation, ticket requesting, credential dumping, lateral movement, persistence, or domain compromise.

## Scope

### Required core

- Confirm the approved LAB-03 scope, source system, artifact path, and stop conditions before enumeration.
- Reconstruct the M06 handoff without exposing passwords, hashes, or unnecessary credential material.
- Confirm current user, hostname, domain, logon server, local group membership, local administrator membership, local privileges, and basic network configuration from a Windows shell or instructor fallback.
- Distinguish host enumeration from domain enumeration and explain why enumeration repeats after context changes.
- Use NXC SMB/LDAP-style enumeration as the primary student domain-enumeration workflow.
- Identify domain controllers, domain users, groups, computers, SMB shares, password-policy observations, and local-versus-domain identity boundaries.
- Run ldapdomaindump when credentials, DNS, and LDAP are stable, then preserve and inspect the generated output categories.
- Start preconfigured BloodHound CE with `bloodhound-start`, collect CE-compatible data with `bloodhound-ce-python`, ingest the resulting archive or JSON files, and perform bounded analysis.
- Record import confirmation, the current user node, one group/computer/local-administrator relationship, one M08 candidate question, and any limitation or failure.
- Produce a concise M07 evidence record and M08 handoff note.

### Required demonstrations

- Instructor demonstration of first-time BloodHound CE setup concepts on a non-preconfigured laptop or clean instance while student stations remain preconfigured.
- Instructor demonstration of sessions or logged-on-user checks and interpretation.
- Instructor demonstration of selected Impacket enumeration commands as a multi-tool comparison.
- Instructor demonstration of NXC BloodHound collection.
- Instructor demonstration of SharpHound CE as the Windows-side BloodHound collector.
- Fallback artifact usage for ldapdomaindump and BloodHound when live collection fails.

### Optional expansion

- Student execution of selected Impacket commands where time and lab stability permit.
- Student execution of SharpHound CE under instructor direction when timing, class performance, and endpoint-control behavior permit.
- Additional BloodHound relationship review beyond the minimum finding standard.
- Additional comparison of SMB, LDAP, RPC, WinRM, and RDP visibility where the instructor can keep the activity bounded.

### Reference only

- SPN enumeration as an awareness bridge to M08; ticket requesting and cracking are not M07 activity.
- AD CS identification as awareness for later Active Directory attack content; AD CS abuse is not M07 activity.
- Advanced BloodHound queries, graph management, and large-enterprise analysis workflows.

### Explicit exclusions

- Initial-access workflows owned by M06.
- Privilege escalation, credential dumping, pass-the-hash execution, ticket requesting, ticket cracking, Kerberoasting execution, lateral movement, persistence, domain compromise, or attack-path exploitation.
- PlumHound, PingCastle, or full BloodHound analyst training.
- Public, production, third-party, or unassigned systems.
- Unapproved command expansion, tool option changes, stealth, evasion, or bypass behavior.
- Replacing sanitized placeholders with populated operational commands, private credentials, hashes, payloads, or sensitive output.

## Authoritative Duration

**180 net instructional minutes**:

| POI activity | Purpose | Time |
|---|---|---:|
| `P1-M07-01` | Enumeration model, host-versus-domain context, method selection, collector comparison, evidence expectations, and M08 boundary | 60 min |
| `P1-M07-LAB` | Host enumeration, NXC/LDAP enumeration, ldapdomaindump, BloodHound CE collection/import, bounded analysis, evidence, and handoff | 120 min |

Breaks, Day 4 opening, transition into M08, and wider daily pacing are controlled by the POI.

## Prerequisites and Handoff

Students require:

- M00 authorization, source/target/path discipline, evidence, stop-work, cleanup, and workstation practices;
- M02 file-transfer and artifact-handling practices, especially for optional SharpHound demonstration flow;
- M03 enumeration reasoning and evidence interpretation;
- M04 controlled exploitation boundary discipline;
- M05 Active Directory identity, host, domain, DNS, group, authentication, and authorization foundations; and
- M06 initial-access outcome and stop-at-foothold discipline.

The normal M06-to-M07 handoff contains:

1. approved LAB-03 scope and source system;
2. low-privileged domain credential context, without exposing the secret value in student notes;
3. optional instructor-provided Windows shell fallback when M06 was incomplete or inconsistent;
4. target host context when a shell is available, defaulting to `heisenberg` if the instructor has not selected a different workstation;
5. evidence of the M06 outcome; and
6. a clear statement that systematic enumeration begins in M07, not M06.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary evidence |
|---|---|---|---|---|
| **M07-LO-01** | Explain the distinction between initial access, post-compromise enumeration, and post-compromise attack execution. | Given the M06 handoff and LAB-03 scope. | Correctly identifies the M07 starting condition, M07 activity boundary, and M08 ownership of attack execution. | Instructor questioning and handoff statement |
| **M07-LO-02** | Validate current user, host, privilege, network, and domain context. | Given an approved Windows shell or instructor-provided equivalent output. | Records identity, hostname, domain/logon-server context, local groups, privileges, and relevant network state without exploring unrelated data. | Host-context evidence record |
| **M07-LO-03** | Distinguish local host enumeration from domain enumeration. | Given host commands, domain credentials, and LAB-03 domain services. | Explains what each method can and cannot prove, and when enumeration should repeat after context changes. | Immediate-feedback questions |
| **M07-LO-04** | Use approved NXC SMB/LDAP-style enumeration to build a bounded domain picture. | Given a low-privileged domain credential and reachable LAB-03 domain controller. | Identifies DC context, users, groups, computers, shares, password policy, and target-selection observations using generalized approved syntax. | NXC output summary and artifact reference |
| **M07-LO-05** | Explain where Impacket fits in a multi-tool AD enumeration workflow. | Given selected Impacket examples and NXC comparison. | Identifies Impacket as focused protocol tooling and distinguishes enumeration-only use from later attack execution. | Instructor observation or optional output note |
| **M07-LO-06** | Run or interpret ldapdomaindump collection and preserve output artifacts. | Given valid credentials, DNS/LDAP reachability, and the approved placeholder workflow or fallback artifacts. | Identifies major HTML, JSON, and greppable output categories and records one domain observation. | ldapdomaindump artifact path and output-map entry |
| **M07-LO-07** | Operate the prepared BloodHound CE workflow for M07. | Given prevalidated BloodHound CE on Kali and student collector availability. | Starts BloodHound CE with `bloodhound-start`, collects CE-compatible data with `bloodhound-ce-python`, ingests files, and records import confirmation. | BloodHound archive reference and import confirmation |
| **M07-LO-08** | Compare BloodHound collectors at beginner level. | Given bloodhound-ce-python execution, NXC demonstration, and SharpHound demonstration. | Selects bloodhound-ce-python for the core Linux-side workflow, recognizes NXC collection as a convenient demo path, and explains when Windows-side SharpHound may be appropriate. | Collector-selection check |
| **M07-LO-09** | Interpret bounded BloodHound findings without executing attack paths. | Given imported LAB-03 BloodHound data. | Identifies the current user node, one group/computer/local-administrator relationship, and one M08 candidate question without exploitation. | M08 handoff note |
| **M07-LO-10** | Apply evidence, credential-handling, and stop-work controls throughout enumeration. | Given live or fallback enumeration results. | Preserves minimum sufficient evidence, excludes unnecessary secrets, records limitations, and stops on scope or safety concerns. | Evidence record and instructor observation |

## Course and Program Mapping

| Relationship | Mapping |
|---|---|
| Primary course objective | [[../../00-course/course-objectives#CO-08\|CO-08]] — conduct post-compromise Active Directory and host enumeration after authorized initial compromise |
| Reinforced course objectives | [[../../00-course/course-objectives#CO-01\|CO-01]] authorization/safety; [[../../00-course/course-objectives#CO-02\|CO-02]] evidence and reporting; [[../../00-course/course-objectives#CO-06\|CO-06]] AD foundations; [[../../00-course/course-objectives#CO-07\|CO-07]] M06 handoff discipline |
| Required POI activities | `P1-M07-01`; `P1-M07-LAB` |
| Direct laboratory | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 — Play Ground]] |

## Downstream Enablement

M07 directly supports M08 by providing the fact base and artifact set required to plan authorized post-compromise attacks. The expected M08 handoff includes:

- current user, host, domain, and DC context;
- relevant local group, privilege, share, service, or session observations;
- NXC/LDAP domain facts;
- ldapdomaindump artifact path and selected finding;
- BloodHound CE import confirmation;
- current user node;
- one group/computer/local-administrator relationship;
- one bounded M08 candidate question; and
- explicit statement that M07 did not execute the attack path.

M07 also supports M09, M10, M11, M12, and Phase 2 by establishing evidence habits, graph-analysis awareness, relationship interpretation, and post-compromise boundary control.

## Laboratory Relationship

M07 uses LAB-03. The module dependency is expressed as the **assigned isolated LAB-03 network** to avoid hard-coding unresolved network-adapter wording while LAB-03 documentation is pending dedicated revision.

M07 requires:

- bare-metal Kali source system;
- reachable LAB-03 domain controller and DNS service;
- one Windows workstation selected by the instructor, defaulting to `heisenberg` when unspecified;
- a low-privileged domain credential from M06 or instructor fallback;
- NXC, selected Impacket examples, ldapdomaindump, BloodHound CE, and bloodhound-ce-python available or fallback artifacts staged; and
- instructor-controlled NXC BloodHound and SharpHound demonstration paths.

The approved M07 artifact root is:

```text
~/labs/play-ground/m07/
```

## Method Classification Summary

| Method family | Classification | Delivery expectation |
|---|---|---|
| M06 handoff validation | Required core | All students |
| Windows host identity/context enumeration | Required core | All students where shell/fallback supports it |
| Local users, groups, privileges, shares, services, scheduled tasks | Required core at shallow depth | All students interpret selected results |
| Sessions/logged-on-user checks | Required demonstration | Instructor demonstrates; students interpret |
| NXC SMB/LDAP enumeration | Required core | All students |
| Impacket enumeration examples | Optional expansion / reference | Instructor demonstrates; students may try selected commands |
| SPN enumeration-only awareness | Reference only | No ticket request or cracking |
| AD CS identification awareness | Reference only | No exploitation |
| ldapdomaindump | Required core with fallback | All students run or interpret fallback |
| BloodHound CE start/import | Required core | All students |
| bloodhound-ce-python | Required core | All students collect or use fallback |
| NXC BloodHound collection | Required demonstration | Instructor only |
| SharpHound CE | Required demonstration; optional expansion | Instructor demo, optional student try |
| Attack-path execution, credential dumping, lateral movement, persistence | Excluded | M08+ only where authorized |
| PlumHound and PingCastle | Excluded | Not included in M07 `0.9.0` |

## Evidence Standard

A complete M07 evidence package contains:

1. source system and LAB-03 scope statement;
2. M06 handoff context, without secret values;
3. current user, host, domain, and DC context;
4. selected local group, privilege, share, service, or network observation;
5. NXC enumeration summary;
6. ldapdomaindump output directory and selected file categories;
7. BloodHound collection archive or fallback reference;
8. BloodHound CE import confirmation;
9. current user node and one bounded relationship observation;
10. one M08 candidate question; and
11. limitations, failures, and stop-work observations when applicable.

## Completion Criteria

A student is ready to transition to M08 when they can state:

```text
I know who I am, where I am, what domain I am in, what domain data I collected,
what BloodHound imported, what relationship I observed, and what bounded question
should be tested next in M08.
```

They are not ready if they cannot separate local and domain conclusions, cannot identify the evidence behind a claim, expose credential material unnecessarily, or attempt M08 attack execution inside M07.
