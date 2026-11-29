---
id: S01-DOC-013
title: S01 Identity and Active Directory Model
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, active-directory, identity]
scenario: S01
---

# S01 — Identity and Active Directory Model

## Canonical AD model

Each syndicate receives one independent **single-forest, single-domain** Active Directory instance based on the same canonical design.

- Forest/domain: `pliesovce-{syndicate_lower}.reb`
- NetBIOS: `PLIESOVCEA`, `PLIESOVCEB`, `PLIESOVCEC`
- AD site: `Pliesovce`
- Domain controller: `PLS-DC01` — Windows Server 2022; AD DS, DNS, GC, Kerberos, LDAP/LDAPS, SYSVOL/GPO
- Member server: `PLS-SRV01` — Windows Server 2022; SMB/file/print/operations role
- Trusts: none between syndicates; none required to external municipal organizations
- AD CS: **present** for infrastructure certificate support such as LDAPS; not an intended scenario exploitation path
- Domain members use own `PLS-DC01` for AD DNS and maintain functional Kerberos time synchronization.

AD functional level is not fixed by the scenario. The deployment must choose a supported Windows Server 2022-compatible level that does not alter scenario behavior.

## OU structure

```text
OU=Pliesovce
├── OU=Users
│   ├── Leadership / Secretariat / Economy / Taxes / Matrika
│   └── Culture / IT / Council / Services / Disabled
├── OU=Groups
│   └── Role / Resource / Privileged
├── OU=Computers
│   └── Servers / Workstations / Physical / Staged
├── OU=Service Accounts
├── OU=Privileged Accounts
└── OU=Lab
```

Human identities have one primary OU; additional duties are represented through group membership rather than duplicate users.

## Canonical business-role groups

`GG_Leadership`, `GG_Secretariat`, `GG_Economy`, `GG_Taxes`, `GG_Matrika`, `GG_Culture`, `GG_IT`, `GG_Council`, `GG_Control`, `GG_Services`, `GG_Backup_Operators`, `GG_Directory_Replication_Operators`, and `GG_Radio_Operators` and privileged cadre-only `GG_Cadre_Validation` are historically implemented global role groups for the accepted lab implementation. Slovak/long-form group names may appear in historical design material, but delivery content and validation should use the implemented group names.

Resource access normally follows **AGDLP**:

```text
Account -> GG_* role -> DL_* access group -> Resource / Permission
```

Historically configured domain-local resource groups (exact spelling; case does not create separate AD groups): `DL_Vedenie_RW`, `DL_Sekretariat_RW`, `DL_Ekonomika_RW`, `DL_Dane_a_Poplatky_RW`, `DL_Matrika_RW`, `DL_Evidencia_Obyvatelstva_RW`, `DL_Stavebne_RW`, `DL_Kultura_RW`, `DL_Sprava_Bytov_RW`, `DL_Odpadove_Hospodarstvo_RW`, `DL_Zastupitelstvo_RW`, `DL_Komisie_RW`, `DL_Verejne_Dokumenty_RO`, `DL_Skeny_RW`, `DL_Domovske_Priecinky_RW`, `DL_S01_Validation_Read`. Old design-only `DL_EKONOMIKA_RO` and `DL_ZASTUPITELSTVO_RO` must not be asserted deployed. Current exhaustive nesting/membership not audited.

Exact commission-group names/memberships and a few background access mappings remain non-blocking content gaps for later refinement.

## Scenario-relevant identities

| Identity | Required state / relationship |
|---|---|
| `dana.cutova` | regular non-privileged user; later scenario logic uses `PLS-KUL-01` as the deliberately limited first useful workstation state |
| `elena.blazkova` | ordinary domain radio profile (EML), plus separate same-named local administrator on physical `PLS-ROZ-01`; not a public-start identity |
| `zuzana.kustarova` | regular user with `PLS-MAT-01` access and a narrow write relationship to the intended matrika/registry archive location |
| `lucia.novakova` | archive-manager/secretariat-compatible role; local administrator on `PLS-SEK-01`; read (not add) in Zuzana Matrika inbox; local admin on Secretariat is a distinct capability |
| `stefan.sykora` | mayor identity; standard user with the intentionally implemented reset/control relationship to `svc_backup_ops`; **not Domain Admin** |
| `andrej.kovac` | standard daily IT správca identity in `GG_IT`; not Domain Admin; sender of the Wi-Fi/default-password artifact to `elena.blazkova` |
| `adm.andrej.kovac` | separate protected privileged administrative identity; not directly controlled by the mayor |
| `svc_backup_ops` | non-protected service identity carrying the intended replication-rights relationship for late-stage domain-impact validation; visible to enumeration before it is useful |
| break-glass identities | two highly privileged emergency identities; names/secrets remain cadre-only and are not intended attack-path material |
| `svc_rozhlas_ldap` | historical directory service identity; actual i-OTO controller uses token API and has no proven LDAP dependency |

