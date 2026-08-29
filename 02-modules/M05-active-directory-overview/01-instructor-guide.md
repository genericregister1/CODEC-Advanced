---
id: M05-INSTRUCTOR
title: M05 Instructor Guide
type: instructor-guide
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [active-directory, instructor-delivery, identity, authorization, classroom]
module: M05
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 Instructor Guide

## Delivery Intent

M05 is a 45-minute conceptual bridge. Its success is measured by whether students can explain a small set of relationships before M06 begins, not by the number of Active Directory terms presented.

Start with the organizational problem, establish the identity-and-access model, then attach a limited vocabulary to that model. Normal administration comes before security implications. Avoid turning the block into Windows Server administration, protocol theory, or an attack-path catalogue.

> [!abstract] Core teaching model
> `Identity → Authentication → Group context → Authorization → Resource access`
>
> DNS helps the client locate domain services. A domain controller authenticates domain identities and supplies identity information. The destination system or resource evaluates permissions.

## Authoritative Constraints

- **Duration:** 45 net instructional minutes.
- **POI activity:** `P1-M05-01` / `P1-D03-B05`.
- **Environment:** Classroom.
- **Live demonstration:** None.
- **Student execution:** None.
- **Dedicated laboratory:** None.
- **Submitted evidence:** None.
- **Assessment:** Four formative oral or immediate-feedback checks.
- **Core slide count:** Ten.
- **Appendix slides:** Two, optional only.

The separate 15-minute AD-foundation check after M05 is controlled by the POI. Do not plan the required M05 core around receiving that additional time.

## Instructor Preparation

Before delivery:

