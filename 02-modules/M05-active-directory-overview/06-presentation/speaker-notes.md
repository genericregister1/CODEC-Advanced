---
id: PRES-M05-NOTES
title: M05 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [presentation, active-directory, speaker-notes]
module: M05
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 Speaker Notes

## title

**Timing:** 1 minute.

Frame M05 as a short bridge between individual-system exploitation concepts and later domain-focused activity. State that the block establishes a mental model, not administrative or offensive procedures.

Say: “Active Directory helps an organization manage identities and systems centrally. Today we focus on the relationships you will need later.”

Transition: “Start with the problem an organization is trying to solve.”

## why-ad

**Timing:** 3 minutes. **Cumulative:** 4 minutes.

Ask: “What becomes difficult when every computer manages its own users and settings?”

Expected indicators: repeated account work, inconsistent access, difficult account removal, inconsistent settings, and weak organizational visibility.

Explain workgroup as independent local management and domain as centralized identity, grouping, policy, and administration. Do not imply that a domain uses one shared credential.

Security observation: centralization improves governance but concentrates impact.

Transition: “Central information requires systems that store and provide it.”

## ad-environment

**Timing:** 5 minutes. **Cumulative:** 9 minutes.

Identify `hermanos-dc` as the domain controller running AD DS and DNS. Identify `heisenberg` and `capncook` as domain-joined workstations.

Required statements:

- a domain controller runs AD DS;
- it stores and provides directory information and authentication-related services;
- a domain may have multiple DCs;
- directory information is replicated;
- a member system does not become a DC by joining the domain.

Ask: “Is every Windows server in a domain a domain controller?”

Expected answer: no.

Do not open appendix storage detail unless time remains later.

Transition: “The directory primarily stores and relates identities and managed systems.”

## identities-objects

**Timing:** 6 minutes. **Cumulative:** 15 minutes.

Contrast `HEISENBERG\alice` with `LOSPOLLOS\alice`. Emphasize that context identifies the authority managing the account.

Explain user, computer, group, and service identity in one sentence each. Mention that groups normally carry access relationships. Do not expand into schema classes or attributes.

Ask students to classify:

- `LOSPOLLOS\alice`;
- `HEISENBERG\alice`;
- `Finance-Readers`;
- `HEISENBERG$`.

Misconception: a normal domain identity is not automatically a domain or local administrator.

Transition: “Knowing who an identity is does not tell us what it may access.”

## authentication-authorization

**Timing:** 7 minutes. **Cumulative:** 22 minutes.

State the two questions exactly:

- authentication: who are you?
- authorization: what may you do here?

Walk the diagram from Alice to `Finance-Readers` to the ACL and its ACE. Explain permission, ACL, and ACE at awareness depth.

Ask: “Can authentication succeed while access is denied?”

Expected answer: yes; the identity may lack an applicable permission or group membership.

Do not explain DACL/SACL internals, ordering, inheritance mechanics, tokens, SIDs, or named AD rights.

Security observation: excessive permissions can form attack paths later, but the normal purpose is controlled access.

Transition: “Now place the identities and systems inside a small logical structure.”

## logical-hierarchy

**Timing:** 6 minutes. **Cumulative:** 28 minutes.

Use the hierarchy top to bottom:

- forest: complete top-level AD environment and primary introductory security boundary;
- domain: administrative, policy, naming, and replication partition;
- OU: container inside one domain for organization, policy scope, and delegation;
- object: user, computer, group, OU, or another directory entry.

Ask where Alice and `heisenberg` belong. Correct any statement that an OU is a domain or complete security boundary.

Optional one sentence: domains sharing a continuous DNS namespace can form a tree.

Transition: “Clients still need services to find and use this directory environment.”

## supporting-services

**Timing:** 5 minutes. **Cumulative:** 33 minutes.

Give DNS most attention. Explain that AD uses service-location records so clients can locate DCs and other services; one remembered IP address is not the normal model.

Give only one sentence for each remaining entry:

- Kerberos: normal domain authentication model where supported;
- NTLM: legacy/fallback family;
- LDAP: directory read/modify interface;
- SMB: Windows resources and domain shares;
- RDP: graphical remote access;
- WinRM: remote management.

Clarify that RDP and WinRM may use domain identities but are not directory protocols.

Do not provide ports, packet stages, cryptography, commands, or attack methods.

Transition: “Central identity becomes useful when policy and responsibility can also be controlled.”

## policy-delegation-trust

**Timing:** 4 minutes. **Cumulative:** 37 minutes.

Group Policy: centrally applies settings to users and computers, commonly scoped through domains and OUs.

Delegation: use the helpdesk password-reset example. State that limited rights avoid unnecessary Domain Admin membership.

Trust: one domain or forest may accept authentication for identities from another. Repeat: trust does not grant access by itself.

Optional expansion only: one-way/two-way and transitive/non-transitive awareness.

Security observation: policy, delegation, and trust create broad relationships and should follow least privilege.

Transition: “Combine every required relationship into one access request.”

## end-to-end

**Timing:** 5 minutes. **Cumulative:** 42 minutes.

Narrate:

1. `heisenberg` uses DNS to locate `hermanos-dc`.
2. The DC authenticates `LOSPOLLOS\alice`.
3. Alice’s group context includes `Finance-Readers`.
4. Alice requests an SMB resource.
5. The destination evaluates the ACL.
6. An ACE grants the group read access.
7. Access is allowed.

Ask one student to repeat the sequence without using protocol-detail jargon.

Mention that a trust could expand accepted authentication but not replace step 5.

Transition: “The readiness standard is relationship understanding, not acronym or command memorization.”

## readiness

**Timing:** 3 minutes. **Cumulative:** 45 minutes.

Ask M05-KC-01 through M05-KC-04 from [[../04-instructor-checks|M05 instructor checks]]. Use rapid responses and prompt terminology only where the relationship is sound.

Required final corrections:

- local versus domain identity;
- DC versus domain member;
- authentication versus authorization;
- OU versus domain;
- DNS service location;
- trust versus granted access.

State that M06 begins operational initial-access conditions and that M05 did not authorize or teach those procedures.

Do not use appendix slides during normal delivery.

## appendix-physical-reference

**Timing:** Optional; outside normal core.

Use only if a student asks where directory or policy information is stored and the core is complete.

Explain:

- `Ntds.dit` is the main AD DS database file;
- `SYSVOL` contains replicated Group Policy files and scripts;
- a GPO has directory information and associated files;
- these names are recognition-level, not administrative knowledge.

Do not discuss transaction logs, repair, recovery, replication troubleshooting, or database extraction.

## appendix-trust-acl-reference

**Timing:** Optional; outside normal core.

Use only to resolve a specific question after the readiness check.

Trust:

- direction describes which side trusts which identity authority;
- one-way/two-way describes directionality;
- transitive/non-transitive describes whether the relationship extends.

ACL:

- an ACL contains ACEs;
- detailed DACL/SACL processing and named high-impact rights belong in M07.

End with: “Accepted authentication is still followed by destination authorization.”
