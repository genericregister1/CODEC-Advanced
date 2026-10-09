---
id: S01-DOC-041
title: S01 Human-readable Range Requirements
type: scenario-range-requirements
status: validated
version: "1.0.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-09-23
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
tags: [S01, range-contract, requirements]
scenario: S01
---

# S01 — Human-readable Range Requirements

The normative source is `range-contract.yaml`. This document provides a reviewable grouped view. Requirement IDs are stable and should be referenced by the external range implementation and validation record.

## Requirement set

| ID | Category | Criticality | Requirement | Verification |
|---|---|---|---|---|
| `S01-RC-TOPO-001` | topology | mandatory | Provide exactly three parallel Municipal Treason enterprise instances derived from one canonical logical enterprise design, one for Syndicate A, B, and C. | `inspection-and-inventory-test` |
| `S01-RC-IDENT-001` | identity | mandatory | Use pliesovce-a.reb / PLIESOVCEA, pliesovce-b.reb / PLIESOVCEB, and pliesovce-c.reb / PLIESOVCEC for the three instances; canonical short names and identity design otherwise remain equivalent. | `identity-and-dns-inspection` |
| `S01-RC-ISOL-001` | isolation | mandatory | Before the Day-15 final-objective gate, A/B/C enterprises and mutable team state shall be logically isolated from one another with no cross-team routing, authentication, modification, recovery coupling, or state influence. | `positive-negative-connectivity-and-state-test` |
| `S01-RC-STATE-001` | runtime-state | mandatory | Maintain scenario runtime progress and mutable enterprise state independently for A, B, and C. | `behavior-and-state-comparison-test` |
| `S01-RC-INGRESS-001` | access-control | mandatory | Student ingress shall enforce per-syndicate entitlement to only the assigned S01 surfaces and approved shared services. | `student-role-route-and-service-matrix` |
| `S01-RC-MGMT-001` | management-boundary | mandatory | Management Wi-Fi, hypervisor/orchestration, backup/recovery, and cadre control planes shall be unreachable and non-targetable from student and scenario target networks. | `negative-discovery-routing-and-authentication-test` |
| `S01-RC-SHARED-001` | shared-services | mandatory | Provide approved shared simulated-Internet, fake-DNS, transport and support services without creating an undocumented direct path into municipal AD. | `inspection-and-negative-reachability-test` |
| `S01-RC-SHARED-002` | shared-services | mandatory | Shared infrastructure shall not create unpartitioned student-controlled mutable state before Day 15; any mutable public, RF/radio, release, validation, or progression state shall be independent or strongly partitioned per syndicate. | `state-partition-test` |
| `S01-RC-WEB-001` | public-web | mandatory | Provide one independently mutable Linux-hosted public municipal VPS/CMS for each syndicate namespace, outside AD and reachable through the fake Internet. | `service-health-and-mutable-state-isolation-test` |
| `S01-RC-WEB-002` | public-web | mandatory | A public VPS/CMS shall not be domain joined and shall not expose an undocumented trust, management path, or direct network shortcut into municipal AD. | `configuration-inspection-and-negative-reachability-test` |
| `S01-RC-DNS-001` | dns | mandatory | Provide team-safe external/fake-Internet and internal AD-integrated resolution for each pliesovce-X.reb namespace; external clients shall not receive internal AD SRV/host records and cross-team internal resolution shall not create usable reachability. | `external-internal-dns-answer-matrix` |
| `S01-RC-RF-001` | wireless | mandatory | Provide a common observable municipal RF/terrain environment containing three distinct usable syndicate-local wireless paths. | `approved-field-equipment-discovery-test` |
| `S01-RC-RF-002` | wireless | mandatory | Use distinct A/B/C wireless credentials such that the credential recovered from a team public VPS/CMS enables only that team wireless path and wrong-team use fails. | `team-specific-positive-negative-authentication-test` |
| `S01-RC-RF-003` | wireless | mandatory | Wi-Fi handshake capture / PSK cracking shall not be required for S01 progression and shall not be intentionally configured as a supported bypass of the VPS-derived credential path. | `design-inspection-and-path-rehearsal` |
| `S01-RC-ROZ-001` | radio-workstation | mandatory | PLS-ROZ-01 shall be a domain-joined Windows radio-operator workstation whose syndicate-local Wi-Fi side exposes only the intended radio-control application surface. | `wifi-side-service-matrix` |
| `S01-RC-ROZ-002` | radio-workstation | mandatory | PLS-ROZ-01 shall not forward, NAT, or Layer-2 bridge Wi-Fi traffic into AD and shall not expose unintended SMB, RDP, WinRM, or other Windows-management services from the Wi-Fi side. | `configuration-inspection-and-negative-path-test` |
| `S01-RC-RPI-001` | radio-controller | mandatory | RPI-ROZ-CTRL shall be a non-domain-joined Linux/Raspberry-Pi radio-control system with an independent logical instance per syndicate. | `configuration-inspection` |
| `S01-RC-RPI-002` | radio-controller | mandatory | After the intended radio-control progression, RPI-ROZ-CTRL shall provide controlled routed/proxied reachability to required services in only its owning syndicate AD environment without becoming an unrestricted bridge. | `allowed-service-and-route-matrix` |
| `S01-RC-RPI-003` | radio-controller | mandatory | RPI-ROZ-CTRL shall be outside the Windows Layer-2/multicast context used for the scoped Day-13 name-resolution condition and shall not observe or capture that condition. | `negative-event-observation-test` |
| `S01-RC-LLMNR-001` | credential-transition | mandatory | Provide one deterministic syndicate-local Windows-side LLMNR/NetNTLM condition at the intended later scenario stage. | `stage-gated-behavior-test` |
| `S01-RC-LLMNR-002` | credential-transition | mandatory | LLMNR may remain enabled globally, but the useful Windows-side name-resolution condition shall be stage-gated, syndicate-local, and negative from unrelated segments, the Linux pivot context, and pre-stage student positions. | `pre-stage-and-unrelated-context-negative-test` |
| `S01-RC-HOST-001` | systems | mandatory | Instantiate and keep healthy at minimum PLS-DC01, PLS-SRV01, PLS-ROZ-01, RPI-ROZ-CTRL, PLS-KUL-01, PLS-MAT-01, PLS-SEK-01, and one public VPS/CMS per syndicate. | `inventory-health-and-service-test` |
| `S01-RC-AD-001` | identity-state | mandatory | Implement the canonical single-forest/single-domain AD model, OU/group/share/GPO baseline, and scenario-relevant identity/delegation relationships defined by S01 for each syndicate instance. | `ad-object-and-policy-inspection` |
| `S01-RC-ADCS-001` | identity-security | mandatory | AD CS shall be present only for infrastructure certificate support such as LDAPS and shall not introduce vulnerable certificate templates, ESC-style certificate-abuse paths, or an intended student exploitation route. | `adcs-template-and-ca-security-review` |
| `S01-RC-GPO-001` | identity-security | mandatory | Verify GPO/endpoint hardening for SMBv1, SMB signing posture, LDAP signing/channel binding posture, NTLM posture, local administrator membership, firewall profiles, RDP/WinRM/admin-source restrictions, PowerShell/audit logging, DC spooler posture, and DNS/time controls. | `gpo-and-endpoint-hardening-inspection` |
| `S01-RC-SHARE-001` | scenario-data | mandatory | Before artifact/corpus placement and live delivery, evidence-bearing shares and NTFS paths shall use scenario role/resource groups rather than broad generic write access such as Domain Users Change on normal shares. | `share-and-ntfs-acl-matrix` |
| `S01-RC-DATA-001` | scenario-data | mandatory | Preserve syndicate-local scenario data relationships required by the later path, including limited PLS-KUL-01 state, narrow matrika/archive write state, archive-manager/PLS-SEK-01 state, mayor delegation/data state, and team-scoped public-VPS artifacts. | `acl-content-and-state-inspection` |
| `S01-RC-ACCESS-001` | access-control | mandatory | Suspend all student S01 access throughout Day 9 while M13/M14 run in LAB-05; no student S01 operations or scenario progression may occur during the pause. | `student-role-access-denial-matrix` |
| `S01-RC-STATE-002` | state-preservation | mandatory | Preserve the approved end-of-Day-8 state so Day 10 resumes from an equivalent state with no assumed Day-9 progression. | `pause-resume-rehearsal` |
| `S01-RC-STATE-003` | state-preservation | recommended | Support coherent logical recovery points CP-D08, CP-D10, CP-D11, CP-D12, CP-D13, CP-D14, CP-D15-PREMERGE and CP-D15-POSTMERGE or equivalent validated state markers. | `checkpoint-recovery-rehearsal` |
| `S01-RC-RESET-001` | reset-recovery | mandatory | Provide controlled recovery for service, host, public VPS, one syndicate enterprise, shared-service plane, final-objective environment, and whole-range failure scopes as appropriate. | `fault-and-recovery-rehearsal` |
| `S01-RC-RESET-002` | reset-recovery | mandatory | One-team or one-target recovery shall not alter unaffected syndicate state; shared-service recovery shall restore correct partitioning and final-objective recovery shall not modify municipal AD state. | `before-after-cross-team-state-comparison` |
| `S01-RC-SUPPORT-001` | supporting-services | recommended | Support team-scoped request/release/progression state for cadre/supporting-element interaction without leaking another syndicate status or artifacts. | `team-scoped-workflow-test` |
| `S01-RC-FINAL-001` | final-objective | mandatory | Before the Day-15 gate, the final-objective environment shall be inaccessible to students; after the gate, the combined team shall be able to access one logical shared non-AD objective environment. | `pre-gate-negative-and-post-gate-positive-test` |
| `S01-RC-FINAL-002` | final-objective | mandatory | The final-objective LAN shall contain the required camera/sensor/security-system roles at the level finalized for delivery and shall have no route or trust to any A/B/C municipal AD instance. | `inventory-and-negative-ad-reachability-test` |
| `S01-RC-FINAL-003` | final-objective | mandatory | Day-15 convergence shall change student entitlement to the final-objective environment without creating A↔B↔C AD routing or trust. | `pre-post-gate-isolation-matrix` |
| `S01-RC-VALID-001` | validation | mandatory | Before Phase 2 go/no-go, the selected external range implementation release shall have a recorded result against every mandatory requirement in the bound S01 range-contract version, with any accepted exception explicitly documented. | `validation-record-review` |
| `S01-RC-VALID-002` | validation | mandatory | Validation shall include both positive-path tests and negative-path/isolation tests, plus Day-8→Day-10 continuity and representative recovery rehearsals. | `validation-plan-and-evidence-review` |

