---
id: M05-OVERVIEW
title: M05 — Active Directory Overview
type: module-overview
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-04
tags: [active-directory, identity, authentication, authorization, domains, domain-controllers]
module: M05
phase: phase-1
capability_area: active-directory
optional: false
duration_minutes: 45
concept_minutes: 45
demonstration_practice_minutes: 0
delivery_segments_minutes: [4, 5, 6, 7, 6, 5, 4, 5, 3]
primary_course_objective: CO-06
reinforced_course_objectives: []
course_objectives: [CO-06]
poi_activities: [P1-M05-01]
labs: []
prerequisites: [M00, M01, M02, M03, M04]
enables: [M06, M07, M08, M09, M10, M11, M12, P2-OPS]
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
---

# M05 — Active Directory Overview

## Purpose

M05 provides the minimum coherent Active Directory mental model required for the later Windows and domain-focused modules. It explains why organizations centralize identity and policy, how domain controllers and domain-member systems relate, how directory objects are organized, and how authentication, group membership, authorization, and permissions contribute to resource access.

The module is intentionally short and theory-focused. Students learn relationships and terminology through diagrams, comparisons, worked examples, and oral checks. They do not administer, enumerate, attack, or otherwise operate an Active Directory environment during M05.

## Operational Relevance

Later course activity uses domain accounts, domain-joined systems, DNS, Windows services, groups, directory relationships, permissions, and authentication material. Students need a basic model of normal enterprise operation before they can interpret those later workflows responsibly.

The recurring operating model is:

```text
Find domain services → Authenticate an identity → Establish identity and group context
→ Request a resource → Evaluate permissions → Allow or deny
```

## Scope

### Required core

- Explain the operational problem solved by centralized identity and management.
- Distinguish a Windows workgroup from a domain.
- Distinguish local accounts from domain accounts.
- Explain the purpose of Active Directory Domain Services and a domain controller.
- Recognize domain-joined workstations and member servers as consumers of domain services.
- Recognize users, computers, groups, service identities, and organizational units as essential directory objects or containers.
- Distinguish authentication from authorization.
- Explain group-based access and the introductory purpose of permissions, access control lists, and access control entries.
- Explain the forest, domain, organizational-unit, and object hierarchy.
- Recognize Group Policy and delegated administration as centralized management mechanisms.
- Explain why DNS is essential to Active Directory.
- Recognize the general purpose of Kerberos, NTLM, LDAP, SMB, RDP, and WinRM in later domain activity.
- Recognize that trust relationships exist and may support authentication across domain or forest boundaries without granting access by themselves.
- Apply the complete mental model to a simplified `lospollos.local` access example.

### Optional expansion

- Trust direction, one-way/two-way relationships, and transitivity.
- Additional replication detail.
- The names and general purposes of `Ntds.dit` and `SYSVOL`.
- The Group Policy directory-information and `SYSVOL` file relationship.
- A more detailed helpdesk delegation example.
- Domain-tree awareness.

### Reference only

- Schema and attributes.
- Global Catalog, directory partitions, naming contexts, and distinguished names.
- FSMO roles, sites, subnets, and replication topology.
- Transaction logs and supporting database files.
- Managed service accounts, default administrative groups, and identity lifecycle.
- Password, lockout, logging, and auditing policy detail.
- Security descriptors, DACL/SACL distinctions, ownership, inheritance mechanics, SIDs, and access tokens.

### Explicit exclusions

- AD DS installation, promotion, configuration, or administration.
- Account, group, organizational-unit, Group Policy, trust, or permission configuration.
- Live demonstrations, commands, packet analysis, port memorization, or protocol internals.
- PowerShell administration, LDAP query syntax, or command-line enumeration.
- Kerberos ticket flows, NTLM challenge-response mechanics, or cryptographic detail.
- Named high-impact directory rights such as `GenericAll`, `GenericWrite`, `WriteDACL`, or `WriteOwner`.
- BloodHound, attack-path collection, credential attacks, lateral movement, privilege escalation, persistence, or domain compromise.
- A dedicated M05 laboratory, submitted evidence, or practical assessment.

## Authoritative Duration

**45 net instructional minutes** under `P1-M05-01`:

| Time | Segment | Intended outcome |
|---:|---|---|
| 0–4 min | Why Active Directory exists | Explain the limitations of independently managed systems and the purpose of centralized identity |
| 4–9 min | Physical environment | Identify AD DS, a domain controller, replicated directory information, and domain-member systems |
| 9–15 min | Identities and objects | Distinguish local/domain identities and recognize users, computers, groups, and service identities |
| 15–22 min | Authentication and authorization | Explain group-based access, permissions, ACLs, and ACEs at introductory depth |
| 22–28 min | Logical hierarchy | Explain forest → domain → OU/container → object |
| 28–33 min | Supporting services | Explain DNS dependency and recognize Kerberos, NTLM, LDAP, SMB, RDP, and WinRM |
| 33–37 min | Policy, delegation, and trust | Recognize Group Policy, least-privilege delegation, and trust relationships |
| 37–42 min | End-to-end example | Narrate the `lospollos.local` access sequence |
| 42–45 min | Recap and readiness | Answer four oral checks without commands or formal-definition memorization |

