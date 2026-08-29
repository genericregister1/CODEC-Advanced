---
id: M07-REFS
title: M07 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-29
tags: [active-directory, post-compromise, enumeration, ldap, bloodhound, references]
module: M07
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-29
---

# M07 References

## Repository Authorities

| Source | Use in module |
|---|---|
| [[../../00-course/course-objectives\|Course objectives]] | CO-08 primary objective and CO-01/CO-02/CO-06/CO-07 reinforcement |
| [[../../00-course/course-policies\|Course policies]] | Authorization, isolated-lab, credential-handling, stop-work, and professional-conduct boundaries |
| [[../../00-course/glossary\|Glossary]] | Source system, attack host, foothold, post-compromise, attack path, BloodHound, Active Directory terminology |
| [[../../01-program/program-of-instruction\|Program of instruction]] | `P1-M07-01`, `P1-M07-LAB`, Day 4 placement, and M07-to-M08 transition |
| [[../../01-program/module-catalog\|Module catalog]] | M07 path, duration, status, version, and LAB-03 relationship |
| [[../../01-program/course-traceability-matrix\|Course traceability matrix]] | CO-08 traceability to M07, M12, and Phase 2 |
| [[../../04-assessments/evidence-requirements\|Evidence requirements]] | Minimum sufficient evidence, raw-output handling, screenshots, and credential-material discipline |
| [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 quick reference]] | Current LAB-03 host inventory, domain context, and broad student lab reference |
| [[../M06-ad-initial-attack-vectors/00-module-overview\|M06 overview]] | Immediate M06-to-M07 handoff boundary |
| [[../M08-ad-post-compromise-attacks/00-module-overview\|M08 overview]] | Downstream attack-execution ownership and handoff target |

## Technical Sources

| Source | Version or date observed | Use in M07 | Last validated |
|---|---|---|---|
| Kali Linux Tools, `bloodhound` — `https://www.kali.org/tools/bloodhound/` | Page observed 2026-08-05 | Confirms Kali BloodHound CE package, `bloodhound-setup`, `bloodhound-start`, `bloodhound-stop`, deprecation of legacy `bloodhound` command, default setup flow, and local service dependencies | 2026-08-05 |
| SpecterOps, BloodHound CE Quickstart — `https://bloodhound.specterops.io/get-started/quickstart/community-edition-quickstart` | Page observed 2026-08-05 | Confirms BloodHound CE file ingest workflow and accepted ZIP/JSON upload model | 2026-08-05 |
| SpecterOps, SharpHound Community Edition — `https://bloodhound.specterops.io/collect-data/ce-collection/sharphound` | Page observed 2026-08-05 | Confirms SharpHound CE as official BloodHound CE data collector and Windows/domain-joined collection model | 2026-08-05 |
| PyPI, `bloodhound-ce` — `https://pypi.org/project/bloodhound-ce/` | Version 1.9.1 observed | Confirms Python-based ingestor package lineage and recent release state for BloodHound CE tooling awareness | 2026-08-05 |
| Kali GitLab package, `bloodhound-ce-python` — `https://gitlab.com/kalilinux/packages/bloodhound-ce-python` | Package page observed 2026-08-05 | Confirms Kali package naming and command-line tool expectation for CE-compatible Python ingestor | 2026-08-05 |
| NetExec LDAP help reference — `https://kbpublic.pages.dev/tools/framework/netexec/nxc-ldap/` | Page observed 2026-08-05 | Confirms LDAP protocol options including `--users`, `--groups`, `--dc-list`, `--get-sid`, `--bloodhound`, `-c COLLECTION`, and `--dns-server` | 2026-08-05 |
| NetExec documentation — `https://www.netexec.wiki/` | Site observed 2026-08-05 | Supports NXC as the course's current SMB/LDAP enumeration tooling family; exact command behavior must be validated locally | 2026-08-05 |
| dirkjanm, `ldapdomaindump` — `https://github.com/dirkjanm/ldapdomaindump` | Repository README observed 2026-08-05 | Confirms Active Directory information dumping via LDAP, output families, HTML/JSON/greppable outputs, grouped files, `-r`, `--minimal`, and legacy BloodHound conversion caveat | 2026-08-05 |
| Fortra Impacket releases — `https://github.com/fortra/impacket/releases` | v0.13.1 release observed 2026-08-05 | Confirms current Impacket project lineage and example-script evolution; M07 uses only selected enumeration examples | 2026-08-05 |
| Microsoft, Active Directory privileged accounts and groups guidance — `https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/appendix-b--privileged-accounts-and-groups-in-active-directory` | Page observed 2026-08-05 | Supports teaching that authenticated users can read many AD object properties but cannot change most objects | 2026-08-05 |

## Version-Sensitive Notes

- BloodHound CE package behavior, startup command, local URL, default credentials, and setup prompts may change with Kali package versions. Revalidate on the final classroom image.
- `bloodhound-ce-python`, NXC BloodHound collection, and SharpHound output compatibility must be tested against the delivered BloodHound CE version before pilot.
- NXC option aliases and collection syntax may vary by version. The course uses generalized syntax and placeholders where the instructor pack owns exact values.
- ldapdomaindump output names are stable conceptually, but exact files can vary by options and domain content.
- Impacket examples evolve; M07 uses them for enumeration awareness, not complete tool training.
- Microsoft AD behavior and default permissions vary by domain policy and object ACLs. Teach validation of the current lab state, not memorization of a universal enterprise default.

## Revalidation Triggers

Revalidate M07 when:

- LAB-03 host inventory, network model, domain, account model, or snapshot state changes;
- M06 changes its normal handoff outcome;
- BloodHound CE package version, collector compatibility, or Kali launch behavior changes;
- NXC, Impacket, ldapdomaindump, or SharpHound command behavior changes;
- LAB-03 quick-reference M08/M10 content is split into module-specific handouts;
- student-export controls begin scanning content-level placeholders or tool commands; or
- Phase 2 scenario expectations change the M07 evidence or handoff requirements.