## Interpretation rules

- `mandatory` requirements must pass before delivery unless an explicit approved exception is recorded through the delivery-governance process.
- `recommended` requirements are expected for resilient delivery but may be implemented through an equivalent documented mechanism.
- Verification names describe the **evidence class**, not a prescribed tool or command.
- Exact network technology, hypervisor design, snapshot mechanism and infrastructure credentials remain external-range concerns.
- A future change that materially alters an exercise-visible requirement requires contract review/versioning even if the infrastructure implementation can accommodate it silently.

## Pass 2 requirement deltas

The following Pass 2 requirement groups are authoritative for the attack-path and exercise-control layer:

- `S01-RC-WEB-003` / `S01-RC-WEB-004` — Day-10 SQLi to CMS-content path and no VPS-to-AD shortcut.
- `S01-RC-CRED-001` — team Wi-Fi/default-password artifact from `andrej.kovac` to `elena.blazkova`.
- `S01-RC-ROZ-003` / `S01-RC-ROZ-004` — unsafe maintenance panel and `PLS-ROZ-01` Windows-side artifact.
- `S01-RC-RPI-004` / `S01-RC-RPI-005` — pivot allowed-service and negative-shortcut constraints.
- `S01-RC-LLMNR-003` — `zuzana.kustarova` / `PLS-MAT-01` stage-gated Windows-side condition.
- `S01-RC-AD-002` / `S01-RC-AD-003` — IT/admin/service identities and mayor non-protected delegation boundary.
- `S01-RC-VALID-003` — protected domain-compromise marker as primary proof.
- `S01-RC-FINAL-004` / `S01-RC-FINAL-005` — final-objective supported-element service/effect model and Day-16 timebox boundary.

See [[03-pass2-range-deltas|Pass 2 Range Contract Deltas]] for explanatory notes.
