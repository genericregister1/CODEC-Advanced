---
id: M05-STUDENT
title: M05 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-28
tags: [active-directory, identity, authentication, authorization, domains, permissions]
module: M05
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 Student Notes

> [!abstract] Active Directory in one sentence
> Active Directory is an enterprise identity and management system that stores information about users, computers, groups, and policy; helps systems authenticate domain identities; and supplies information used when resources decide what those identities may access.

> [!info] What M05 expects
> You are not expected to administer Active Directory, memorize commands, describe protocol packets, or identify attack paths. You should recognize the essential components and explain how they relate in your own words.

## Learning Objectives

By the end of M05, you should be able to:

1. explain why organizations use Active Directory and distinguish local identity from domain identity;
2. identify the principal physical and logical components of a basic AD environment;
3. explain how authentication, group membership, authorization, permissions, ACLs, and ACEs support access decisions; and
4. recognize the supporting services and relationships that later domain-focused modules will use.

# 1. Why Active Directory Exists

Imagine an organization with many independently managed computers.

Each computer may require its own:

- user accounts;
- passwords;
- access groups;
- security settings;
- software and configuration rules;
- account removal when a person leaves.

With only a few systems, separate management may be possible. As the environment grows, it becomes inconsistent, repetitive, and difficult to control.

Active Directory Domain Services, normally shortened to **AD DS**, helps an organization centralize:

- identities;
- computer records;
- groups;
- policy;
- administrative relationships;
- information needed for authentication and authorization.

![Workgroup compared with a domain](06-presentation/assets/diagrams/workgroup-vs-domain.svg)

## Workgroup compared with a domain

| Workgroup | Domain |
|---|---|
| Systems generally manage their own local accounts | Domain identities are centrally managed |
| Settings are managed separately on each system | Policy can be applied centrally |
| Access relationships are repeated system by system | Groups can be reused for administration and access |
| Suitable for small or simple environments | Designed to support larger managed environments |
| No central directory is required | AD DS provides the central directory service |

> [!warning] A domain is not “one shared password”
> A domain centralizes identity and management. Individual users and systems still have distinct identities, group memberships, permissions, and responsibilities.

### Security perspective

Centralization improves consistency and administration. It also concentrates impact: failures or compromise involving highly privileged identities or domain services may affect many connected systems.

> [!question]- Checkpoint: the organizational problem
> Why is creating the same user manually on fifty computers harder to govern than creating one centrally managed domain identity?
>
> A complete answer should mention consistency, lifecycle management, access, groups, or policy.

# 2. Local Accounts and Domain Accounts

An account name must be interpreted with its identity context.

## Local account

A local account belongs to one specific computer and is managed by that computer.

```text
HEISENBERG\alice
```

This identifies the local user `alice` on the computer `HEISENBERG`.

A local account on one computer is not automatically the same identity as an account with the same username on another computer.

## Domain account

A domain account is managed centrally in the domain.

```text
LOSPOLLOS\alice
alice@lospollos.local
```

Both examples can represent the domain user Alice in `lospollos.local`.

Domain-member systems can use domain services to recognize and authenticate this centrally managed identity.

| Question | Local account | Domain account |
|---|---|---|
| Where is it managed? | On one computer | In the domain directory |
| Typical identity form | `COMPUTER\user` | `DOMAIN\user` or `user@domain` |
| Where is it normally recognized? | Primarily on that computer | Across authorized domain-member systems and services |
| Who applies access rules? | The local system or resource | The destination system or resource, using domain identity and group information where applicable |

> [!tip] State the complete identity
> Write `LOSPOLLOS\alice`, not only `alice`, when the identity source matters. The same username can exist in both local and domain contexts.

> [!warning] Domain identity does not mean domain administrator
> A normal domain user is not automatically an administrator on every computer. Identity, group membership, local rights, and resource permissions remain separate considerations.

# 3. The Basic Active Directory Environment

![Simplified lospollos.local environment](06-presentation/assets/diagrams/lospollos-ad-environment.svg)

The diagram uses the same basic names students will later see in LAB-03:

| Name | Role in this introductory model |
|---|---|
| `lospollos.local` | Active Directory domain |
| `LOSPOLLOS` | Short domain or NetBIOS name |
| `hermanos-dc` | Domain controller and DNS service for the domain |
| `heisenberg` | Domain-joined workstation |
| `capncook` | Domain-joined workstation |

The diagram is a simplified teaching model. It does not disclose later lab credentials, vulnerable relationships, or attack paths.

## Active Directory Domain Services

**AD DS** is the Windows Server role that provides the directory service.

It stores and makes available information such as:

- users;
- computers;
- groups;
- organizational units;
- group memberships;
- policy relationships;
- configuration information.

