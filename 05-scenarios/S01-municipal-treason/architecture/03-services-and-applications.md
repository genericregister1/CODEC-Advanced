---
id: S01-DOC-014
title: S01 Services and Applications
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, services, applications]
scenario: S01
---

# S01 — Services and Applications

## Canonical logical host inventory

| Host / system | Platform / domain state | Function | Pass 1 relevance |
|---|---|---|---|
| `PLS-DC01` | Windows Server 2022 / domain controller | AD DS, DNS, GC, Kerberos, LDAP/LDAPS, SYSVOL/GPO, time | identity authority and domain-impact validation target |
| `PLS-SRV01` | Windows Server 2022 / domain member | SMB/NTFS departmental data; print/operations as required | central municipal data/resource host |
| `PLS-ROZ-01` | Windows 10 Enterprise LTSC / domain member | radio-operator workstation; radio-control application; dual relationship to own AD and syndicate-local radio/Wi-Fi context | scenario-critical application boundary; **not** the M13/M14 target |
| `RPI-ROZ-CTRL` | Linux/Raspberry Pi / **not domain joined** | actual radio/audio controller; later controlled foothold/pivot | scenario-critical internal access transition; must not become an L2 bridge or LLMNR observation point |
| `PLS-KUL-01` | Windows 10 Enterprise LTSC / domain member | culture workstation | path-critical later user/workstation state |
| `PLS-MAT-01` | Windows 10 Enterprise LTSC / domain member | matrika/taxes workstation | path-critical narrow archive-write / scoped Windows-side state |
| `PLS-SEK-01` | Windows 10 Enterprise LTSC / domain member | secretariat/archive-manager workstation | path-critical archive/leadership transition state |
| `PLS-VED-01`, `PLS-VED-02`, `PLS-KON-01`, `PLS-EKO-01`, `PLS-EVI-01`, `PLS-SLU-01`, `PLS-IT-01` | Windows 10 Enterprise LTSC / domain members | leadership, control, finance, resident/property, services, IT roles | live or directory/background according to range build unless later made path-critical |
| public `pliesovce-X.reb` VPS/CMS | Linux / **not domain joined** | public municipal website replica and Day-8/Day-10 target | independent mutable target per syndicate; source of own Wi-Fi credential artifact and later clue material |
| final-objective environment | non-AD LAN | cameras and other sensors/security systems | combined-team Day-15/16 objective; exact device inventory deferred |

## Public municipal CMS/VPS

The public target is a Linux-hosted municipal website/CMS replica in the fake-Internet realm. WordPress or another lightweight CMS is acceptable; **IIS is not part of the design**. It must not be AD joined or hold an undocumented management/trust route into the domain.

Day 8 uses the site for reconnaissance and organizational/terrain context. Day 10 applies M13/M14 capability. Successful scenario work may expose planted benign documents including:

- a **syndicate-specific Wi-Fi credential** for the Day-11 local wireless path; and
- a clue concerning a default-domain-credential pattern without directly handing students a domain account.

Wi-Fi handshake/PSK cracking is not a required route and must not be treated as a supported bypass of this progression.

## Municipal radio-control application

`PLS-ROZ-01` hosts the municipal radio-control application. The in-world system name for the radio-control stack is **i-OTO v2.0.4**, supplied by **UTRadio s.r.o.**. The source design uses Node.js with a lightweight HTTP framework/server and accepts a lightweight reverse proxy such as Caddy. The application must be functional rather than a visual placeholder and may provide status, audio selection/upload, play/stop, volume, scheduling, controller availability/configuration and audit functionality.

The original design optionally considered `svc_rozhlas_ldap` for directory authentication, but the inspected i-OTO package establishes token API rather than a necessary LDAP dependency; it controls `RPI-ROZ-CTRL` for the simulated audio/speaker effect.

The Case A i-OTO app is the intended Wi-Fi surface. Case B has scoped approved Windows management access. Effective Case A Windows management denial is unresolved; do not infer a comprehensive firewall restriction or permit direct AD routing.

## Radio controller / pivot

`RPI-ROZ-CTRL` is the non-domain Linux/Raspberry-Pi controller for the i-OTO radio system and provides the actual contained radio/audio function. In the intended scenario state it becomes reachable through the radio-control progression and then offers **controlled routed/proxy reachability** to required services in the owning syndicate AD network.

It must:

- remain outside AD domain membership;
- not become a direct Wi-Fi-to-AD bypass;
- not operate as an unrestricted Layer-2 bridge;
- not provide an unintended Windows L2/multicast exposure; the former deterministic event is superseded by an Elena domain-profile EML clue.

Exact interfaces, tunnel/proxy mechanism, firewall rules and credentials are range implementation / Pass 2 details.

## Core internal services

- AD DS / Kerberos / LDAP on `PLS-DC01`.
- AD-integrated DNS on `PLS-DC01`.
- SMB/NTFS departmental data on `PLS-SRV01`.
- Role-restricted remote administration from approved admin sources.
- Radio-control HTTP/API relationship between `PLS-ROZ-01` and `RPI-ROZ-CTRL`.
- Public HTTP/S on the syndicate VPS/CMS.
- Optional print, fake mail and background services only where they do not alter required paths.

## Scenario-critical data relationships

- public VPS/CMS: public organizational/terrain context plus team-scoped planted artifacts;
- `PLS-KUL-01`: dedicated Kultura_Podklady share with deployed localized local-Elena image clue defined by Pass 2;
- `PLS-MAT-01` / `PLS-SRV01`: narrow matrika/registry archive-write relationship;
- `PLS-SEK-01` / archive corpus: Lucia Secretariat local-admin context and **read-only Matrika inbox**; broader archive evidence must be separately tested;
- mayor/leadership data: mission-critical synthetic evidence and final-objective lead;
- final objective: non-AD camera/sensor/security-system state.

Exact passwords, clue content, validation flags, vulnerable web implementation and inject wording are deliberately deferred.

## 27 November 2026 implementation reconciliation

**Observed source behavior:** local Node.js i-OTO Control Suite v2.0.4 (UTRadio s.r.o.), with status, media, scheduling, playback, Wi-Fi maintenance and controller status; Windows HTTP service on port 80 uses bearer-token HTTP API toward a non-domain Pi controller v0.3.0 on its Case B wired interface. Legacy Caddy, SSH-material reveal and LDAP dependencies were not demonstrated. Intended student Pi SSH access-material handoff remains an owner decision, not a tested complete path.

**Deployed data/hosts:** 10 virtual Windows workstations per forest, with Dominika profiles on EVI and SLU and no live EKO-02. Physical Elena domain profile contains 19 locally stored EMLs; ordinary user account is not the same as physical ROZ local admin. Dedicated PLS-KUL-01 `Kultura_Podklady` (not central server `Kultura`) holds deployed `Fotografie/ked_robis_s_idiotmi.png`; the accepted central historical corpus has 1,461 files/forest in 16 shares and a distinct protected marker. External VPS/CMS deployment unverified.
