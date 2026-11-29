---
id: S01-DOC-200
title: S01 Artifact Control
type: scenario-artifact-control-index
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: 2026-08-21
tags:
- S01
- artifacts
- pass4
scenario: S01
---

# S01 Artifact Control

This directory owns the course-side control model for concrete S01 in-world artifacts. It does **not** replace the external range/content repository. It defines what artifacts must exist, where they are placed conceptually, how they are disclosed, and how cadre validate that students found the intended material.

> [!important] Authority boundary
> The CODEC repository defines artifact intent, required content, placement expectations, disclosure controls, and validation checks. The external range/content tooling owns the actual deployed CMS database, mailbox/file placement, generated large archive corpus, range paths, physical storage, and final device implementation.

## Pass 4 scope

Pass 4 adds:

- VPS/CMS artifact specifications and representative text;
- archive/corpus manifest and representative artifact set;
- `stupid-colleagues.png` handling instructions and source reference asset;
- final-objective artifact/control manifest;
- validation marker control;
- content placement expectations;
- review, disclosure, and rehearsal checklists.

## Student disclosure rule

Artifact control files in this directory are cadre/range-reference material. They are not included in student scenario packages. Students encounter student-safe content through the range, controlled release packages, and cadre-approved final-objective tasking.

## Navigation

- [[artifact-control-index|Artifact Control Index]]
- [[content-placement-manifest|Content Placement Manifest]]
- [[vps-cms-artifacts|VPS/CMS Artifacts]]
- [[archive-corpus-manifest|Archive Corpus Manifest]]
- [[representative-archive-artifacts|Representative Archive Artifacts]]
- [[elena-transition-image-instructions|Elena Transition Image Instructions]]
- [[final-objective-artifacts|Final Objective Artifacts]]
- [[validation-marker-control|Validation Marker Control]]

## 27 November 2026 implementation reconciliation

The source reference PNG is unchanged; actual deployed Culture filename is `ked_robis_s_idiotmi.png` on the dedicated PLS-KUL-01 `Kultura_Podklady` SMB share, with source/deployed hash correspondence not attested. New cadence-critical controlled class is **Elena's 19 locally stored physical EMLs per forest**, including the later intended Zuzana clue (PLC-012), not a new export artifact. The central 1,461-file historical v3 subset differs from the original generator counts. Final CMS, RF and FPV/camera clue presence remain unverified. Cadre control index and as-built review hold details; baseline student content must not include them.
