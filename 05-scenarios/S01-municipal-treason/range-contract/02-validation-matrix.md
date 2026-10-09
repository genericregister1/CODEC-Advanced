---
id: S01-DOC-042
title: S01 Range Contract Validation Matrix
type: scenario-range-validation-matrix
status: in-review
version: "0.9.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-08-21
tags: [S01, range-contract, validation]
scenario: S01
---

# S01 — Range Contract Validation Matrix

This matrix defines the evidence expected from a range implementation claiming compatibility with `S01-RANGE-001` v0.2.0. It is intentionally implementation-neutral.

> [!important] Status meaning
> `Pending external validation` is expected at this Pass 1 stage. The course-side contract may mature before the external deployment has completed rehearsal. `1.0.0 validated` requires the bound external implementation to provide evidence for all mandatory requirements.

| Requirement | Verification method | Expected evidence | Delivery gate | Current evidence status |
|---|---|---|---|---|
| `S01-RC-TOPO-001` | inspection-and-inventory-test | inventory/manifests and canonical-instance comparison | Go/no-go | Pending external validation |
| `S01-RC-IDENT-001` | identity-and-dns-inspection | AD/DNS/NetBIOS identity report | Go/no-go | Pending external validation |
| `S01-RC-ISOL-001` | positive-negative-connectivity-and-state-test | positive/negative routing, authentication and state matrix | Go/no-go | Pending external validation |
| `S01-RC-STATE-001` | behavior-and-state-comparison-test | before/after syndicate state comparison | Go/no-go | Pending external validation |
| `S01-RC-INGRESS-001` | student-role-route-and-service-matrix | student-role access/denial record | Go/no-go | Pending external validation |
| `S01-RC-MGMT-001` | negative-discovery-routing-and-authentication-test | negative discovery/routing/authentication evidence | Go/no-go | Pending external validation |
| `S01-RC-SHARED-001` | inspection-and-negative-reachability-test | service behavior and cross-team state comparison | Go/no-go | Pending external validation |
| `S01-RC-SHARED-002` | state-partition-test | service behavior and cross-team state comparison | Go/no-go | Pending external validation |
| `S01-RC-WEB-001` | service-health-and-mutable-state-isolation-test | health/configuration plus independent mutable-marker test | Go/no-go | Pending external validation |
| `S01-RC-WEB-002` | configuration-inspection-and-negative-reachability-test | health/configuration plus independent mutable-marker test | Go/no-go | Pending external validation |
| `S01-RC-DNS-001` | external-internal-dns-answer-matrix | external/internal DNS answer matrix | Go/no-go | Pending external validation |
| `S01-RC-RF-001` | approved-field-equipment-discovery-test | RF discovery and own/wrong-team authentication results | Go/no-go | Pending external validation |
| `S01-RC-RF-002` | team-specific-positive-negative-authentication-test | RF discovery and own/wrong-team authentication results | Go/no-go | Pending external validation |
| `S01-RC-RF-003` | design-inspection-and-path-rehearsal | RF discovery and own/wrong-team authentication results | Go/no-go | Pending external validation |
| `S01-RC-ROZ-001` | wifi-side-service-matrix | Wi-Fi-side service matrix and forwarding negative test | Go/no-go | Pending external validation |
| `S01-RC-ROZ-002` | configuration-inspection-and-negative-path-test | Wi-Fi-side service matrix and forwarding negative test | Go/no-go | Pending external validation |
| `S01-RC-RPI-001` | configuration-inspection | configuration plus allowed/denied route/event matrix | Go/no-go | Pending external validation |
| `S01-RC-RPI-002` | allowed-service-and-route-matrix | configuration plus allowed/denied route/event matrix | Go/no-go | Pending external validation |
| `S01-RC-RPI-003` | negative-event-observation-test | configuration plus allowed/denied route/event matrix | Go/no-go | Pending external validation |
| `S01-RC-LLMNR-001` | stage-gated-behavior-test | stage-gated positive event and pre-stage/other-context negatives | Go/no-go | Pending external validation |
| `S01-RC-LLMNR-002` | pre-stage-and-unrelated-context-negative-test | stage-gated positive event and pre-stage/other-context negatives | Go/no-go | Pending external validation |
| `S01-RC-HOST-001` | inventory-health-and-service-test | path-critical host/service health manifest | Go/no-go | Pending external validation |
| `S01-RC-AD-001` | ad-object-and-policy-inspection | AD object, group, GPO, share and ACL inspection report | Go/no-go | Pending external validation |
| `S01-RC-ADCS-001` | adcs-template-and-ca-security-review | CA role, template, enrollment-permission and ESC-path negative review | Go/no-go | Pending external validation |
| `S01-RC-GPO-001` | gpo-and-endpoint-hardening-inspection | SMB/LDAP/NTLM/local-admin/firewall/remote-management/logging/DC-spooler/DNS-time evidence | Go/no-go | Pending external validation |
| `S01-RC-SHARE-001` | share-and-ntfs-acl-matrix | Share and NTFS ACL matrix proving evidence-bearing paths are narrowed before placement/live delivery | Go/no-go | Pending external validation |
| `S01-RC-DATA-001` | acl-content-and-state-inspection | team-scoped artifact/ACL/state inspection | Go/no-go | Pending external validation |
| `S01-RC-ACCESS-001` | student-role-access-denial-matrix | student-role access/denial record | Go/no-go | Pending external validation |
| `S01-RC-STATE-002` | pause-resume-rehearsal | checkpoint/pause before-after markers and rehearsal log | Go/no-go | Pending external validation |
| `S01-RC-STATE-003` | checkpoint-recovery-rehearsal | checkpoint/pause before-after markers and rehearsal log | Review / resilience | Pending external validation |
| `S01-RC-RESET-001` | fault-and-recovery-rehearsal | fault/recovery log with unaffected-state comparison | Go/no-go | Pending external validation |
| `S01-RC-RESET-002` | before-after-cross-team-state-comparison | fault/recovery log with unaffected-state comparison | Go/no-go | Pending external validation |
| `S01-RC-SUPPORT-001` | team-scoped-workflow-test | team-scoped workflow/release state test | Review / resilience | Pending external validation |
| `S01-RC-FINAL-001` | pre-gate-negative-and-post-gate-positive-test | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | Pending external validation |
| `S01-RC-FINAL-002` | inventory-and-negative-ad-reachability-test | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | Pending external validation |
| `S01-RC-FINAL-003` | pre-post-gate-isolation-matrix | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | Pending external validation |
| `S01-RC-VALID-001` | validation-record-review | signed/approved validation record and evidence index | Go/no-go | Pending external validation |
| `S01-RC-VALID-002` | validation-plan-and-evidence-review | signed/approved validation record and evidence index | Go/no-go | Pending external validation |

