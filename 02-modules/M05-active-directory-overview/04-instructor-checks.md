---
id: M05-CHECKS
title: M05 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [active-directory, formative-checks, readiness]
module: M05
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 Instructor Checks

## Assessment Character

M05 uses formative oral or immediate-feedback checks. It has no command execution, practical observation, submitted evidence, numerical score, or standalone pass/fail gate.

Accept technically accurate plain-language explanations. Prompt terminology where the relationship is correct. Remediate misconceptions that would block M06.

## Observation Scale

| Rating | Interpretation |
|---|---|
| Explained independently | Student explains the required relationship accurately without material prompting |
| Explained with prompting | Student understands the relationship after a terminology or example prompt |
| Needs clarification | Student gives an incomplete answer or retains a material misconception |
| Not observed | The check was not completed |

## Immediate-Feedback Questions

| ID | Objective | Question | Expected indicators | Remediation trigger |
|---|---|---|---|---|
| **M05-KC-01** | M05-LO-01 | Why would an organization use a domain instead of managing every computer independently? | Centralized identities; groups or access assignment; policy; consistent administration; lifecycle management across many systems | Student describes only “one password,” “one server,” or convenience without centralized identity/management purpose |
| **M05-KC-02** | M05-LO-01, M05-LO-02 | What is the difference between a local account and a domain account, and what does a domain controller do? | Local identity belongs to one system; domain identity is centrally managed; DC runs AD DS and provides domain services; member systems use the domain without becoming DCs | Student treats identical usernames as the same identity, says accounts are copied to all PCs, or treats every domain system as a DC |
| **M05-KC-03** | M05-LO-03 | A user enters valid credentials but cannot open a shared folder. How can authentication succeed while access is denied? | Authentication validates identity; authorization is separate; group membership and resource permissions matter; ACL contains ACEs representing access rules | Student says correct credentials automatically grant access or administrative privilege |
| **M05-KC-04** | M05-LO-02, M05-LO-04 | How do DNS, domain controllers, groups, policy, and trusts support an AD environment? | DNS locates services; DCs provide AD DS and authentication; groups support access assignment; policy centralizes configuration; trust may permit cross-boundary authentication but does not grant access by itself | Student treats DNS as optional, trust as an access grant, an OU as a domain, or policy as local-only configuration |

## Focused Follow-Up Prompts

Use only when needed:

### For M05-KC-01

- “What happens when a user leaves the organization?”
- “How would you apply one security setting to many workstations?”
- “Why are groups easier to manage than separate permissions for every user?”

### For M05-KC-02

Display:

```text
HEISENBERG\alice
LOSPOLLOS\alice
```

Ask which authority manages each identity and whether `heisenberg` must be a DC to use the domain.

### For M05-KC-03

Reconstruct:

```text
Alice → Finance-Readers → ACL ACE → Finance Share
```

Ask which step proves identity and which step grants access.

### For M05-KC-04

Redraw:

```text
Client → DNS → DC → identity/groups → destination ACL
```

Then ask where policy and an optional trust relationship fit.

## Misconception Escalation

A student requires focused remediation before M06 when they continue to assert any of the following after one correction:

- domain account equals domain administrator;
- successful authentication guarantees access;
- every domain-member system is a DC;
- OU and domain are equivalent;
- trust grants access independently of permissions;
- DNS is irrelevant if a DC address is known;
- ACL is only an offensive or exploitation term.

Use the POI AD-foundation check immediately after M05 for this remediation where practical.

## Readiness Decision

- [ ] Student explains why centralized domain identity is used.
- [ ] Student distinguishes local and domain identity.
- [ ] Student identifies a DC and domain-member system.
- [ ] Student explains forest, domain, OU, and object relationships.
- [ ] Student distinguishes authentication from authorization.
- [ ] Student explains group-based access and introductory ACL/ACE purpose.
- [ ] Student explains why DNS is important to AD.
- [ ] Student recognizes supporting protocol and trust roles without overstating depth.
- [ ] Material remediation is complete or recorded.

## Objective Traceability

| Objective | Primary checks | Later practical reinforcement |
|---|---|---|
| M05-LO-01 | M05-KC-01, M05-KC-02 | LAB-03 and LAB-04 identity recognition |
| M05-LO-02 | M05-KC-02, M05-KC-04 | LAB-03/LAB-04 domain and host relationships |
| M05-LO-03 | M05-KC-03 | Later group, permission, access, and attack-path interpretation |
| M05-LO-04 | M05-KC-04 | M06–M12 protocol/service and domain relationship recognition |
