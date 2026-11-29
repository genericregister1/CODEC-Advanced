---
id: S01-DOC-111
title: S01-AP-006 — Archive Evidence and Delegated Control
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

# S01-AP-006 — Archive Evidence and Delegated Control

## Control summary

Students move from narrow archive/matrika access into broader registratura evidence and the mayor delegation chain.

## Starting condition

S01-ST-090 reached.

## Student-visible observations

Large benign municipal corpus, suspicious procurement/logistics/payment patterns, `nina.d` fragments, guerrilla-linked documents, and wider archive context.

## Cadre-only truth

`lucia.novakova` is the broad archive/secretariat-control user. The mayor is the main culprit, but student-facing proof is assembled from multiple artifacts.

## Intended state transition

S01-ST-090 → S01-ST-100 → S01-ST-110 → S01-ST-120.

## Evidence and reporting hooks

Evidence tiering: background/noise, suspicious pattern, mission-critical evidence. Students preserve facts and hypotheses separately.

## Gates and negative controls

Archive content must not become one single confession. Students should not skip evidence discipline by jumping only to technical compromise.

## Intervention notes

If teams drown in noise, release an intelligence-support cue about document correlation, not a direct answer.

## 27 November 2026 implementation reconciliation

Zuzana may list/read/add in Matrika `Podatelna/Na_vybavenie`; Lucia may list/read but **not add** there, and is local admin on `PLS-SEK-01`. The accepted virtual workstation fleet carries deliberately reusable local `buildadmin` credentials, with A distinct from B/C; this does not demonstrate domain-level access and no final LNK replay or credential extraction was performed. Actual archive has 1,461 historical files/forest in 16 shares, not a completely verified original generator corpus. Tiered mayor/nina.d/final objective clues remain subject to inspection; no assumption of broad Lucia archive write.
