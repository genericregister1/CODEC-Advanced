---
id: S01-DOC-016
title: S01 Shared Range Services
type: scenario-architecture
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, architecture, shared-services, isolation]
scenario: S01
---

# S01 — Shared Range Services

## Shared-service rule

Shared infrastructure does **not** imply shared mutable scenario state. Before the Day-15 final-objective gate, any student-modifiable or progression-sensitive state must be independently instantiated or strongly partitioned per syndicate.

## Shared service inventory

| Service / plane | Sharing allowed | Required S01 behavior |
|---|---|---|
| German VPS / WireGuard transport | yes | infrastructure transport only; per-team entitlement; no scenario or management shortcut |
| GAME NET ingress | yes | enforce A/B/C access policy and Day-9 suspension |
| Simulated Internet | yes | common external-looking transport without direct municipal AD path |
| Fake-Internet DNS | yes | team-safe public resolution; no internal AD-record leakage or cross-team mutation |
| Public VPS/CMS substrate | physical substrate may be shared | **logical target and mutable state independent per team** |
| Common terrain/RF location | yes | common observable setting but distinct usable A/B/C wireless paths |
| Radio/audio substrate | implementation may share physical facility | radio/controller state independent per syndicate |
| Cadre/support interaction platform | yes | team request/release/progression state independent unless explicitly global |
| Scenario timing/access control | yes | can apply global Day-9 suspension while preserving team state |
| Management Wi-Fi/control/backup | yes | administrative only; no student/scenario-host reachability |
| Final objective | **shared only after Day-15 gate** | one combined-team mutable non-AD environment |

## Split-DNS requirement

Each syndicate uses the same namespace in two logical contexts:

- **external/fake-Internet view:** `pliesovce-X.reb` resolves to that team's public VPS/CMS;
- **internal AD-integrated view:** own `PLS-DC01` hosts AD DNS and the required AD SRV/host records.

External resolution must not disclose internal AD records. Internal A/B/C resolvers must not create usable cross-team name resolution or reachability. Exact split-horizon technology is implementation-owned.

## Wireless credential and state model

All teams may observe the common simulated municipal terrain/RF environment, but each team requires its own usable wireless path. The credential that enables that path is recovered from the team's public VPS/CMS artifact on Day 10.

- credentials are distinct per team;
- own credential works only for own path;
- wrong-team use fails;
- handshake/PSK cracking is not a required access path;
- AP/radio state must not collapse A/B/C into one shared mutable broadcast domain.

## Support/release state

Supporting-element responses, releases and access/effect decisions are syndicate-scoped by default. A team cannot see another team's RFI, release, trigger or progression state unless a later scenario mechanic explicitly declares a shared/global event.

## 27 November 2026 implementation reconciliation

Actual enterprise technical acceptance does not verify three independent public CMS instances, DNS split-view, distinct RF credentials, transport entitlements, staged release or final objective. Some Pi and B/C local administrator secret values were intentionally reused in isolated labs; do not construe this as proven shared trust or as evidence that wrong-team RF association passes. Preserve negative no-management/no-cross-syndicate/no-bridge requirements and verify before course release.