## Domain controller

A **domain controller**, or **DC**, is a Windows Server running AD DS and acting as a provider of domain services.

A DC commonly:

- stores directory information;
- authenticates users and computers;
- supplies group and identity information;
- processes directory requests;
- participates in directory replication;
- helps apply domain policy and related services.

A domain can contain more than one DC. Directory changes are replicated so that the DCs maintain consistent directory information.

> [!warning] Not every domain system is a domain controller
> A workstation or member server can join the domain and use domain services without running AD DS or storing the complete directory.

## Domain-joined workstation and member server

A **domain-joined** system has a computer identity in the domain and can participate in domain authentication, policy, and administration.

- A domain-joined workstation remains a workstation.
- A domain-joined member server remains a member server.
- Neither becomes a DC merely by joining the domain.

### Security perspective

Domain controllers are high-value systems because domain identity services and directory information depend on their availability and integrity. Later modules examine this significance in controlled lab environments.

# 4. Essential Directory Objects

An **object** is an individual entry stored in the directory.

For M05, focus on these object types:

| Object or container | Plain-language role | Simple example |
|---|---|---|
| User | Represents a person or account that may authenticate | Alice |
| Computer | Represents a domain-joined computer | `HEISENBERG$` as the computer identity |
| Group | Collects users, computers, or other groups for administration or access | `Finance-Readers` |
| Service identity | Account context under which a service operates | A service-specific domain account |
| Organizational unit | Organizes objects and supports policy scope and delegated administration | `OU=Workstations` |

## Why groups matter

Organizations normally avoid assigning identical access separately to every user.

Instead:

1. users are placed into groups;
2. permissions are assigned to groups;
3. members receive the applicable access through their group membership.

```text
Alice ──member of──▶ Finance-Readers ──granted read permission──▶ Finance Share
```

This simplifies administration and makes access intent easier to review.

> [!warning] Group membership is powerful
> Broad, incorrect, or forgotten group membership can produce excessive access. Least privilege means providing only the access needed for the assigned role.

# 5. Authentication and Authorization

These two terms answer different questions.

| Concept | Question | Meaning |
|---|---|---|
| Authentication | “Who are you?” | Validates or proves an identity |
| Authorization | “What may you do here?” | Determines whether the authenticated identity has the required access |

> [!warning] Authentication does not guarantee access
> A user can enter valid credentials and still be denied access to a file, service, computer, or administrative action.

![Authentication, authorization, and group-based ACL access](06-presentation/assets/diagrams/authentication-authorization-acl.svg)

## Worked example: group-based file access

1. Alice signs in with the domain identity `LOSPOLLOS\alice`.
2. The domain controller authenticates Alice.
3. Alice is a member of `Finance-Readers`.
4. A shared folder has permissions granting read access to `Finance-Readers`.
5. Alice requests the folder.
6. The destination system evaluates the request and allows read access.
7. Another authenticated user who is not in an allowed group may be denied.

Authentication succeeded for both users. Authorization produced different results because their permissions or group relationships differed.

## Permission

A **permission** represents an allowed action over an object or resource, such as reading a file or modifying an account attribute.

## Access control list

An **access control list**, or **ACL**, is a list of access-control entries associated with a securable object or resource.

## Access control entry

An **access control entry**, or **ACE**, is one entry in an ACL. At introductory depth, think of an ACE as a rule that connects:

```text
Identity or group + permitted or denied action + protected object/resource
```

Example:

```text
Finance-Readers + Read + Finance Share
```

M05 does not require detailed DACL/SACL processing, inheritance rules, security descriptors, tokens, SIDs, or named Active Directory rights. Those details belong in later modules or reference material.

### Security perspective

Permissions are normal administrative controls. Incorrect or excessive permissions can create unintended access and may form security-relevant relationships later examined in M07.

> [!question]- Checkpoint: valid credentials, denied access
> A user signs in successfully but cannot open a shared folder. Is this contradictory?
>
> No. Authentication may succeed while authorization denies access because the user lacks the required group membership or permission.

# 6. The Logical Active Directory Hierarchy

![Forest, domain, OU, and object hierarchy](06-presentation/assets/diagrams/ad-logical-hierarchy.svg)

Use this small model:

```text
Forest → Domain → OU/container → Object
```

## Forest

A **forest** is the complete top-level Active Directory environment containing one or more domains that share core directory structure and relationships.

For this course introduction, treat the forest as the primary top-level administrative and security boundary.

A simple environment may contain one forest and one domain.

## Domain

A **domain** is an administrative, policy, naming, and replication partition inside a forest.

A domain:

