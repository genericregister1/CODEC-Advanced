---
id: M12-STUDENT
title: M12 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-09-23
tags: [final-practical, active-directory, evidence, lab-04]
module: M12
phase: phase-1-final-practical
labs: [LAB-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---
# M12 Student Notes

## Module Overview

M12 is the Phase 1 final practical. You will work independently in LAB-04 from a no-credential start. This is not a lecture module and not a flag hunt. Your task is to apply the Phase 1 workflow, collect useful evidence, explain your decisions, and produce a concise practical report.

> [!important] Proof model
> M12 does not use flags. Proof is based on your notes, selected command output, screenshots where appropriate, access-level evidence, attack-path narrative, and final practical mini-report.

## Practical Objective

Your objective is to:

1. enumerate the assigned LAB-04 environment;
2. gain an initial foothold on the domain where possible;
3. identify viable and non-viable attack paths;
4. achieve assigned proof objectives where possible;
5. collect evidence as you work;
6. explain practical impact at a concise level;
7. attempt domain-controller or domain-level compromise when the evidence supports it; and
8. stop inside the approved scope.

Domain compromise is desirable, but your methodology, evidence, reasoning, safety, and report matter. A defensible partial path with clear evidence and good stop-condition discipline is better than uncontrolled activity.

## Starting Conditions

| Item | Condition |
|---|---|
| Source system | Same approved bare-metal Kali system used during Phase 1 |
| Target environment | Assigned LAB-04 host-only lab network |
| Starting credentials | None provided |
| Target IPs | Not provided; discover them inside the approved scope |
| Internet | Target lab systems are isolated; Kali may retain its normal separate Internet access for notes and public documentation |
| Student references | Course notes, personal notes, approved quick references, public documentation, and instructor-provided materials |
| Prohibited references | Generative AI, autonomous offensive agents, AI-driven exploitation, or code-generation tools |

> [!warning] Scope boundary
> Do not test public systems, instructor systems, student systems, shared classroom services, or platform infrastructure unless the instructor explicitly designates them as part of M12 scope.

## Allowed Methods

You may use the methods and reasoning models taught during Phase 1:

- M00 source-system discipline, evidence, notes, Linux/networking revisit, and stop-work rules;
- M02 file handling and transfer discipline;
- M03 host discovery, scanning, enumeration, and interpretation;
- M04 controlled exploitation decision-making and validation;
- M05 Active Directory fundamentals;
- M06 initial Active Directory attack-vector reasoning;
- M07 post-compromise enumeration;
- M08 credential use, privilege abuse, lateral movement, and attack-path execution within scope;
- M09 domain-compromise reasoning and sensitive evidence handling;
- M10 additional Active Directory attack reasoning, including AD CS only where the lab evidence actually supports it; and
- M11 reachability, persistence-awareness boundaries, cleanup, and final-state control.

Some methods may not produce useful results in LAB-04. Your job is to determine that through scoped enumeration and evidence.

## Excluded Actions

You may not perform:

- real-world or public targeting;
- denial of service;
- destructive actions;
- stealth, evasion, obfuscation, or bypass activity;
- uncontrolled password spraying or guessing;
- persistence creation unless explicitly assigned;
- credential dumping outside assigned LAB-04 scope;
- data exfiltration beyond proof and evidence needs;
- attacks against instructor, student, classroom, or platform infrastructure;
- actions that intentionally break LAB-04 for others; or
- pivoting beyond approved LAB-04 targets.

> [!danger] Stop immediately
> Stop and contact an instructor if you see unexpected external connectivity, real credentials, non-exercise data, PII, unstable target behavior, uncertain scope, or a cadre stop-work instruction.

## Recommended Workflow

```text
Scope → Workspace → Discover → Enumerate → Hypothesize → Validate → Progress → Prove → Report → Stop
```

Use this as a thinking model, not a fixed checklist. Repeat enumeration and hypothesis steps as new evidence appears.

### 1. Scope and workspace

Create an organized workspace before technical work. Keep raw outputs separate from notes and screenshots. Use filenames that identify date/time, source, target, tool, and purpose.

### 2. Discovery and enumeration

Discover responsive systems and services only inside the assigned LAB-04 scope. Record enough output to prove what you found and how you interpreted it. Do not assume that a service, account, or vulnerability is useful until you validate it.

### 3. Initial access

When you identify an initial-access opportunity, document:

- what evidence led you there;
- what material you obtained or validated;
- how you protected sensitive material; and
- what access level it actually proves.

### 4. Post-access enumeration

After any foothold or valid credential, enumerate deliberately. Identify host role, account context, local versus domain identity, group membership, reachable services, shares, scheduled tasks, service accounts, AD relationships, and likely dead ends.

### 5. Attack-path reasoning

For each major path, record:

| Path | Evidence supporting it | Test performed | Result | Decision |
|---|---|---|---|---|
|  |  |  |  | pursue / pause / discard |

A failed or discarded path can be good evidence when you explain why it was tested and why you moved on.

### 6. Highest proof

Your final proof should show the highest access level you achieved with minimum sufficient evidence. Do not dump, screenshot, or paste more sensitive material than required. Redact reusable secrets in the report where possible while keeping instructor-verifiable proof references.

### 7. Report and final state

Stop technical work when instructed and complete the report. Include cleanup, reset, or final-state notes even if you did not reach domain compromise.

## Evidence Expectations

Collect evidence for:

- scope acknowledgement;
- discovered host/service inventory;
- initial access or attempted initial access;
- validated identities and access levels;
- domain and host enumeration findings;
- attack-path decisions;
- proof of highest access achieved;
- important failures or blockers;
- sensitive-material handling; and
- cleanup or stop-condition state.

Evidence can be command output, concise screenshots, short notes, tool output references, and explanation. Keep it minimal and useful.

> [!tip] Evidence interpretation
> A tool message is not automatically proof. Explain what the output shows, what it does not show, and what decision you made because of it.

## Minimal Report

Use [[04-assessments/phase-1-final-practical/student-report-template|M12 student report template]]. Keep the report practical. Focus on:

- what you found;
- how you got there;
- what evidence proves it;
- what the highest-value result was;
- where you stopped; and
- what you would do next if authorized.

Do not write a full professional assessment report. Do not add detailed remediation unless the instructor asks for it.

## Help and Escalation

Ask for help when blocked. Good help requests include:

```text
Objective:
Current evidence:
What I tried:
Result:
Working hypothesis:
Specific question:
```

Instructors may clarify scope, ask diagnostic questions, point you to a prior module, point you to an area to check, or provide stronger recovery help if needed. Material assistance may be recorded qualitatively, but help is part of safe course delivery.

## Self-Check

Before submission, confirm:

- [ ] I stayed inside LAB-04 scope.
- [ ] I recorded how I discovered targets instead of relying on provided IPs.
- [ ] I distinguished valid authentication from administrative access.
- [ ] I recorded at least one attack-path decision with evidence.
- [ ] I identified my highest access level and proof.
- [ ] I did not include unnecessary secrets in my report.
- [ ] I documented blockers, assumptions, and next steps.
- [ ] I documented cleanup, reset, or stop condition.