1. Review [[02-modules/M05-active-directory-overview/00-module-overview#Module Learning Objectives|the four learning objectives]].
2. Review the student notes and all presentation speaker notes.
3. Rehearse the ten-slide core flow within 42 minutes, preserving three minutes for readiness checks.
4. Confirm that the five local SVG diagrams render in Obsidian and the Reveal.js build.
5. Review the student-safe LAB-03 host roles without disclosing credentials, vulnerabilities, attack paths, or solution sequencing.
6. Prepare the local-account/domain-account comparison.
7. Prepare the `Finance-Readers` group-access example.
8. Prepare the limited helpdesk-delegation example.
9. Be ready to correct authentication/authorization and OU/domain misconceptions immediately.
10. Keep appendix content hidden unless an optional-expansion trigger is met.

No VM, network, credentials, target state, snapshots, tooling, or Internet access are required.

## Required Visuals

| Visual | Purpose | Used in |
|---|---|---|
| `workgroup-vs-domain.svg` | Establish the operational problem AD solves | Opening |
| `lospollos-ad-environment.svg` | Provide one reusable environment model | Physical environment and objects |
| `ad-logical-hierarchy.svg` | Prevent forest/domain/OU/object confusion | Logical hierarchy |
| `authentication-authorization-acl.svg` | Show group-based access and ACL/ACE purpose | Identity-based access |
| `end-to-end-domain-access.svg` | Integrate DNS, authentication, groups, and permissions | Final example |

## Method Classification

### Required core

Every student receives:

- why AD exists;
- workgroup versus domain;
- local versus domain identity;
- AD DS, domain controllers, and domain-member systems;
- users, computers, groups, and service identities;
- authentication versus authorization;
- group-based access, permissions, ACL, and ACE awareness;
- forest, domain, OU, and object hierarchy;
- Group Policy and delegation awareness;
- DNS dependency;
- one-sentence awareness of Kerberos, NTLM, LDAP, SMB, RDP, and WinRM;
- trust awareness;
- least privilege and restrained security implications;
- the complete `lospollos.local` access example.

### Required demonstration

None. Diagrams and worked examples are instructional explanations, not live demonstrations.

### Optional expansion

Use only when the class is on time and the expansion resolves a demonstrated student question:

- trust direction and transitivity;
- `Ntds.dit` and `SYSVOL` names;
- extra replication context;
- domain-tree awareness;
- a more detailed helpdesk delegation example;
- the directory and file portions of a Group Policy Object.

### Reference only

Schema, Global Catalog, FSMO roles, sites, subnets, replication topology, directory partitions, distinguished names, database-support files, managed service accounts, password policy, logging, DACL/SACL internals, security descriptors, SIDs, and access tokens.

### Excluded

Commands, administration, packet and port detail, protocol flows, named high-impact AD rights, PowerShell, LDAP syntax, BloodHound, credential attacks, enumeration workflows, lateral movement, privilege escalation, persistence, and domain compromise.

## Time-Boxed Delivery Flow

| Time | Segment | Method | Instructor action | Expected student activity |
|---:|---|---|---|---|
| 0–4 | Why AD exists | Diagram and guided discussion | Contrast three independently managed workstations with one centrally managed domain | Name management problems created by separate accounts and policy |
| 4–9 | Physical environment | Diagram and explanation | Introduce AD DS, `hermanos-dc`, domain-member systems, and replicated directory awareness | Identify which system provides domain services and which consume them |
| 9–15 | Identities and objects | Comparison and classification | Contrast local/domain identity; introduce user, computer, group, and service identity | Classify sample identity names and object roles |
| 15–22 | Authentication and authorization | Worked example | Walk through `Finance-Readers`, permissions, ACL, and ACE awareness | Explain why valid credentials do not guarantee resource access |
| 22–28 | Logical hierarchy | Hierarchy diagram | Explain forest → domain → OU/container → object and Group Policy/delegation use of OUs | Place sample objects at the correct level |
| 28–33 | Supporting services | Relationship table | Explain DNS first, then one-sentence purposes of Kerberos, NTLM, LDAP, SMB, RDP, and WinRM | Match a service/protocol to its general role |
| 33–37 | Policy, delegation, and trust | Short examples | Explain centralized policy, limited helpdesk rights, and trust awareness | Explain least privilege and why trust does not grant access |
| 37–42 | End-to-end example | Sequence diagram | Narrate the complete `lospollos.local` resource request | Reconstruct the sequence in plain language |
| 42–45 | Readiness | Oral check | Ask M05-KC-01 through M05-KC-04; prompt only where required | Explain relationships without commands or formal definitions |

## Segment Guidance

### 0–4 minutes — Why Active Directory exists

**Opening question:** “What becomes difficult when fifty computers each manage their own users and settings?”

Expected indicators:

- repeated account creation or removal;
- inconsistent access;
- inconsistent policy;
- difficult password and lifecycle management;
- no single organizational view of users and computers.

Explain:

- a workgroup is a peer-oriented model in which systems generally manage their own local identities and settings;
- a domain provides centralized identity, grouping, policy, and administrative relationships;
- AD is not merely a login server—it is the directory and management environment supporting those relationships.

Security observation: centralized identity improves consistency but concentrates the impact of privileged-account or domain-service failure.

**Transition:** “Centralized information still needs systems that store and provide it.”

### 4–9 minutes — Physical environment

Use `lospollos-ad-environment.svg`.
![Simplified lospollos.local environment](06-presentation/assets/diagrams/lospollos-ad-environment.svg)

Required explanation:

- AD DS is the Windows Server role providing the directory service;
- a domain controller runs AD DS and maintains directory information;
- a domain may have multiple DCs and the directory information is replicated;
- `heisenberg` and `capncook` are domain-joined workstations, not DCs;
- member servers and workstations consume domain identity, policy, and service information.

Do not explain replication topology, database internals, FSMO roles, or read-only DCs.

Ask: “Is every Windows server in a domain a domain controller?”

Expected answer: no; systems may be domain members without running AD DS.

Security observation: DC availability and integrity are critical because domain services and high-value directory information are concentrated there.

**Transition:** “The directory exists to store and relate identities and managed systems.”

### 9–15 minutes — Identities and objects

Write or display:

```text
HEISENBERG\alice       local identity on one computer
LOSPOLLOS\alice        domain identity
alice@lospollos.local   domain identity in UPN form
```

Explain that identical username text does not prove identical identity. Context matters.

Essential object roles:

- **User:** person or account that may authenticate.
- **Computer:** domain identity representing a joined computer.
- **Group:** collection used for administration or access assignment.
- **Service identity:** account context under which a service operates.
- **OU:** container used primarily for organization, policy scope, and delegation.

Ask students to classify three examples. Do not require object-class or attribute terminology yet.

Security observation: broad or incorrect group membership can produce excessive access.

**Transition:** “Having an identity is not the same as being allowed to use every resource.”

### 15–22 minutes — Authentication, authorization, and ACL introduction

State the distinction before introducing acronyms:

```text
Authentication: Who are you?
Authorization: What are you allowed to do here?
```

Use `authentication-authorization-acl.svg`.

Worked sequence:

1. Alice authenticates as a domain user.
2. Alice belongs to `Finance-Readers`.
3. The shared folder has an ACL.
4. One ACE grants read access to `Finance-Readers`.
5. Alice receives read access through group membership.
6. Another authenticated user outside the group can be denied.

Required terminology depth:

- **permission:** an allowed action over an object or resource;
- **ACL:** the list of access-control entries associated with a securable object;
- **ACE:** one entry that applies a permission rule to an identity or group.

Do not teach DACL/SACL mechanics, ACE ordering, inheritance processing, security descriptors, tokens, SIDs, or named object rights.

Ask: “Can authentication succeed while file access fails?”

Expected answer: yes; successful identity validation is followed by a separate authorization decision.

Security observation: excessive or incorrect permissions can become attack paths in later modules.

**Transition:** “We now have the access model; next we need the small hierarchy used to organize directory information.”

### 22–28 minutes — Logical hierarchy

Use `ad-logical-hierarchy.svg`.
![Forest, domain, OU, and object hierarchy](06-presentation/assets/diagrams/ad-logical-hierarchy.svg)


Required model:

```text
Forest → Domain → OU/container → Object
```

Explain:

- **Forest:** complete AD environment containing one or more domains that share core directory structure and relationships; treat it as the top-level administrative and security boundary for this introductory model.
- **Domain:** administrative, policy, naming, and replication partition inside a forest.
- **OU:** container inside one domain, used mainly for organization, Group Policy scope, and delegated administration.
- **Object:** an individual directory entry such as a user, computer, or group.

Misconceptions to correct:

- an OU is not another domain;
- an OU is not a complete AD security boundary;
- the diagram is a conceptual hierarchy, not a requirement that every organization use the same OU names.

Optional one-sentence tree awareness: related domains that share a contiguous DNS namespace form a domain tree.

Security observation: broad forest-level privilege can affect every domain in the forest; detailed privilege models are deferred.

**Transition:** “This hierarchy depends on services that let clients find, authenticate to, query, and use the environment.”

### 28–33 minutes — Supporting services

Explain DNS first and more prominently than the other entries.

| Service or protocol | Required statement |
|---|---|
| DNS | Clients and DCs use DNS records to locate domain controllers and other AD services |
| Kerberos | Normal domain authentication model when the participating systems and service support it |
| NTLM | Legacy or fallback Windows authentication family still encountered in some environments |
| LDAP | Interface used to read and modify directory information |
| SMB | Windows resource-access protocol also used for domain shares such as policy and logon resources |
| RDP | Remote graphical access service that may accept domain identities when authorized |
| WinRM | Windows remote-management service that may accept domain identities when authorized |

Do not provide ports, packet fields, ticket stages, cryptography, commands, or attack implications beyond the approved restrained statements.

Ask: “Why can an IP address alone be insufficient for normal domain operation?”

Expected indicator: AD uses DNS service-location records, not only ordinary hostname resolution.

Security observation: DNS or authentication failures can disrupt domain access; later modules examine security consequences under controlled conditions.

**Transition:** “Centralized services are useful because organizations can apply policy and delegate responsibility without giving everyone full control.”

### 33–37 minutes — Policy, delegation, and trust

Group Policy:

- centrally applies configuration to users and computers;
- can be linked at domain or OU scopes;
- detailed processing and administration are deferred.

Delegation example:

- a `Helpdesk` group may receive only password-reset rights for user objects in one OU;
- helpdesk staff do not need broad domain-wide administration;
- this is normal least-privilege design.

Trust awareness:

- trusts exist between domains or forests;
- a trust can permit one environment to accept authentication for an identity from another;
- a trust does not grant resource access by itself;
- the destination ACL still controls authorization.

Optional expansion: explain “Domain A trusts Domain B,” then one-way/two-way and transitive/non-transitive characteristics. Stop if students begin confusing direction with granted access.

Security observation: trust and delegated rights expand relationships and must be managed deliberately.

**Transition:** “We can now combine every required concept into one resource-access sequence.”

### 37–42 minutes — End-to-end example

Use `end-to-end-domain-access.svg`.
![End-to-end domain access sequence](06-presentation/assets/diagrams/end-to-end-domain-access.svg)

Narrate:

1. `heisenberg` uses DNS to locate `hermanos-dc` for `lospollos.local`.
2. The domain controller authenticates `LOSPOLLOS\alice`.
3. Alice’s identity and group memberships establish relevant security context.
4. Alice requests an SMB resource from a domain-member system.
5. The destination compares the request against the resource ACL.
6. An ACE for `Finance-Readers` permits read access.
7. Access is allowed because Alice is a member of that group.
8. A trust could change where authentication is accepted, but would not replace the destination authorization check.

Ask one student to narrate the sequence without protocol detail.

### 42–45 minutes — Recap and readiness

Use [[02-modules/M05-active-directory-overview/04-instructor-checks|M05-KC-01 through M05-KC-04]].

Do not ask for exact definitions. Accept technically accurate plain-language explanations. Prompt students who understand the relationship but cannot recall an acronym. Record or address any misconception that would block M06.

## Common Misconceptions and Corrections

| Misconception | Instructor correction |
|---|---|
| “AD is one server.” | AD is the directory and identity environment; DCs provide its services |
| “Every domain system is a DC.” | Workstations and member servers can join a domain without running AD DS |
| “A domain account is copied to every PC.” | It is centrally managed and recognized through domain services |
| “Correct credentials mean administrative access.” | Authentication and authorization are separate decisions |
| “Groups are only mailing lists.” | Security groups commonly carry permissions and administrative roles |
| “An OU is another domain.” | It is a container inside one domain |
| “A trust grants access.” | It may permit authentication; destination permissions still decide access |
| “DNS is optional if I know the DC address.” | Normal AD service location relies on DNS records |
| “Routine administrators need Domain Admin.” | Delegation can provide narrowly scoped rights |
| “ACL is an attack technique.” | It is a normal access-control mechanism; bad permissions can later be security-relevant |

## Mixed-Skill Pacing

### Students new to AD

- Repeat the central access model after each segment.
- Use one identity, one group, and one resource across examples.
- Prefer recognition and relationship questions over acronym recall.
- Allow students to describe an OU as an “administrative container” before refining the definition.

### Students with AD experience

- Require plain-language explanations rather than long terminology lists.
- Ask them to explain why a trust does not grant resource access.
- Stop them from expanding into ticket internals, administrative tooling, or attack techniques.
- Use their experience to reinforce normal administrative purpose, not to displace the beginner sequence.

## Compression Points

If the block starts late or discussion runs long:

1. Preserve local/domain identity.
2. Preserve DC/DNS relationship.
3. Preserve authentication versus authorization.
4. Preserve group-based access and ACL awareness.
5. Preserve forest/domain/OU/object hierarchy.
6. Reduce each supporting protocol to one phrase.
7. Reduce Group Policy, delegation, and trust to one sentence each.
8. Skip optional and appendix content.
9. Preserve the end-to-end example and four readiness questions.

## Remediation

A student requiring clarification should receive one of these focused resets:

- **Identity reset:** compare `HEISENBERG\alice` with `LOSPOLLOS\alice`.
- **System-role reset:** ask which system runs AD DS and which systems merely join the domain.
- **Hierarchy reset:** redraw forest → domain → OU → object.
- **Access reset:** authenticate Alice, show group membership, then evaluate the resource ACL.
- **DNS reset:** explain that clients need service-location information, not merely one remembered IP address.
- **Trust reset:** repeat “accepted authentication is not granted access.”

## End-of-Module Readiness Decision

A student is ready for M06 when they can explain the model without introducing a critical misconception. Exact terminology may be prompted. A student who still equates authentication with authorization, an OU with a domain, or any domain member with a DC requires focused remediation during the POI AD-foundation check.

## Safety and Authorization Boundary

M05 contains normal enterprise identity and access concepts only. When connecting those concepts to later security activity, state that all operational testing remains restricted to assigned, isolated, authorized course systems. Do not introduce commands, credentials, vulnerable relationships, or unapproved attack content during this lecture.
