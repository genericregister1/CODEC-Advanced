---
id: S01-DOC-203
title: S01 VPS/CMS Artifact Pack
type: scenario-artifact-pack
status: in-review
version: "1.0.1"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-11-29
tags:
- S01
- artifacts
- vps
- cms
- web-phase
scenario: S01
---

# S01 VPS/CMS Artifact Pack

This file defines the required Day-10 VPS/CMS artifact pack. It is cadre/range-reference material and is not released to students as a standalone file.

## Required web-phase boundary

Required student path:

```text
SQLi → CMS admin-only content → recover Wi-Fi credential, default-domain-password clue, and scenario intel
```

VPS shell or OS-level access may exist as an optional advanced confirmation path, but it is **not required** for scenario progression and must not create AD reachability.

## Required artifacts

| Artifact ID | Title | Student-visible after CMS access | Required? | Purpose |
|---|---|---:|---:|---|
| S01-VPS-001 | Wi-Fi/default-password email | yes | yes | Provides own SSID/password and the domain default-password clue. |
| S01-VPS-002 | Hidden CMS proof note | yes | yes | Lets cadre confirm students reached restricted content. |
| S01-VPS-003 | Unpublished event/staff notes | yes | recommended | Adds benign noise and realism. |
| S01-VPS-004 | File-manager/upload listing | yes | recommended | Shows restricted admin-area context. |
| S01-VPS-005 | i-OTO / UTRadio radio-maintenance note | yes | yes | Leads toward the radio-control system without exposing AD. |
| S01-VPS-006 | Suspicious procurement/logistics note | yes | yes | Starts the mayor / guerrilla / FPV component thread. |
| S01-VPS-007+ | Additional benign emails/pages | yes | recommended | At least ten benign/non-critical artifacts should surround the useful material. |

## Exact required Wi-Fi/default-password email template

> [!warning] Cadre/range material
> Render this content into the restricted CMS/VPS artifact set. Do not include it in baseline/scenario-start student packages.

**From:** `andrej.kovac` / IT správca  
**To:** `elena.blazkova`  
**Subject:** Wi-Fi v kancelárii rozhlasu

**Slovak-style in-world text:**

Ahoj Elena,

nastavil som ten Wi-Fi router v kancelárii rozhlasu, ako si pýtala po porade. SSID je `{SSID}` a heslo je `{WIFI_PASSWORD}`.

Pre poriadok: stále si myslím, že používať náš klasický obecný vzor hesla `Passw0rd!` a len k nemu prilepiť koncovku nie je bezpečnostné opatrenie. Starostovi som to povedal, ale trval na tom, že „na obecný rozhlas to stačí“.

Prosím, nech to ostane len pre rozhlas a údržbu systému. Nechcem to potom zasa loviť po celej obci.

Andrej

> [!note] English control summary
> Andrej tells Elena that the radio-office Wi-Fi has been configured. The message gives the syndicate SSID/password, hints that `Passw0rd!` is the general municipal default-password pattern, and references mayor pressure without making the mayor's later culpability obvious.

### Rendered values

| Syndicate | `{SSID}` | `{WIFI_PASSWORD}` |
|---|---|---|
| A | `PLIES_A` | `Passw0rd!-A` |
| B | `PLIES_B` | `Passw0rd!-B` |
| C | `PLIES_C` | `Passw0rd!-C` |

## CMS/admin fixture description

The restricted CMS area should include enough database/admin context for a student to show they reached authenticated content. Do not document exploit payloads in the course repository.

Required fixture characteristics:

- public registration is disabled;
- restricted content is visible only after the web-phase weakness is successfully used;
- the database/admin state contains benign users/pages and the required artifacts above;
- the web phase should be recoverable by range control if the CMS state is broken;
- optional file-upload functionality may exist, but should be described in the course as an unsafe administrative upload/maintenance capability rather than as a required exploitation step.

## Suggested additional benign artifacts

Range/content builders should generate at least ten additional benign artifacts, such as:

- cultural-event announcement draft;
- staff shift note;
- maintenance appointment reminder;
- public-address playlist note;
- municipality homepage draft;
- recycling-collection announcement;
- sports/culture poster upload;
- meeting-room booking note;
- basic CMS usage reminder;
- old press-release draft.

These should add noise and realism without adding new required paths.

## Hidden CMS proof artifact

Use an internal note style, for example a restricted administrative note documenting the date/time of a routine content review. It should be harmless and unique enough for cadre to recognize.

Cadre validation marker: the team can present the hidden proof note, the Wi-Fi/default-password email, and at least one additional restricted artifact.

## 27 November 2026 implementation reconciliation

**Not yet enterprise-verified:** the Day-10 CMS email, SQLi fixture, distinct per-team RF values, wrong-team association and public split-DNS checks remain **planned** until inspected on deployed VPS/CMS/AP. The source template's default password is a clue for **Dana Cútová as the first ordinary domain identity**, not a claim that every account shares it. Do not substitute reused Pi or B/C local administrator secret values for the separate RF requirement. Real operational secrets and hashes never belong in the repository. The intended i-OTO Pi handoff requires owner confirmation and rehearsal.
