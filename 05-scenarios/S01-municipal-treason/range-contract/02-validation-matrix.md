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

This matrix defines the evidence expected from a range implementation claiming compatibility with `S01-RANGE-001` v0.9.0. It is intentionally implementation-neutral.

> [!important] Status meaning
> ``UNVERIFIED`, `PARTIAL`, `ACCEPTED-SCOPED`, and `DESIGN-ONLY` below describe 27 November evidence, not new executions. The course-side contract may mature before the external deployment has completed rehearsal. `1.0.0 validated` requires the bound external implementation to provide evidence for all mandatory requirements.

| Requirement | Verification method | Expected evidence | Delivery gate | Current evidence status |
|---|---|---|---|---|
| `S01-RC-TOPO-001` | inspection-and-inventory-test | inventory/manifests and canonical-instance comparison | Go/no-go | ACCEPTED-SCOPED: 12 VMs + 2 physical endpoints/forest; external targets excluded |
| `S01-RC-IDENT-001` | identity-and-dns-inspection | AD/DNS/NetBIOS identity report | Go/no-go | VERIFIED: three DNS/NetBIOS labels and independent SIDs |
| `S01-RC-ISOL-001` | positive-negative-connectivity-and-state-test | positive/negative routing, authentication and state matrix | Go/no-go | PARTIAL: sampled cross-forest DC TCP negatives; no exhaustive rule/state test |
| `S01-RC-STATE-001` | behavior-and-state-comparison-test | before/after syndicate state comparison | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-INGRESS-001` | student-role-route-and-service-matrix | student-role access/denial record | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-MGMT-001` | negative-discovery-routing-and-authentication-test | negative discovery/routing/authentication evidence | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-SHARED-001` | inspection-and-negative-reachability-test | service behavior and cross-team state comparison | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-SHARED-002` | state-partition-test | service behavior and cross-team state comparison | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-WEB-001` | service-health-and-mutable-state-isolation-test | health/configuration plus independent mutable-marker test | Go/no-go | UNVERIFIED: independent CMS deployment not supplied |
| `S01-RC-WEB-002` | configuration-inspection-and-negative-reachability-test | health/configuration plus independent mutable-marker test | Go/no-go | UNVERIFIED: external deployment/rehearsal evidence required |
| `S01-RC-DNS-001` | external-internal-dns-answer-matrix | external/internal DNS answer matrix | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-RF-001` | approved-field-equipment-discovery-test | RF discovery and own/wrong-team authentication results | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-RF-002` | team-specific-positive-negative-authentication-test | RF discovery and own/wrong-team authentication results | Go/no-go | UNVERIFIED: wrong-team credentials/association test absent |
| `S01-RC-RF-003` | design-inspection-and-path-rehearsal | RF discovery and own/wrong-team authentication results | Go/no-go | DESIGN-ONLY: requirement retained; no rehearsal evidence |
| `S01-RC-ROZ-001` | case-a-and-case-b-positive-negative-service-matrix | i-OTO Case A app/service matrix and Case B authorized WinRM test; Case A exposure remains unverified | Go/no-go | PARTIAL: i-OTO source/physical ROZ confirmed; Case A exposure unresolved |
| `S01-RC-ROZ-002` | case-a-negative-and-case-b-authorized-service-tests | Case A no-bridge/Windows management negative test and Case B approved source test | Go/no-go | PARTIAL: Case B authorized WinRM confirmed; Case A effective negative untested |
| `S01-RC-RPI-001` | configuration-inspection | configuration plus allowed/denied route/event matrix | Go/no-go | ACCEPTED-SCOPED: three physical non-domain controllers |
| `S01-RC-RPI-002` | allowed-service-and-route-matrix | configuration plus allowed/denied route/event matrix | Go/no-go | PARTIAL: enterprise acceptance does not satisfy full delivery validation |
| `S01-RC-RPI-003` | pi-to-windows-l2-negative-visibility-test | Pi segregation and own-only routes, no unintended Windows multicast/management shortcut; old event superseded | Go/no-go | OPEN: old Day-13 event superseded; negative L2 test pending |
| `S01-RC-LLMNR-001` | mailbox-presence-content-correspondence-and-stage-review | Elena EML presence and owner-reviewed current clue-content correspondence; no automatic stage lock | Go/no-go | OPEN: mailbox file present; current clue-content match waived, owner approval needed |
| `S01-RC-LLMNR-002` | pre-stage-and-unrelated-context-negative-test | Unintended pre-stage and cross-context name-resolution or Windows-management exposure denied | Go/no-go | OPEN: no old event required; unintended exposure matrix pending |
| `S01-RC-HOST-001` | enterprise-inventory-plus-separate-cms-service-test | 12 VMs + 2 physical endpoints/forest accepted; external CMS health independently checked | Go/no-go | PARTIAL: enterprise 12+2 confirmed, public CMS not supplied |
| `S01-RC-AD-001` | documented-ou-group-user-inventory-and-targeted-acl-test | English actual OU/group population, 18 domain accounts, and scoped buildadmin exceptions | Go/no-go | PARTIAL: OU/group history, auth 18/18 per forest; full live memberships pending |
| `S01-RC-ADCS-001` | adcs-template-and-ca-security-review | CA role, template, enrollment-permission and ESC-path negative review | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-GPO-001` | gpo-endpoint-evidence-and-training-exception-review | Posture/audits with tested signing/firewall/WinRM and reused-local-credential exceptions | Go/no-go | PARTIAL: selected posture sampled; training exceptions, full GPO audit pending |
| `S01-RC-SHARE-001` | share-and-ntfs-acl-matrix | Share and NTFS ACL matrix proving evidence-bearing paths are narrowed before placement/live delivery | Go/no-go | ACCEPTED-SCOPED: 16 shares and server ACL parity, not full user access matrix |
| `S01-RC-DATA-001` | targeted-share-mail-ntfs-artifact-content-and-state-matrix | Dedicated Culture, Elena mail, narrow Matrika, marker, deployed subset, and external CMS/content review | Go/no-go | PARTIAL: targeted share/mail access; tiered mission clue coverage pending |
| `S01-RC-ACCESS-001` | student-role-access-denial-matrix | student-role access/denial record | Go/no-go | UNVERIFIED: Day-9 student pause rehearsal absent |
| `S01-RC-STATE-002` | pause-resume-rehearsal | checkpoint/pause before-after markers and rehearsal log | Go/no-go | UNVERIFIED: Day-8-to-Day-10 continuity rehearsal absent |
| `S01-RC-STATE-003` | logical-checkpoint-and-recovery-rehearsal | checkpoint/pause before-after markers and rehearsal log | Review / resilience | PARTIAL: one final baseline/VM, staged checkpoint rehearsal open |
| `S01-RC-RESET-001` | fault-and-recovery-rehearsal | fault/recovery log with unaffected-state comparison | Go/no-go | PARTIAL/WAIVED: 36 OFF snapshots/backups, no integrity/restore exercise |
| `S01-RC-RESET-002` | before-after-cross-team-state-comparison | fault/recovery log with unaffected-state comparison | Go/no-go | PARTIAL/UNVERIFIED: complete requirement-specific evidence pending |
| `S01-RC-SUPPORT-001` | team-scoped-workflow-test | team-scoped workflow/release state test | Review / resilience | UNVERIFIED: external deployment/rehearsal evidence required |
| `S01-RC-FINAL-001` | pre-gate-negative-and-post-gate-positive-test | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | UNVERIFIED: external deployment/rehearsal evidence required |
| `S01-RC-FINAL-002` | inventory-and-negative-ad-reachability-test | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | UNVERIFIED: external deployment/rehearsal evidence required |
| `S01-RC-FINAL-003` | pre-post-gate-isolation-matrix | pre/post gate access matrix, inventory and AD-isolation test | Go/no-go | DESIGN-ONLY: requirement retained; no rehearsal evidence |
| `S01-RC-VALID-001` | validation-record-review | signed/approved validation record and evidence index | Go/no-go | PARTIAL: enterprise accepted, 51-ID signed full contract open |
| `S01-RC-VALID-002` | validation-plan-and-evidence-review | signed/approved validation record and evidence index | Go/no-go | UNVERIFIED: external deployment/rehearsal evidence required |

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
- Elena domain-profile mailbox clue/current-content review and negative Pi/Case A shortcut tests;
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

| Requirement | Verification method | Evidence disposition |
|---|---|---|
| `S01-RC-WEB-003` | `web-state-and-artifact-rehearsal` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-WEB-004` | `negative-reachability-and-trust-test` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-CRED-001` | `artifact-content-and-team-template-inspection` | UNVERIFIED: live CMS clue content and distinct RF credentials missing |
| `S01-RC-RPI-004` | `allowed-service-matrix-test` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-RPI-005` | `pi-wifi-cross-scope-negative-reachability-test` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-ROZ-003` | `app-source-configuration-and-approved-pi-handoff-rehearsal` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-ROZ-004` | `share-read-identity-and-deployed-image-parity-test` | PARTIAL: PNG presence/read confirmed, deployed byte/hash parity pending |
| `S01-RC-LLMNR-003` | `authorized-mailbox-to-matrika-transition-review` | OPEN: new mailbox-to-Matrika transition not rehearsed end-to-end |
| `S01-RC-AD-002` | `identity-and-acl-inspection` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |
| `S01-RC-AD-003` | `protected-object-boundary-and-acl-test` | VERIFIED-SCOPE: six native ACL assertions per forest; no executed reset/replication |
| `S01-RC-VALID-003` | `protected-marker-scope-and-authorized-proof-review` | VERIFIED-SCOPE: svc marker read/no-add; not independently proven domain compromise |
| `S01-RC-FINAL-004` | `final-objective-service-and-effect-rehearsal` | UNVERIFIED: actual facility/effects and camera/location clues deferred |
| `S01-RC-FINAL-005` | `final-day-timebox-and-control-rehearsal` | UNVERIFIED/PARTIAL: delivery-specific evidence still required |

## As-built scope and waivers (27 November 2026)

Domain authentication was 18/18 in each forest; native delegated-object ACL checks were 6/6 in each forest. The authorized `buildadmin` WinRM check was 10/10 B, 10/10 C; A 0/10 using the B/C expected credential was accepted as an inconclusive distinct-secret test, not a failed A configuration. The Elena EML clue-content match was REVIEW/UNVERIFIED and explicitly waived. Physical recovery was operator-confirmed; 36 final virtual OFF snapshots and 36 protected archives were recorded, but full archive-integrity and restore rehearsals were waived. These facts do not close CMS/RF, Day-9, staged release, full AD CS/GPO, final facility, or end-to-end student delivery checks.

Normative contract text uses the same 51 IDs as this matrix; owner approval of superseded `LLMNR-*` wording remains a course governance decision. See [[05-scenarios/S01-municipal-treason/cadre/review-checklists/s01-2026-11-27-as-built-alignment|As-built evidence and open decisions]].
