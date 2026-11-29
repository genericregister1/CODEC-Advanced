---
id: S01-DOC-106
title: S01-AP-001 — Public Terrain and Web Staging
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

# S01-AP-001 — Public Terrain and Web Staging

## Control summary

Days 8 and 10 establish the public-web learning anchor. Students move from public reconnaissance and RF awareness to SQLi-derived CMS authenticated content after M13/M14 instruction.

## Starting condition

Day 7 mission order released; Day 8 public URL and simulated location known; Day 9 pause complete before web exploitation resumes.

## Student-visible observations

The public municipal site, benign town content, RF/wireless terrain, and later admin-only CMS content containing the team Wi-Fi credential, default-domain-password clue, and hidden scenario artifacts.

## Cadre-only truth

The public VPS/CMS is outside AD. Optional VPS shell access is non-required and must not create AD reachability.

## Intended state transition

S01-ST-010 → S01-ST-020 → S01-ST-030.

## Evidence and reporting hooks

Recovered SSID/password, default password clue `Passw0rd!`, hidden CMS/VPS artifact, and notes explaining why the public system is not itself AD access.

## Gates and negative controls

Handshake/PSK cracking is not a required or supported bypass. Direct AD route from the VPS is a range defect.

## Intervention notes

If students stall after M13/M14, provide contextual clue toward authenticated CMS content, not the final credential itself unless a controlled fail-forward is approved.

## 27 November 2026 implementation reconciliation

CMS/SQLi/hidden artifact remains **required course design**, but independent live CMS deployment, SQLi access, actual team Wi-Fi clue and artifact contents were not supplied with enterprise technical acceptance. Maintain no public-to-AD shortcut; do not mark web controls PASS or add an exploitation procedure.
