---
id: S01-DOC-012
title: S01 Logical Network Architecture
type: scenario-architecture
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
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
| `PLS-ROZ-01` application boundary | radio application exposure | Wi-Fi reaches intended app; AD side behaves as normal workstation | no Wi-Fi SMB/RDP/WinRM, forwarding/NAT/L2 bridge or direct AD bypass |
| `RPI-ROZ-CTRL` Linux/radio zone | radio controller and controlled pivot | own-AD routed/proxied reachability after intended progression | not domain joined; no unrestricted bridge; no Day-13 LLMNR visibility |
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

A separate Day-13 event-emitter host becomes path-critical only if the deployment cannot generate the required scoped Windows-side condition from the intended existing Windows context.

## Key reachability requirements

| Source | Destination | Result |
|---|---|---|
| Student ingress | own fake-Internet/team surfaces | allowed by team entitlement |
| Student ingress | other syndicate mutable state | denied |
| Any student/scenario target | management/control/backup plane | denied |
| Fake Internet | any municipal AD network | denied |
| Team fake-Internet context | own public VPS/CMS | allowed |
| Team RF/Wi-Fi | own `PLS-ROZ-01` radio application | allowed in intended state |
| Team RF/Wi-Fi | `PLS-ROZ-01` Windows management / AD services | denied |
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

- A: `pliesovce-a.reb` / `PLIESOVCE-A`
- B: `pliesovce-b.reb` / `PLIESOVCE-B`
- C: `pliesovce-c.reb` / `PLIESOVCE-C`

Short hostnames remain canonical across isolated instances.
