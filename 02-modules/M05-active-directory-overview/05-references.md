---
id: M05-REFS
title: M05 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [active-directory, references, microsoft-learn, technical-validation]
module: M05
module_objectives: [M05-LO-01, M05-LO-02, M05-LO-03, M05-LO-04]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M05 References

## Repository Authority Reviewed

| Source                                             | Use in M05                                                                                   | Last validated |
| -------------------------------------------------- | -------------------------------------------------------------------------------------------- | -------------- |
| `00-course/course-objectives.md`                   | CO-06 objective, condition, standard, and expected proficiency                               | 2026-08-04     |
| `00-course/glossary.md`                            | Controlled terminology and required domain/forest clarification                              | 2026-08-04     |
| `01-program/program-of-instruction.md`             | Day 3 placement, `P1-M05-01`, 45-minute duration, classroom method, and no-lab boundary      | 2026-08-04     |
| `01-program/module-catalog.md`                     | Authoritative M05 path, duration, maturity, and laboratory relationship                      | 2026-08-04     |
| `01-program/course-traceability-matrix.md`         | CO-06 implementation, observation, later reinforcement, and deliverable model                | 2026-08-04     |
| M00, M02, M03, and M04 `1.0.0` modules             | Metadata, beginner-note, instructor-guide, checks, reference, and Reveal.js quality patterns | 2026-08-04     |
| `03-labs/LAB-03-play-ground/02-quick-reference.md` | Student-safe `lospollos.local` names used in the conceptual diagrams                         | 2026-08-04     |
| `03-labs/LAB-04-proving-grounds/`                  | Confirmation that M05 concepts are later applied in the M12 environment                      | 2026-08-04     |
| Course-owner supplied `AD Components.md`           | Primary lecture-content source and candidate physical/logical component material             | 2026-08-04     |

## Official Technical Sources

The following primary Microsoft documentation was used to verify terminology. References support accuracy; they do not expand the approved M05 scope.

| Source | Use in module | Last validated |
|---|---|---|
| [Active Directory Domain Services overview](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/virtual-dc/active-directory-domain-services-overview) | Directory-service purpose, centralized identity/resource management, and AD DS overview | 2026-08-04 |
| [Understanding the Active Directory logical model](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/understanding-the-active-directory-logical-model) | Forest, domain, domain-tree, and OU relationships | 2026-08-04 |
| [DNS and AD DS](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/dns-and-ad-ds) | DNS service-location dependency for clients and DCs | 2026-08-04 |
| [Access Control overview](https://learn.microsoft.com/en-us/windows/security/identity-protection/access-control/access-control) | Authentication followed by authorization and permission evaluation | 2026-08-04 |
| [Access Control Lists](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-lists) | ACL as a list of ACEs and high-level access-control role | 2026-08-04 |
| [Access Control Entries](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-control-entries) | ACE as an element of an ACL applying to a trustee | 2026-08-04 |
| [Active Directory security groups](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-groups) | Security-group purpose and access assignment | 2026-08-04 |
| [Group Policy overview for Windows Server](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview) | Centralized policy, OU relationship, and optional AD/SYSVOL GPO split | 2026-08-04 |
| [Windows authentication architecture](https://learn.microsoft.com/en-us/windows-server/security/windows-authentication/windows-authentication-architecture) | Kerberos/NTLM awareness and distinction between authentication and authorized access | 2026-08-04 |
| [About Active Directory Domain Services](https://learn.microsoft.com/en-us/windows/win32/ad/about-active-directory-domain-services) | Hierarchical directory objects and LDAP/DNS standards awareness | 2026-08-04 |
| [Migrate SYSVOL replication from FRS to DFS Replication](https://learn.microsoft.com/en-us/windows-server/storage/dfs-replication/migrate-sysvol-to-dfsr) | Reference-only `SYSVOL` purpose and replication awareness | 2026-08-04 |
| [AD DS installation and removal wizard page descriptions](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/deploy/ad-ds-installation-and-removal-wizard-page-descriptions) | Reference-only confirmation of the `NTDS.DIT` database and `SYSVOL` locations | 2026-08-04 |

## Scope and Interpretation Notes

- Microsoft documentation often covers architecture and administration in substantially greater depth than M05 permits.
- Forest, domain, tree, OU, schema, trust, replication, and access-control details were intentionally reduced to the approved beginner mental model.
- The course uses **forest** as the primary top-level AD administrative and security boundary for introductory reasoning.
- The course defines a **domain** as an administrative, policy, naming, and replication partition inside a forest. Resource authorization remains a destination access-control decision.
- An ACL/ACE introduction is required; DACL/SACL internals, object-right names, and attack-path interpretation are deferred to M07.
- Trust direction and transitivity are optional expansion. The required statement is that trust may permit cross-boundary authentication but does not grant access by itself.
- `Ntds.dit`, `SYSVOL`, replication detail, schema, and domain trees are appendix or reference topics, not core memorization.
- RDP and WinRM are presented as remote-access or management services that may use domain identities. They are not presented as directory protocols.
- Kerberos is described as the normal domain authentication model where supported; NTLM remains legacy/fallback awareness only.

## Version-Sensitive Notes

- Microsoft Learn applicability banners and navigation may change while the underlying introductory relationships remain stable.
- Exact Windows Server versions, domain functional levels, default protocol behavior, and Group Policy implementation details must be revalidated if later modules require operational procedures.
- M05 contains no commands, ports, tool syntax, or deployment procedure requiring classroom-build validation.
- Before first delivery, validate SVG readability in the approved Reveal.js theme and student Obsidian vault.