- has a DNS-based name such as `lospollos.local`;
- contains users, groups, computers, OUs, and other objects;
- provides domain authentication services through its domain controllers;
- supplies identity and group information used in later authorization decisions;
- replicates its domain directory information among its DCs.

> [!warning] Domain is not a synonym for forest
> A forest may contain one or more domains. In a single-domain environment the names may appear interchangeable in conversation, but they represent different logical levels.

## Organizational unit

An **organizational unit**, or **OU**, is a container inside one domain.

OUs are used mainly to:

- organize users, computers, groups, and other OUs;
- scope Group Policy;
- delegate limited administrative responsibility.

An OU is not another domain and is not a complete security boundary.

## Object

An object is an individual directory entry, such as a user, computer, group, or OU.

> [!example] Simplified hierarchy
> ```text
> Forest
> └── Domain: lospollos.local
>     ├── OU: Users
>     │   └── User: Alice
>     ├── OU: Workstations
>     │   ├── Computer: HEISENBERG
>     │   └── Computer: CAPNCOOK
>     └── Group: Finance-Readers
> ```

## Domain-tree awareness

Related domains that share a continuous DNS namespace can form a **domain tree**. This exists as part of AD architecture, but students are not required to describe tree design during M05.

# 7. Group Policy and Delegated Administration

## Group Policy

**Group Policy** provides centralized configuration for users and computers.

An organization may use Group Policy to manage settings such as:

- security configuration;
- desktop or user-environment settings;
- service or operating-system behavior;
- approved scripts or other centrally controlled configuration.

Group Policy Objects can be linked at domain or OU scopes. Detailed processing, inheritance, troubleshooting, and administration are outside M05.

## Delegated administration

Delegation allows an administrator or group to receive limited responsibility over selected directory objects.

> [!example] Helpdesk password-reset responsibility
> The `Helpdesk` group may receive permission to reset passwords for user objects in one Users OU. Helpdesk personnel do not need broad domain-wide administrative rights for this task.

This supports **least privilege** and **separation of duties**:

- provide the required capability;
- limit the scope;
- avoid unnecessary high privilege.

### Security perspective

Incorrect Group Policy or overly broad delegated permissions can affect many objects. Later modules examine how misconfiguration and relationships may become security-relevant.

# 8. DNS and Supporting Services

Active Directory depends on several services and protocols. M05 requires awareness, not packet-level or command-level knowledge.

## DNS is essential

AD DS uses **Domain Name System**, or **DNS**, so that clients and domain controllers can locate domain controllers and other domain services.

A client does more than translate one hostname into one address. It uses DNS service information to discover which systems provide specific AD services.

> [!warning] Knowing one DC address is not a replacement for correct DNS
> Normal domain operation expects the client to use the domain’s approved DNS service and records. This relationship becomes operationally important in LAB-03 and LAB-04.

## Supporting-service overview

| Service or protocol | M05-level purpose |
|---|---|
| DNS | Locates domain controllers and other AD services |
| Kerberos | Normal domain authentication model when systems and services support it |
| NTLM | Legacy or fallback Windows authentication family encountered in some situations |
| LDAP | Reads or modifies directory information |
| SMB | Provides Windows resource access and access to domain shares such as policy and logon resources |
| RDP | Provides graphical remote access and may accept domain identities when authorized |
| WinRM | Provides Windows remote-management access and may accept domain identities when authorized |

M05 does not cover ports, ticket stages, challenge-response flows, cryptography, commands, or security-testing procedures for these services.

### Security perspective

DNS, authentication, and remote-access configuration affect whether legitimate users and systems can locate and access services. Later modules explore controlled security implications without changing the basic model.

> [!question]- Checkpoint: DNS and the domain
> Why is DNS important even when a student knows the address of `hermanos-dc`?
>
> AD clients use DNS service records to locate the correct domain services, not only to translate one remembered hostname.

# 9. Trust Awareness

A **trust** is a relationship that allows a domain or forest to accept authentication performed for an identity from another domain or forest.

The most important M05 distinction is:

> [!tip] Trust supports authentication; it does not grant resource access by itself
> After authentication is accepted, the destination system or resource still evaluates authorization and permissions.

Example:

```text
Domain A trusts Domain B
```

This can allow identities from Domain B to be recognized when requesting resources in Domain A. Domain A’s resource permissions still determine what those identities may access.

Trusts can have direction and may be one-way or two-way. Some are transitive and can extend authentication relationships through connected domains. These characteristics are optional awareness in M05; trust design and administration are deferred.

### Security perspective

Trust expands where authentication may be accepted. It should be deliberately designed and reviewed because it connects identity environments.

# 10. End-to-End Domain Access Example

![End-to-end domain access sequence](06-presentation/assets/diagrams/end-to-end-domain-access.svg)

