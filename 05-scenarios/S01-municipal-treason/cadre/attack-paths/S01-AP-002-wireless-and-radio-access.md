---
id: S01-DOC-107
title: S01-AP-002 — Wireless and Radio Access
type: scenario-attack-path
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
tags: [S01, attack-paths, pass2]
scenario: S01
---

# S01-AP-002 — Wireless and Radio Access

## Control summary

Students use VPS-derived credentials to access their own syndicate wireless path and reach the radio-control application surface.

## Starting condition

S01-ST-030 reached with correct team credential.

## Student-visible observations

SSID `PLIES_A`, `PLIES_B`, or `PLIES_C`; radio application behavior including music stream/control, benign settings, and an advanced maintenance area.

## Cadre-only truth

`PLS-ROZ-01` is domain joined but the Wi-Fi side exposes only the intended application surface. It does not route, NAT, or bridge into AD.

## Intended state transition

S01-ST-030 → S01-ST-040.

## Evidence and reporting hooks

Proof of correct team Wi-Fi access, radio application reachability, and observation that the app is the intended boundary rather than direct Windows host access.

## Gates and negative controls

Wrong-team Wi-Fi use must fail. Windows management services from Wi-Fi are not part of the path.

## Intervention notes

Range defects in Wi-Fi/authentication are handled by range master; missed artifact reasoning is handled by syndicate cadre contextual clue.

## 27 November 2026 implementation reconciliation

The actual radio system is **i-OTO v2.0.4 / UTRadio s.r.o.**, not Etela. Its visible UI provides Wi-Fi maintenance/control and controller status, but the original planned SSH-access-material reveal was not demonstrated. Case A app-first design remains required; physical Windows Case A management exposure is unresolved, while authorized Case B internal WinRM was tested. Real RF credentials/wrong-team tests remain open. No unrestricted host/AD access is authorized.
