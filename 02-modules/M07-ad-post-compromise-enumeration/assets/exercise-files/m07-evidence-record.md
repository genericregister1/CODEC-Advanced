---
id: M07-ASSET-EVIDENCE-RECORD
title: M07 Evidence Record
type: exercise-file
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-29
tags: [m07, evidence, post-compromise, enumeration]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 Evidence Record

Use this record during M07. Keep evidence concise, attributable, and free of unnecessary secrets.

## 1. Scope and Source

| Field | Entry |
|---|---|
| Date/time |  |
| Student/source system |  |
| Assigned lab | LAB-03 |
| Assigned network |  |
| Instructor-selected Windows host |  |
| Evidence folder | `~/labs/play-ground/m07/` |

## 2. M06 Handoff Context

| Field | Entry |
|---|---|
| Credential or shell context |  |
| Account context without secret value |  |
| Target or host from M06 |  |
| Limitation or fallback used |  |

Do not record plaintext passwords, hashes, or private command-pack values.

## 3. Host Enumeration

| Question | Evidence reference | Interpretation |
|---|---|---|
| Current user |  |  |
| Hostname |  |  |
| Domain / logon server |  |  |
| Local groups / administrators |  |  |
| Privilege or token observation |  |  |
| Network context |  |  |
| Share / mapped drive observation |  |  |
| Service / scheduled-task observation |  |  |
| Limitation or access denied |  |  |

## 4. NXC / Domain Enumeration

| Question | Evidence reference | Interpretation |
|---|---|---|
| Credential validation result |  |  |
| DC context |  |  |
| Users observed |  |  |
| Groups observed |  |  |
| Computers observed |  |  |
| Shares observed |  |  |
| Password-policy observation |  |  |
| SID or domain identifier observation |  |  |
| Optional Impacket note |  |  |

## 5. ldapdomaindump

| Field | Entry |
|---|---|
| Live collection or fallback |  |
| Output directory |  |
| Files observed |  |
| One user/group/computer/policy observation |  |
| Limitation or failure |  |

## 6. BloodHound CE

| Field | Entry |
|---|---|
| BloodHound CE start state |  |
| Collector used | bloodhound-ce-python |
| Collection archive / JSON path |  |
| Import confirmation |  |
| Current user node |  |
| Relationship observed |  |
| Limitation or fallback |  |

## 7. M08 Candidate Question

Write one bounded question for M08. Do not write an instruction to exploit the path in M07.

```text
Does the observed relationship support an approved M08 post-compromise attack path?
```

Student question:

```text

```

## 8. Actions Intentionally Not Performed in M07

- [ ] Ticket requesting
- [ ] Ticket cracking
- [ ] Credential dumping
- [ ] Privilege escalation
- [ ] Lateral movement
- [ ] Persistence
- [ ] Domain compromise
- [ ] Attack-path execution

## 9. Final Check

- [ ] Evidence has source, target, command/output reference, and interpretation.
- [ ] No unnecessary credential material is included.
- [ ] Fallback outputs are labeled as fallback.
- [ ] Limitations are documented.
- [ ] M08 handoff note is complete.
