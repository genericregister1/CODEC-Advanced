<!-- slide-id: title -->

# M05 — Active Directory Overview

A practical mental model for enterprise identity and access

---

<!-- slide-id: why-ad -->

## Why Active Directory Exists

![Workgroup compared with a domain](assets/diagrams/workgroup-vs-domain.svg)

Centralize identities, computers, groups, policy, and administration.

---

<!-- slide-id: ad-environment -->

## One Domain Environment

![Simplified lospollos.local Active Directory environment](assets/diagrams/lospollos-ad-environment.svg)

- `hermanos-dc` runs AD DS and DNS
- Workstations join and use the domain
- Directory information can be replicated between DCs

---

<!-- slide-id: identities-objects -->

## Identities and Directory Objects

| Concept | Example |
|---|---|
| Local identity | `HEISENBERG\alice` |
| Domain identity | `LOSPOLLOS\alice` |
| User | Person or account |
| Computer | Domain-joined system identity |
| Group | Access and administration collection |
| Service identity | Account context used by a service |

The same username text does not prove the same identity.

---

<!-- slide-id: authentication-authorization -->

## Authentication Is Not Authorization

![Authentication, authorization, and ACL example](assets/diagrams/authentication-authorization-acl.svg)

```text
Authentication: Who are you?
Authorization:  What may you do here?
```

An ACL contains ACEs that represent access rules.

---

<!-- slide-id: logical-hierarchy -->

## The Small Logical Model

![Forest, domain, OU, and object hierarchy](assets/diagrams/ad-logical-hierarchy.svg)

```text
Forest → Domain → OU/container → Object
```

OUs organize objects and support policy scope and delegation.

---

<!-- slide-id: supporting-services -->

## How Systems Find and Use AD

| Service or protocol | Introductory purpose |
|---|---|
| DNS | Locate domain controllers and AD services |
| Kerberos | Normal domain authentication model |
| NTLM | Legacy or fallback authentication family |
| LDAP | Read or modify directory information |
| SMB | Windows resources and domain shares |
| RDP / WinRM | Remote access or management using authorized identities |

No ports, packet flows, or commands in M05.

---

<!-- slide-id: policy-delegation-trust -->

## Policy, Delegation, and Trust

- **Group Policy:** central configuration for users and computers
- **Delegation:** limited administrative rights at an approved scope
- **Trust:** may allow authentication across AD boundaries
- **Least privilege:** provide only required access

> Trust does not grant resource access by itself.

---

<!-- slide-id: end-to-end -->

## From Logon to Resource Access

![End-to-end domain access](assets/diagrams/end-to-end-domain-access.svg)

```text
Find service → Authenticate → Establish identity/groups
→ Request resource → Evaluate ACL → Allow or deny
```

---

<!-- slide-id: readiness -->

## What You Should Understand Now

- Why centralized domain identity is used
- Local account versus domain account
- DC versus domain-member system
- Forest, domain, OU, and object relationships
- Authentication versus authorization
- Group-based permissions and ACL purpose
- Why DNS matters
- What later modules teach operationally

No command or formal-definition memorization is required.

---

<!-- slide-id: appendix-physical-reference -->

## Appendix — Physical Reference

- A writable DC maintains directory information and participates in replication
- `Ntds.dit` is the main AD DS database file
- `SYSVOL` stores replicated Group Policy files and scripts
- A GPO has directory information in AD DS and related files in `SYSVOL`

Reference awareness only.

---

<!-- slide-id: appendix-trust-acl-reference -->

## Appendix — Trust and ACL Vocabulary

- Trusts may be one-way or two-way
- Some trusts are transitive; others are not
- An ACL is a list of ACEs
- DACL/SACL internals and named high-impact rights are deferred to M07

Authentication across a trust still requires authorization at the destination.