The Pass 2/Pass 4 narrative model treats `stefan.sykora` as the primary culprit, with evidence discovered through multiple fragments rather than one obvious confession.

## GPO baseline

| GPO | Security intent |
|---|---|
| `GPO_Identity_Admin` | historic name only: explicit virtual-workstation buildadmin reuse is an approved training exception; LAPS/logging enforcement not fully audited |
| `GPO_Endpoint_Security` | Defender, Windows Firewall, BitLocker/recovery, updates, endpoint auditing |
| `GPO_Protocol_Hardening` | SMBv1 disabled; SMB signing posture verified; LDAP signing/channel binding posture verified; NTLM posture verified; LLMNR policy historically described; no deterministic event required; global enforcement unverified; stage-gated |
| `GPO_Admin_Access` | RDP/admin access restricted to approved admin source; PowerShell/admin logging; DC spooler posture verified |

Intentional S01 weaknesses are **scoped relationships/exceptions**, not blanket removal of defensive baseline controls.

### AD CS scope guardrail

AD CS is part of the accepted implementation for infrastructure certificate support, including LDAPS. It is not a required or intended student attack path. Range validation must confirm that certificate templates, enrollment permissions and CA configuration do not introduce ESC-style abuse paths or a shortcut around the approved S01 progression.

## Delegated administration and critical relationships

- `stefan.sykora` has the intentionally implemented reset/control relationship over `svc_backup_ops`.
- `svc_backup_ops` carries the intended directory-replication-rights relationship used for late-stage domain-impact validation.
- Protected built-in privileged groups are not directly delegated to the mayor; the relationship is not equivalent to direct Domain Admin membership.
- The late scenario design uses the mayor-to-`svc_backup_ops` path as the primary domain-impact relationship, not direct control of a protected Domain Admin account.
- `andrej.kovac` is the normal IT identity, while `adm.andrej.kovac` is the protected privileged administrator identity.
- Any additional generic delegated-control alternate path requires explicit cadre/range approval before promotion into the scenario path.

## Shares and resource model

Canonical SMB shares on `PLS-SRV01` include `Vedenie`, `Sekretariat`, `Ekonomika`, `Dane_a_Poplatky`, `Matrika`, `Evidencia_Obyvatelstva`, `Stavebne`, `Kultura`, `Sprava_Bytov`, `Odpadove_Hospodarstvo`, `Zastupitelstvo`, `Komisie`, `Verejne_Dokumenty`, `Skeny`, and `Domovske_Priecinky`.

The scenario-critical archive relationship is a **Matrika inbox where Zuzana may list/read/add** for `zuzana.kustarova`, distinct from the broader archive-manager access associated with `lucia.novakova`. Path names and artifact placement are controlled by the S01 artifact-placement manifest and the external content/range implementation.

## A/B/C instantiation

The domain/forest suffix, NetBIOS name, UPN suffix, FQDNs/SPNs, certificate names, public DNS names, IP addressing, Wi-Fi identifiers, credentials/tokens and mutable state vary by syndicate. Short hostnames, usernames, display names, OU/group/share names, GPO names, intended memberships, weaknesses and scenario relationships remain canonical.

## 27 November 2026 implementation reconciliation

**Account baseline:** 18 enabled domain accounts per forest (12 ordinary named people, 5 separately named privileged/service/emergency identities, plus built-in Administrator). `buildadmin` is *local*, present on ten virtual workstations per forest, shared credential inside each forest with B/C common and A distinct. `PLS-EKO-02` is not a live VM. Technical OU/group assignments can differ from fictional municipal job titles; the full current group-membership export was not supplied.

**Verified narrow rights:** Zuzana list/read/add to `\\PLS-SRV01\Matrika\Podatelna\Na_vybavenie`; Lucia read/list there with add denied; Lucia is local admin on `PLS-SEK-01`. The initial Culture share is `\\PLS-KUL-01\Kultura_Podklady`, not central `Kultura`. Service `svc_backup_ops` is a direct member of the two identified backup/replication role groups; one mayor reset ACE and three replication extended rights were checked per forest, but no actual reset/replication operation was performed. Marker is read/no-add for the service identity.

**Caution:** Historical `GPO_Identity_Admin` naming does not prove LAPS, password uniqueness, firewall status or actual signing. i-OTO does not have a demonstrated LDAP requirement. See the [[05-scenarios/S01-municipal-treason/cadre/review-checklists/s01-2026-11-27-as-built-alignment|cadre evidence record]].
