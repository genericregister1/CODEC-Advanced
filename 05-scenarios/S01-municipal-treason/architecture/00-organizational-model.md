---
id: S01-DOC-011
title: S01 Organizational Model
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, organization]
scenario: S01
---

# S01 — Organizational Model

## Municipal organization

The canonical enterprise represents **Obec Pliešovce / Obecný úrad Pliešovce**, a fictionalized small Slovak municipal government used as the administrative and technical setting for Municipal Treason. It is modeled as a small organization with limited IT staffing but a broad portfolio of citizen-facing, financial, property, cultural, governance, and technical-service responsibilities.

All names supplied by the upstream design are treated as **authoritative fictional S01 identities**. This repository does not research or validate real Pliešovce personnel or infrastructure.

```text
Obec Pliešovce / Obecný úrad
├── Vedenie obce
│   ├── Starosta
│   └── Zástupca starostu
├── Sekretariát starostu
├── Hlavná kontrola
├── Ekonomické oddelenie
├── Dane a poplatky
├── Matrika
├── Evidencia obyvateľstva a budov
├── Stavebné / majetkovo-právne / sociálne agendy
├── Kultúra, obecný rozhlas, mzdy a pokladňa
├── Správa bytov
├── ČOV / kanalizácia / odpadové hospodárstvo
├── Obecné zastupiteľstvo
│   └── Komisie OZ
└── IT správa

Separate from the main AD trust boundary:
├── Obecné lesy Pliešovce s.r.o.
├── INFO KANÁL Pliešovce s.r.o.
└── ZŠ s MŠ Pliešovce
```

## Key scenario identities

| Identity | Municipal role | Canonical technical relevance | Initial disclosure |
|---|---|---|---|
| `stefan.sykora` — Ing. Štefan Sýkora | starosta | leadership identity; specific, narrow service-account reset delegation (not broad AD group-control); not Domain Admin | public role; AD rights discovered later |
| `zuzana.rievajova` — Zuzana Rievajová | deputy mayor / council | leadership technical group; separate fictional council role is not proof of council-group membership | public role |
| `lucia.novakova` — Mgr. Lucia Nováková | secretariat / archive-compatible role | `PLS-SEK-01`; later archive-manager relationship | not path-disclosed at start |
| `andrea.grnacova` — Ing. Andrea Grnáčová | municipal control/audit | controller role and workstation | public role |
| `ivana.pantikova` — Ing. Ivana Pántiková | economics | finance role and `PLS-EKO-01` | public role |
| `dominika.strharska` — Ing. Dominika Strhárska | economics / housing / ČOV | profiles on `PLS-EVI-01` and `PLS-SLU-01`; no live `PLS-EKO-02` | public role |
| `zuzana.kustarova` — Ing. Zuzana Kuštárová | taxes/fees and matrika | `PLS-MAT-01`; narrow archive-write relationship | public role; technical rights later discovered |
| `dana.kristofikova` — Mgr. Dana Krištofíková | resident/building/construction agendas | `PLS-EVI-01` and sensitive-data roles | public role |
| `dana.cutova` — Dana Cútová | culture / wages / cash desk | `PLS-KUL-01`; first regular-user identity required by later scenario logic | public role |
| `vladimir.macko` — Ing. Vladimír Macko | wastewater/sewer/waste services | `PLS-SLU-01` | public role |
| `elena.blazkova` — Elena Blažková | scenario radio operator | primary normal user/local-admin relationship on `PLS-ROZ-01` | technical/organizational discovery only |
| `andrej.kovac` — Andrej Kováč | IT administration | normal IT správca identity; not Domain Admin | later technical discovery |
| `adm.andrej.kovac` | privileged IT administration | separate protected privileged administrator identity | later privileged discovery |
| `svc_backup_ops` | delegated operations/service identity | non-protected service/operations identity used in the late mayor-delegation chain | later technical discovery |

The full nine-member council population and commission/background identities provide realism/noise. Exact non-critical council usernames and commission names may be generated consistently later without affecting Pass 1 architecture.

## Critical municipal processes

S01 uses the following functions because their systems and data create realistic security, evidence, and operational stakes:

- identity and workstation administration;
- municipal finance/economics;
- taxes, fees, and matrika/registry;
- resident/building registry and construction/property agendas;
- council and commission governance;
- culture and municipal radio;
- apartment administration;
- wastewater/sewer/waste services;
- secretariat/official correspondence; and
- IT backup/recovery.

## External relationships

Separate organizations remain outside the municipal AD trust boundary unless a later scenario version explicitly adds a simulated relationship. Their existence may support organizational realism, but S01 v1 does not assume AD trust, shared administration, or automatic student scope.

## Scenario significance

The municipal environment contains citizen/administrative records, financial information, official correspondence, council material, property information, technical-service information, and communications functions. Compromise can therefore affect administrative continuity, the local information environment, and the wider fictional stabilization mission.

## 27 November 2026 implementation reconciliation

Civil posts remain authoritative fictional narrative roles. Actual historical *technical* placement differs: Andrea `Users/Economy` / `GG_Economy` on KON, Ivana `Users/Taxes` / `GG_Taxes` on EKO, Dana Krištofíková `Users/Culture` / `GG_Culture` on EVI, Dominika `Users/Economy` / `GG_Economy` on both EVI and SLU, and Elena `Users/Culture` with `GG_Radio_Operators` on physical ROZ. These are not new civil appointments. Active account count is 18/forest; extra proposed council accounts are not established. The mayor's one narrow `svc_backup_ops` reset ACE and the service's replication group rights are verified as ACLs, not executed control of protected administrators.