The separate POI AD-foundation check after M05 may reinforce terminology but does not increase the M05 allocation.

## Prerequisites and Handoff

Students require the M00–M04 foundation in authorization, systems, services, networking, DNS, accounts, permissions, Windows-oriented services, evidence, and basic privilege terminology.

M01 remains part of the protected course sequence but is not a content dependency while its module source remains at scaffold maturity. M05 must remain understandable without relying on unfinished M01 detail.

M04 provides the immediate transition: compromise of one host or account is not the same as understanding or controlling a centrally managed domain environment.

## Module Learning Objectives

| ID | Objective | Condition | Standard | Primary observation |
|---|---|---|---|---|
| **M05-LO-01** | Explain why organizations use Active Directory and distinguish local identity from centralized domain identity. | Given introductory course material, a workgroup-versus-domain diagram, and a simplified organization example. | Explains why identities, computers, groups, and policy are centralized; distinguishes local and domain accounts; and describes the practical difference between a workgroup and a domain. | `M05-KC-01`, `M05-KC-02` |
| **M05-LO-02** | Identify the principal physical and logical components of an Active Directory environment. | Given a simplified `lospollos.local` environment diagram and hierarchy diagram. | Identifies the domain controller, domain-member systems, forest, domain, OU, and essential object types, and accurately explains their basic relationships. | `M05-KC-02`, `M05-KC-04` |
| **M05-LO-03** | Explain how identity, authentication, group membership, authorization, and permissions support access to domain resources. | Given a worked user, group, and shared-resource scenario. | Distinguishes authentication from authorization; explains how group membership contributes to access decisions; and explains at introductory depth how an ACL and its ACEs represent permissions. | `M05-KC-03` |
| **M05-LO-04** | Recognize the supporting services and relationships that make an Active Directory environment function. | Given a simplified end-to-end access sequence and protocol-relationship diagram. | Explains why DNS is essential; identifies the basic purpose of Kerberos, NTLM, LDAP, SMB, RDP, and WinRM; explains that trust may support cross-boundary authentication without independently granting access; and identifies operational topics deferred to later modules. | `M05-KC-04` |

## Course and Program Mapping

| Relationship             | Mapping                                                                                                            |
| ------------------------ | ------------------------------------------------------------------------------------------------------------------ |
| Primary course objective | [[../../00-course/course-objectives#CO-06 — Active Directory Fundamentals\|CO-06 — Active Directory Fundamentals]] |
| Required POI activity    | `P1-M05-01` / `P1-D03-B05`                                                                                         |
| Environment              | Classroom diagrams, discussion, and worked examples                                                                |
| Dedicated laboratory     | None                                                                                                               |
| Immediate check          | Four M05 oral and immediate-feedback checks                                                                        |
| Later reinforcement      | LAB-03 during M06–M11; LAB-04 during M12; Phase 2 integrated activity                                              |

## Downstream Enablement

M05 prepares students to:

- interpret domain identities, DNS, SMB, RDP, WinRM, authentication, and authorization during M06;
- recognize users, groups, computers, OUs, LDAP relationships, and permissions during M07;
- understand service identities, Kerberos/NTLM context, and group relationships during M08;
- understand domain-controller and replicated-directory significance during M09;
- interpret later Windows and Active Directory architecture during M10 and M11;
- independently recognize the same relationships during M12 and Phase 2.

M05 does not pre-teach the operational workflows owned by those modules.

## Completion and Readiness Criteria

M05 uses formative oral or immediate-feedback checks. It is not a numerical examination and does not create a standalone practical gate.

A student is ready to proceed when they can, in their own words:

- explain why an organization uses centralized identity;
- distinguish a local account from a domain account;
- identify a domain controller and domain-member system;
- explain forest, domain, OU, and object relationships;
- distinguish authentication from authorization;
- explain group-based access and introductory ACL purpose;
- explain why DNS matters to Active Directory;
- recognize the role of the supporting protocols and trusts without overstating their depth of knowledge.

## Student Navigation

- [[02-modules/M05-active-directory-overview/02-student-notes|M05 student notes]]
- Use the M05 presentation package supplied for the cohort.
- No M05 lab, command sequence, or submitted evidence is required.
- Later modules will provide the operational Active Directory workflows.
