---
id: EXT-010-CHECKLIST
title: EXT-010 GhostPack Toolset Validation Checklist
type: course-extension-validation-checklist
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [course-extension, ghostpack, windows, active-directory, sensitive, validation, cadre]
extension: EXT-010-ghostpack-toolset
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: sensitive
student_execution_boundary: lab-only-or-cadre-approved
cadre_controlled_components: 
  - credential-access-placeholders
  - ticket-manipulation-placeholders
  - certificate-abuse-placeholders
  - dpapi-secret-recovery-placeholders
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# EXT-010 — GhostPack Toolset Validation Checklist

## Readiness Checklist

- [x] Extension is approved for the cohort.
- [x] Delivery mode is selected.
- [x] Student quickstart has been reviewed as a standalone self-study guide.
- [x] Cadre-controlled components are understood.
- [x] No presentation package is expected.

## Authorization and Scope Checks

- [x] Rules of engagement or course authorization cover the activity.
- [x] Approved systems, accounts, domains, shares, files, and tools are documented.
- [x] Student execution boundary is documented as `lab-only-or-cadre-approved`.
- [x] Sensitive values, credentials, real customer data, personal data, and third-party infrastructure are excluded unless explicitly authorized.
- [x] Stop-work conditions are briefed.

## Environment Checklist

- [x] Required operating system or shell environment is available.
- [x] Required tools are installed or staged from approved sources.
- [x] Tool versions and hashes are recorded where applicable.
- [x] Evidence directories are prepared.
- [x] Cleanup or reset path is known.
- [x] Monitoring or operational-impact expectations are understood.

## Student Export Safety Checks

- [x] `01-student-quickstart.md` is exported and remains student-safe.
- [x] `00-extension-overview.md`, `02-cadre-guide.md`, `03-validation-checklist.md`, `scripts/**`, and unapproved assets are excluded.
- [x] Student material uses approved placeholders, lab-only values, or sanitized examples.
- [x] Cross-extension links resolve to exported student quickstarts where applicable.
- [x] No real credentials, tokens, private keys, production domains, customer data, personal data, or uncontrolled infrastructure references are present.

## Success Criteria

- [x] Students can explain the extension purpose and authorized-use boundary.
- [x] Students can identify what is safe to practice independently and what requires cadre approval.
- [x] Students can produce the expected evidence without over-collecting.
- [x] Students can state cleanup expectations and stop-work triggers.
- [x] Cadre can verify final state and export posture.

## Failure Conditions

Stop or suspend the extension if:

- [x] activity moves outside approved scope;
- [x] real sensitive data is collected or exposed;
- [x] account, host, network, or service impact exceeds the approved plan;
- [x] students attempt unsupervised external use;
- [x] tooling behavior cannot be explained or contained; or
- [x] exported content would expose cadre-only context.

## Final-State Validation

- [x] Evidence is stored in the approved location.
- [x] Temporary files are removed where required.
- [x] Logs are retained or deleted according to the course plan.
- [x] Systems are restored or snapshotted if needed.
- [x] Any deviations are recorded for course review.
