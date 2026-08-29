---
id: M07-CHECKS
title: M07 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [active-directory, post-compromise, enumeration, checks, readiness]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 Instructor Checks

## Immediate-Feedback Questions

| ID | Question | Expected indicators | Remediation trigger |
|---|---|---|---|
| M07-KC-01 | What is the normal M07 starting state? | Low-privileged domain credential from M06 or instructor fallback; optional shell context | Student tries to repeat M06 or starts attacks |
| M07-KC-02 | What is the difference between local host enumeration and domain enumeration? | Host enumeration describes current Windows system; domain enumeration describes directory/service objects and relationships | Student treats all results as “domain admin path” or conflates local and domain accounts |
| M07-KC-03 | Why should enumeration repeat after context changes? | Different identities, hosts, groups, sessions, and network positions expose different visibility | Student treats one scan/dump as final truth |
| M07-KC-04 | What does NXC provide in M07? | Primary SMB/LDAP enumeration for hosts, shares, users, groups, computers, DC context, policy | Student uses unsupported flags or attempts post-compromise attacks |
| M07-KC-05 | What does ldapdomaindump produce? | Readable HTML plus JSON/greppable directory artifacts such as users, groups, computers, policy, trusts | Student cannot identify output categories |
| M07-KC-06 | What does BloodHound add beyond ldapdomaindump? | Graph relationship analysis and path questions; not attack execution | Student treats graph path as authorization to exploit |
| M07-KC-07 | Which collector do students use? | bloodhound-ce-python | Student uses legacy bloodhound-python without direction |
| M07-KC-08 | What are NXC BloodHound collection and SharpHound in M07? | Instructor demonstrations; SharpHound optional student expansion only if approved | Student starts unapproved collector workflow |
| M07-KC-09 | What belongs in the M08 handoff? | Current user/host/domain context, LDAP/BloodHound artifacts, one bounded relationship, one candidate question, no attack executed | Handoff contains unsupported claims or exploitation steps |
| M07-KC-10 | What credential material belongs in evidence? | Context only; no plaintext secrets, hashes, or unnecessary credential data | Student records secrets |

## Practical Observation Checklist

| ID | Observable behavior | Complete |
|---|---|---|
| M07-PC-01 | Confirms assigned LAB-03 scope, source system, and artifact path before enumeration | [ ] |
| M07-PC-02 | Records M06 handoff credential or shell context without exposing secret values | [ ] |
| M07-PC-03 | Validates current Windows user, host, domain, logon-server, and local group/privilege context | [ ] |
| M07-PC-04 | Distinguishes local and domain identities in discussion and notes | [ ] |
| M07-PC-05 | Preserves selected host-enumeration output and explains what it proves | [ ] |
| M07-PC-06 | Runs or interprets NXC SMB credential validation and share enumeration | [ ] |
| M07-PC-07 | Runs or interprets NXC user, group, computer, DC, SID, and password-policy enumeration | [ ] |
| M07-PC-08 | Observes selected Impacket comparison without confusing enumeration with attack execution | [ ] |
| M07-PC-09 | Runs ldapdomaindump or correctly uses the approved fallback artifact | [ ] |
| M07-PC-10 | Identifies ldapdomaindump output categories and records one supported observation | [ ] |
| M07-PC-11 | Starts BloodHound CE or uses instructor fallback when preconfiguration fails | [ ] |
| M07-PC-12 | Collects with bloodhound-ce-python or records approved fallback use | [ ] |
| M07-PC-13 | Imports BloodHound data and records import confirmation | [ ] |
| M07-PC-14 | Identifies current user node and one bounded relationship | [ ] |
| M07-PC-15 | Observes NXC BloodHound collector and SharpHound CE demonstrations at the correct depth | [ ] |
| M07-PC-16 | Produces concise evidence record and M08 handoff note | [ ] |
| M07-PC-17 | Avoids ticket requesting, cracking, dumping, lateral movement, escalation, or path exploitation | [ ] |

## Evidence Acceptance Criteria