Use this sequence to connect the module:

1. `heisenberg` uses the approved DNS service to locate a domain controller for `lospollos.local`.
2. `hermanos-dc` authenticates `LOSPOLLOS\alice`.
3. Alice’s identity and group memberships establish the relevant security context.
4. Alice requests an SMB resource from a domain-member system.
5. The destination resource evaluates its ACL.
6. An ACE grants read access to `Finance-Readers`.
7. Alice is a member of `Finance-Readers`, so read access is allowed.
8. A different authenticated user without an applicable permission may be denied.
9. A trust could change where authentication is accepted, but would not replace the destination authorization check.

The complete mental model is:

```text
Find service → Authenticate identity → Establish identity and group context
→ Request resource → Evaluate permissions → Allow or deny
```

# 11. Common Misconceptions

| Misconception | Correct model |
|---|---|
| Active Directory is one server | AD is an identity and directory environment; domain controllers provide its services |
| Every Windows system in a domain is a DC | Workstations and member servers can join without running AD DS |
| A domain account is copied into every computer | It is centrally managed and recognized through domain services |
| Correct credentials mean administrative access | Authentication and authorization are separate |
| Groups are only mailing lists | Security groups commonly carry access and administrative relationships |
| An OU is another domain | An OU is a container inside one domain |
| An OU is a complete security boundary | It mainly supports organization, policy scope, and delegation |
| A trust grants access | It may permit authentication; destination permissions still decide access |
| DNS is optional if the IP address is known | AD relies on DNS records to locate the correct services |
| Routine administration always requires Domain Admin | Delegation can provide narrowly scoped rights |
| ACL is an offensive technique | An ACL is a normal access-control mechanism |

# 12. What Is Not Covered Yet

Later modules will teach operational workflows involving:

- initial domain access conditions;
- Windows and AD enumeration;
- directory queries and relationship analysis;
- Kerberos and NTLM security implications;
- service identities;
- credential material;
- permission and attack-path analysis;
- domain-controller and directory-data impact;
- lateral movement, privilege escalation, persistence, and post-exploitation;
- independent full-mission-profile activity.

M05 provides the vocabulary and normal operating model needed to understand those topics. It does not provide authorization or instructions to perform them outside their assigned modules and isolated course environments.

# Summary

- Active Directory centralizes identity, computer, group, policy, and administrative information.
- A domain controller runs AD DS and provides domain services.
- Workstations and member servers can join the domain without becoming DCs.
- Local and domain accounts are different identities with different management scopes.
- Users, computers, groups, service identities, and OUs are essential directory concepts.
- Authentication validates identity; authorization determines permitted access.
- Permissions are represented through access-control mechanisms such as ACLs and ACEs.
- The core hierarchy is forest → domain → OU/container → object.
- DNS helps clients locate AD services.
- Kerberos, NTLM, LDAP, SMB, RDP, and WinRM support later domain workflows in different ways.
- Trust may extend accepted authentication, but permissions still determine access.

# Self-Check

> [!question]- 1. Why use a domain?
> Explain why an organization might choose centralized domain identity instead of managing every account and setting separately on each computer.

> [!question]- 2. Which identity and which system role?
> Explain the difference between `HEISENBERG\alice` and `LOSPOLLOS\alice`, then describe what `hermanos-dc` provides.

> [!question]- 3. Authentication succeeded; access failed
> Explain how valid credentials can be accepted while a shared folder remains inaccessible.

> [!question]- 4. Connect the environment
> Explain how DNS, a domain controller, groups, permissions, policy, and trust relationships support an AD environment.

> [!success] M05 readiness
> You are ready for M06 when you can explain the central model in your own words, correctly distinguish local/domain identity and authentication/authorization, identify the core environment and hierarchy, and recognize what later modules will teach operationally.

# Reference Appendix

The following terms support later learning but are not required M05 memorization.

## Replicated directory and storage names

- A writable DC maintains directory information and participates in replication with other DCs.
- The main AD DS database file is named `Ntds.dit`.
- `SYSVOL` is a replicated shared location on DCs containing Group Policy files and scripts.
- A Group Policy Object has directory information in AD DS and associated files in `SYSVOL`.

## Schema awareness

The **schema** defines which object classes and attributes can exist in the directory. Schema design and modification are outside M05.

## Additional architecture awareness

- A **domain tree** contains related domains sharing a contiguous DNS namespace.
- A **Global Catalog** supports forest-wide search and selected object information.
- **Sites and subnets** help AD represent network topology and service location.
- **FSMO roles** are specialized responsibilities assigned to particular DCs.

These terms are retained for recognition only and should not displace the required mental model.