## Minimum rehearsal set before validated delivery

Regardless of implementation technology, the final validation package must include:

- A/B/C positive/negative ingress and cross-syndicate isolation tests;
- management/control-plane negative tests;
- fake-Internet-to-AD negative tests;
- independent public-target mutable-state tests;
- split-DNS external/internal answer tests;
- RF/AP discovery plus own/wrong-team authentication tests;
- proof that the VPS-derived credential is the required Wi-Fi route and that handshake cracking is not a required bypass;
- `PLS-ROZ-01` application-only exposure and no-forwarding tests;
- `RPI-ROZ-CTRL` non-domain state, controlled AD reachability, and no-LLMNR-visibility tests;
- deterministic late Windows-side scoped-name-resolution tests plus pre-stage/unrelated-context negatives;
- path-critical host/service health and AD/ACL relationship checks;
- AD CS template/CA safety review proving no ESC-style shortcut path;
- GPO/endpoint hardening inspection for SMB, LDAP, NTLM, local admin, firewall, remote-management, DC spooler, logging, DNS and time controls;
- share/NTFS ACL matrix proving evidence-bearing shares are narrowed before artifact/corpus placement;
- Day-9 access suspension and Day-8→Day-10 pause/resume rehearsal;
- representative one-host, one-target and one-team recovery rehearsal without affecting other teams;
- Day-15 pre-gate isolation, post-gate combined final-objective access and final-LAN-to-AD negative tests; and
- final-objective recovery without municipal AD state change.

## Delivery binding record

The cohort operating POI should bind:

```text
Scenario:                    S01 <approved version>
Range contract:              S01-RANGE-001 <approved version>
Range implementation:        <external implementation release>
Contract validation record:  <approved record/evidence index>
Scenario package build:      <generated package identifier>
```

## Pass 2 validation additions

| Requirement | Validation focus |
|---|---|
| S01-RC-WEB-003 | SQLi-derived admin-only CMS artifact path produces Wi-Fi credential, default-domain clue, and hidden artifact. |
| S01-RC-WEB-004 | Optional VPS OS access has no direct AD route or trust path. |
| S01-RC-CRED-001 | A/B/C artifacts contain correct `PLIES_X`, `Passw0rd!-X`, and `Passw0rd!` values. |
| S01-RC-ROZ-003 | Radio-maintenance panel is stage-gated and exposes only predefined intended actions/material. |
| S01-RC-ROZ-004 | `stupid-colleagues.png`-style artifact is placed and visible only at the intended stage. |
| S01-RC-RPI-004 | Pi pivot allows required AD service classes only for owning syndicate. |
| S01-RC-RPI-005 | Pi position negatively tests for LLMNR/NBNS, mitm6-style shortcuts, cross-syndicate access, direct Wi-Fi-to-AD bypass, and premature Day-13 event. |
| S01-RC-LLMNR-003 | `zuzana.kustarova` / `PLS-MAT-01` event is visible only from approved Windows-side position. |
| S01-RC-AD-002 | `andrej.kovac`, `adm.andrej.kovac`, `svc_backup_ops`, and implemented `GG_IT` naming exist with intended protection/delegation boundaries. |
| S01-RC-AD-003 | Mayor controls the non-protected `svc_backup_ops` intermediate, not a protected DA object directly. |
| S01-RC-VALID-003 | Protected validation marker works and destructive/unrelated proof paths are prohibited. |
| S01-RC-FINAL-004 | Final-objective services/effects rehearse successfully in the separate non-AD environment. |
| S01-RC-FINAL-005 | Final-objective exercise can stop in time for Day-16 reporting, handback, and AAR. |