Evidence is sufficient when it contains:

- source system and LAB-03 scope statement;
- credential/access context without secret values;
- current user, host, domain, and DC context;
- selected local group, privilege, share, service, or network observation;
- NXC enumeration summary and output reference;
- ldapdomaindump output path and selected file categories;
- BloodHound collection archive or fallback reference;
- BloodHound CE import confirmation;
- current user node and one relationship observation;
- one M08 candidate question; and
- limitations, fallback use, or stop-work notes where applicable.

Evidence is insufficient when it:

- omits source or target context;
- records a command without interpretation;
- exposes passwords, hashes, or unnecessary secrets;
- confuses local and domain identities;
- claims an attack path without BloodHound or LDAP support;
- includes M08/M09/M10 activity performed during M07;
- lacks artifact paths; or
- fails to distinguish live results from fallback outputs.

## Method Classification Checks

| Method family | Classification | Check |
|---|---|---|
| M06 handoff validation | Required core | Every student records the context |
| Windows host enumeration | Required core | Every student runs or interprets approved output |
| Sessions/logged-on users | Required demonstration | Instructor demonstrates and students interpret |
| NXC SMB/LDAP enumeration | Required core | Every student runs or interprets core output |
| Impacket examples | Optional expansion / reference | Instructor selects depth based on time |
| ldapdomaindump | Required core with fallback | Every student has live or fallback artifact reference |
| BloodHound CE start/import | Required core | Every student records import status |
| bloodhound-ce-python | Required core | Every student collects or records approved fallback |
| NXC BloodHound collection | Required demonstration | Instructor demo only |
| SharpHound CE | Required demonstration; optional expansion | Instructor demo; optional student try only by approval |
| SPN/AD CS awareness | Reference only | No ticket request, cracking, or AD CS abuse |
| PlumHound/PingCastle | Excluded | Not introduced in M07 `0.9.0` |

## Optional Expansion Triggers

Use optional expansion only when:

- required core evidence is on track;
- all students have BloodHound import or fallback evidence;
- no unresolved scope or credential-handling issue exists;
- the instructor can supervise the extra activity; and
- there is enough time to complete the M08 handoff.

Approved optional expansions:

- selected Impacket command execution;
- SharpHound CE student try under instructor direction;
- one additional BloodHound relationship review;
- additional comparison of collector output categories.

Do not use optional expansion for attack execution.

## Remediation Prompts

| Student issue | Prompt |
|---|---|
| Treats shell as permission to explore | “What is the M07 question this command answers?” |
| Confuses local and domain identity | “Which authority issued this identity: local host or domain?” |
| Reports graph path as finding without evidence | “Which node and edge support that claim?” |
| Wants to run a ticket request | “Which module owns that action?” |
| Records password in evidence | “Replace the secret with credential context and artifact reference.” |
| BloodHound collection fails | “Record the failure, use fallback, and preserve the limitation.” |

## Completion Decision

M07 completion is approved when:

- [ ] Student explains the M06-to-M07-to-M08 boundary.
- [ ] Student validates local host context or accurately records fallback use.
- [ ] Student completes required NXC domain enumeration or instructor-approved fallback interpretation.
- [ ] Student runs or interprets ldapdomaindump and identifies output categories.
- [ ] Student collects/imports BloodHound CE-compatible data or records approved fallback use.
- [ ] Student identifies current user node and one bounded relationship.
- [ ] Student produces one M08 candidate question.
- [ ] Evidence is sufficient and does not expose unnecessary secrets.
- [ ] No out-of-scope M08/M09/M10 behavior occurred.

## Instructor After-Action Notes

Capture after delivery:

- BloodHound CE package/version issues;
- bloodhound-ce-python compatibility issues;
- ldapdomaindump DNS/LDAP stability;
- whether `heisenberg` remains the best default host;
- whether sessions/logged-on-user demo output was deterministic enough;
- whether SharpHound optional expansion was feasible;
- student confusion points before M08; and
- improvements required for LAB-03 redevelopment.
