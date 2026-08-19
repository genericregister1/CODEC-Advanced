---
id: S01-DOC-010
title: S01 Architecture Control
type: scenario-architecture-index
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [S01, architecture]
scenario: S01
---

# S01 Architecture Control

This directory owns the **exercise-visible logical architecture** of S01. It will be populated after structured design extracts are received.

Expected subjects include:

- organizational model;
- logical network architecture;
- Active Directory / identity model;
- services and applications;
- trust and security boundaries;
- shared-service relationships; and
- student-versus-cadre architecture views.

Do not place Proxmox node/VM IDs, management-plane topology, IaC state, infrastructure credentials, or deployment automation here unless an implementation characteristic itself becomes exercise-visible scenario state.

## Diagram Source

- Mermaid for logical flows and state relationships.
- `.drawio` + `.svg` for complex network/AD/range maps.
- Student and cadre views are reviewed and maintained separately when disclosure differs.
