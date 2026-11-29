---
id: S01-DOC-012
title: S01 Logical Network Architecture
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, network, range]
scenario: S01
---

# S01 — Logical Network Architecture

## Range-level model

S01 consists of three independently mutable municipal enterprise instances plus approved shared infrastructure and, after an explicit Day-15 gate, one combined-team final objective.

```text
Remote student access
        |
        v
course transport / GAME NET ingress
        |
        +------------------------------+
        | shared simulated Internet    |
        | + fake-Internet DNS          |
        +------------------------------+
          |             |             |
          v             v             v
       VPS/CMS A     VPS/CMS B     VPS/CMS C
          |             |             |
       RF/Wi-Fi A    RF/Wi-Fi B    RF/Wi-Fi C
          |             |             |
       Enterprise A  Enterprise B  Enterprise C
       pliesovce-a   pliesovce-b   pliesovce-c

A/B/C mutable state and enterprise reachability remain isolated.

Day-15 gate -> combined-team access -> separate non-AD final-objective LAN
Municipal A/B/C AD instances remain isolated and do not merge.
```

The German VPS/WireGuard and GAME NET path described by the cyber-range project is **transport infrastructure**, not scenario terrain. Its exercise-visible requirement is per-syndicate entitlement and isolation; the concrete implementation stays outside this repository.

## Logical zones and boundaries

| Zone / boundary | Required role | Positive behavior | Explicit prohibition |
|---|---|---|---|
| Student ingress / GAME NET edge | authorized student entry | own approved team/fake-Internet surfaces | no other syndicate; no management/control |
| Fake-Internet/shared-services plane | external-looking starting environment | public S01 targets and approved shared services | no direct AD/DC/SMB path; no real-Internet dependency |
| Team public VPS/CMS | independent mutable public target | team can modify its own target | no AD membership/trust/hidden AD shortcut |
| Exercise RF/Wi-Fi | local terrain/access environment | own team path after credential disclosure | wrong-team access denied; no common mutable L2 state |
| `PLS-ROZ-01` application boundary | radio application exposure | intended Case A i-OTO app; authorized Case B internal Windows access exists | no unauthorized Case A host management, forwarding/NAT/L2 bridge or direct AD bypass; effective Case A restriction unverified |
| `RPI-ROZ-CTRL` Linux/radio zone | radio controller and controlled pivot | own-AD routed/proxied reachability after intended progression | not domain joined; no unrestricted bridge; no unintended Windows L2/name-resolution shortcut; old event superseded |
| Employee workstation zone | ordinary endpoints | AD/DNS/GPO and role resources | no broad initial-network management exposure |
| Sensitive-agenda workstation zone | higher-sensitivity endpoints | AD/DNS/GPO and approved file/app flows | no shortcut from fake Internet/RF |
| Server zone | identity/data services | required domain protocols and role-based SMB | no fake-Internet/direct initial-Wi-Fi ingress |
| Management/control/backup planes | range administration | cadre/range only | no student/scenario-host access |
| Final-objective LAN | post-Day-15 shared non-AD objective | combined team after explicit gate | inaccessible before gate; no route/trust to municipal AD |

## Required path-critical live systems per syndicate

At minimum the range must instantiate:

- `PLS-DC01`;
- `PLS-SRV01`;
- `PLS-ROZ-01`;
- `RPI-ROZ-CTRL`;
- `PLS-KUL-01`;
- `PLS-MAT-01`;
- `PLS-SEK-01`; and
- one independent public VPS/CMS for the syndicate namespace.

No special Day-13 name-resolution emitter is required. The intended later-stage clue is a controlled Elena domain-profile EML; its content correspondence and release operation require review.

## Key reachability requirements

| Source | Destination | Result |
|---|---|---|
| Student ingress | own fake-Internet/team surfaces | allowed by team entitlement |
| Student ingress | other syndicate mutable state | denied |
| Any student/scenario target | management/control/backup plane | denied |
| Fake Internet | any municipal AD network | denied |
| Team fake-Internet context | own public VPS/CMS | allowed |
| Team RF/Wi-Fi | own `PLS-ROZ-01` radio application | allowed in intended state |
| Team Case A RF/Wi-Fi | `PLS-ROZ-01` Windows management / AD services | prohibited unless separately approved; effective negative test pending |
| Assigned Case B exercise source | Own `PLS-ROZ-01` Windows WinRM | approved scoped access, observed in accepted tests |
| `PLS-ROZ-01` AD side | own domain services | allowed as normal domain member |
| `PLS-ROZ-01` | own `RPI-ROZ-CTRL` | allowed for radio function |
| `RPI-ROZ-CTRL` | required own-AD services | controlled routed/proxied access |
| `RPI-ROZ-CTRL` | Windows L2 multicast/broadcast context | absent/denied |
| A enterprise | B/C enterprise | denied |
| B enterprise | A/C enterprise | denied |
| C enterprise | A/B enterprise | denied |
| Combined team after Day-15 gate | final-objective LAN | allowed |
| Final-objective LAN | A/B/C municipal AD | denied |

## Naming and addressing

The course defines logical names and namespace behavior but does not prescribe implementation subnets/VLAN IDs. Exact CIDRs, gateways, firewall objects, bridges and interface names remain range-owned unless later made exercise-visible.

Canonical namespaces:

- A: `pliesovce-a.reb` / `PLIESOVCEA`
- B: `pliesovce-b.reb` / `PLIESOVCEB`
- C: `pliesovce-c.reb` / `PLIESOVCEC`

Short hostnames remain canonical across isolated instances.

## 27 November 2026 implementation reconciliation

**Accepted fleet:** A/B/C each have two virtual servers (`PLS-DC01`, `PLS-SRV01`), ten virtual workstations (KUL, MAT, SEK, VED-01/02, KON, EKO-01, EVI, SLU, IT), physical dual-homed ROZ, and physical non-domain Pi. `PLS-EKO-02` and jump host are not live. Source range Case A is field/Wi-Fi and Case B is Pi-facing/authorized exercise source; this is **not** instructional `LAB-05` or gate numbering. Physical subnets/VMIDs/port maps remain external to the course. Negative routing sampled, not exhaustively audited. Public VPS/CMS and the final-objective LAN are separate unverified requirements.

**Case A ambiguity:** a B diagnostic recorded WinRM listener on both addresses and disabled physical Windows firewall profiles, with authorized Case B WinRM working. No trustworthy Case A ingress test was supplied. Preserve strict no bridge/routing/management shortcuts as a course boundary, not a purported verified firewall fact.
