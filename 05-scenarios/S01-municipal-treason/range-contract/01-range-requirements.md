---
id: S01-DOC-041
title: S01 Human-readable Range Requirements
type: scenario-range-requirements
status: in-review
version: "1.0.1"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-11-29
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
| `S01-RC-ROZ-001` | radio-workstation | mandatory | Provide a domain-joined physical PLS-ROZ-01 with i-OTO Windows Control Suite v2.0.4 as the intended Case A radio-application surface and authorized Case B internal Windows access. Effective Case A Windows-management exposure must be explicitly tested and approved, not presumed app-only. | `case-a-and-case-b-positive-negative-service-matrix` |
| `S01-RC-ROZ-002` | radio-workstation | mandatory | Prohibit PLS-ROZ-01 forwarding, NAT, Layer-2 bridging, unauthorized Case A Windows-management ingress, and direct Wi-Fi-to-AD shortcuts. Scope and validate intentional Case B WinRM Windows access separately; reconcile the observed listener/firewall diagnostic with actual Case A reachability. | `case-a-negative-and-case-b-authorized-service-tests` |
| `S01-RC-RPI-001` | radio-controller | mandatory | RPI-ROZ-CTRL shall be a non-domain-joined Linux/Raspberry-Pi radio-control system with an independent logical instance per syndicate. | `configuration-inspection` |
| `S01-RC-RPI-002` | radio-controller | mandatory | After the intended radio-control progression, RPI-ROZ-CTRL shall provide controlled routed/proxied reachability to required services in only its owning syndicate AD environment without becoming an unrestricted bridge. | `allowed-service-and-route-matrix` |
| `S01-RC-RPI-003` | radio-controller | mandatory | Keep the non-domain Pi outside unintended Windows L2/broadcast and multicast credential-exposure contexts. A Day-13 LLMNR/NetNTLM event is no longer a required S01 transition; negative segmentation tests are still required. | `pi-to-windows-l2-negative-visibility-test` |
| `S01-RC-LLMNR-001` | credential-transition | mandatory | Superseding the former mandatory LLMNR/NetNTLM event, provide a syndicate-local approved later-stage credential clue in the Elena domain-profile EML archive, with evidence of a valid intended relationship to Zuzana Matrika access before course release. Presence alone does not establish current clue-content correspondence. | `mailbox-presence-content-correspondence-and-stage-review` |
| `S01-RC-LLMNR-002` | credential-transition | mandatory | Do not depend on a stage-gated name-resolution event. Control and test unintended LLMNR/NBNS/multicast exposure and premature Windows-management paths from the Pi, initial Wi-Fi, unrelated networks and other syndicates; the approved mailbox disclosure is a cadre-controlled instructional gate, not a proven technical lock. | `pre-stage-and-unrelated-context-negative-test` |
| `S01-RC-HOST-001` | systems | mandatory | Maintain the accepted 12-VM virtual enterprise and two physical endpoints per syndicate, including PLS-DC01, PLS-SRV01, ten virtual workstations, physical PLS-ROZ-01 and physical non-domain Pi. Validate the separately required public VPS/CMS per syndicate independently; no live PLS-EKO-02 or jump host is assumed. | `enterprise-inventory-plus-separate-cms-service-test` |
| `S01-RC-AD-001` | identity-state | mandatory | Maintain the accepted English-rooted OU=Pliesovce directory, historical role/resource-group design, 18 enabled domain-account population and relevant narrow service/delegation relationships. Keep local buildadmin reuse limited to the ten virtual workstations of each forest and distinguish it from domain users; prove active memberships and policies separately. | `documented-ou-group-user-inventory-and-targeted-acl-test` |
| `S01-RC-ADCS-001` | identity-security | mandatory | AD CS shall be present only for infrastructure certificate support such as LDAPS and shall not introduce vulnerable certificate templates, ESC-style certificate-abuse paths, or an intended student exploitation route. | `adcs-template-and-ca-security-review` |
| `S01-RC-GPO-001` | identity-security | mandatory | Verify actual GPO/endpoint posture including SMBv1, signing, LDAP/NTLM, logging, firewall, WinRM and local account policies with intentional exercise exceptions documented. Do not claim production hardening, blanket LAPS/no-reuse, mandatory SMB signing or Case A management isolation based solely on policy names or scoped tests. | `gpo-endpoint-evidence-and-training-exception-review` |
| `S01-RC-SHARE-001` | scenario-data | mandatory | Before artifact/corpus placement and live delivery, evidence-bearing shares and NTFS paths shall use scenario role/resource groups rather than broad generic write access such as Domain Users Change on normal shares. | `share-and-ntfs-acl-matrix` |
| `S01-RC-DATA-001` | scenario-data | mandatory | Preserve the accepted Culture_Podklady clue, Elena physical domain-profile EML, Matrika narrow Modify versus Lucia Read relationship, Lucia Secretariat local-admin context, source-vs-deployed archive subset, delegated service access and separately planned team VPS/mission clues. Validate key clue contents and complete intended evidence tiers before formal release. | `targeted-share-mail-ntfs-artifact-content-and-state-matrix` |
| `S01-RC-ACCESS-001` | access-control | mandatory | Suspend all student S01 access throughout Day 9 while M13/M14 run in LAB-05; no student S01 operations or scenario progression may occur during the pause. | `student-role-access-denial-matrix` |
| `S01-RC-STATE-002` | state-preservation | mandatory | Preserve the approved end-of-Day-8 state so Day 10 resumes from an equivalent state with no assumed Day-9 progression. | `pause-resume-rehearsal` |
| `S01-RC-STATE-003` | state-preservation | recommended | Support the reference logical stage checkpoints CP-D08 through CP-D15-POSTMERGE or equivalent validated state markers. The accepted 27 November recovery baseline is one final OFF snapshot and protected backup per virtual machine, not eight existing per-stage snapshots; actual delivery checkpointing requires separate validation. | `logical-checkpoint-and-recovery-rehearsal` |
| `S01-RC-RESET-001` | reset-recovery | mandatory | Provide controlled recovery for service, host, public VPS, one syndicate enterprise, shared-service plane, final-objective environment, and whole-range failure scopes as appropriate. | `fault-and-recovery-rehearsal` |
| `S01-RC-RESET-002` | reset-recovery | mandatory | One-team or one-target recovery shall not alter unaffected syndicate state; shared- service recovery shall restore correct partitioning and final-objective recovery shall not modify municipal AD state. | `before-after-cross-team-state-comparison` |
| `S01-RC-SUPPORT-001` | supporting-services | recommended | Support team-scoped request/release/progression state for cadre, liaison, and supported-element interaction without leaking another syndicate status or artifacts. | `team-scoped-workflow-test` |
| `S01-RC-FINAL-001` | final-objective | mandatory | Before the Day-15 gate, the final-objective environment shall be inaccessible to students; after the gate, the combined team shall be able to access one logical shared non-AD objective environment. | `pre-gate-negative-and-post-gate-positive-test` |
| `S01-RC-FINAL-002` | final-objective | mandatory | The final-objective LAN shall contain the required camera/sensor/security-system roles at the level finalized for delivery and shall have no route or trust to any A/B/C municipal AD instance. | `inventory-and-negative-ad-reachability-test` |
| `S01-RC-FINAL-003` | final-objective | mandatory | Day-15 convergence shall change student entitlement to the final-objective environment without creating A↔B↔C AD routing or trust. | `pre-post-gate-isolation-matrix` |
| `S01-RC-VALID-001` | validation | mandatory | Before Phase 2 go/no-go, the selected external range implementation release shall have a recorded result against every mandatory requirement in the bound S01 range-contract version, with any accepted exception explicitly documented. | `validation-record-review` |
| `S01-RC-VALID-002` | validation | mandatory | Validation shall include both positive-path tests and negative-path/isolation tests, plus Day-8→Day-10 continuity and representative recovery rehearsals. | `validation-plan-and-evidence-review` |

## Additional normative Pass 2 requirements (full YAML mirror)

| ID | Category | Criticality | Statement | Verification |
|---|---|---|---|---|
| `S01-RC-WEB-003` | public-web | mandatory | Each public VPS/CMS shall support the required scenario state in which SQL-injection-derived application access can lead to admin-only CMS content containing the team Wi-Fi credential, default-domain-password clue, and at least one hidden scenario artifact. OS-level VPS access may exist as optional advanced confirmation but shall not be required for progression. | `web-state-and-artifact-rehearsal` |
| `S01-RC-WEB-004` | public-web | mandatory | Optional VPS operating-system access shall not create any direct route, trust, credential bridge, or management path into the municipal AD environment. | `negative-reachability-and-trust-test` |
| `S01-RC-CRED-001` | credential-state | mandatory | Populate each syndicate public VPS/CMS with a scenario artifact from andrej.kovac to elena.blazkova containing the correct syndicate SSID PLIES_A, PLIES_B, or PLIES_C, the corresponding Wi-Fi password Passw0rd!-A, Passw0rd!-B, or Passw0rd!-C, and the default domain password clue Passw0rd!. | `artifact-content-and-team-template-inspection` |
| `S01-RC-RPI-004` | radio-controller | mandatory | After intended progression, RPI-ROZ-CTRL shall support student pivot/proxy use to required AD services including DNS, LDAP/LDAPS as implemented, Kerberos, SMB, RPC/endpoint services needed for normal AD enumeration, HTTP/HTTPS to internal services if present, and WinRM where intentionally used by the scenario. | `allowed-service-matrix-test` |
| `S01-RC-RPI-005` | radio-controller | mandatory | Test no unintended Pi-side LLMNR/NBNS/IPv6 or other Windows Layer-2 shortcut, no cross-syndicate traffic, no direct Case A Wi-Fi-to-AD bypass and no management-plane reachability. No deterministic Day-13 event is required; retain explicit negative isolation evidence. | `pi-wifi-cross-scope-negative-reachability-test` |
| `S01-RC-ROZ-003` | radio-workstation | mandatory | Implement the i-OTO v2.0.4 / UTRadio s.r.o. control application, its documented Wi-Fi service/maintenance UI and Pi-controller integration. Document and rehearse the separately approved student handoff to Pi access; do not require an unverified legacy SSH-credential-reveal panel. | `app-source-configuration-and-approved-pi-handoff-rehearsal` |
| `S01-RC-ROZ-004` | radio-workstation | mandatory | Maintain the controlled Elena local-administrator clue on PLS-KUL-01 in Kultura_Podklady/Fotografie/ked_robis_s_idiotmi.png. The repository reference asset remains stupid-colleagues.png; verify deployed byte correspondence before asserting binary identity. Distinguish the ROZ local admin from Elena ordinary domain identity, and prevent premature disclosure. | `share-read-identity-and-deployed-image-parity-test` |
| `S01-RC-LLMNR-003` | credential-transition | mandatory | Superseding the planned Zuzana/PLS-MAT-01 name-resolution event, document the Elena domain-profile message clue and the separate Zuzana Matrika inbox rights as the intended Windows-side transition. Validate authorized access, evidence ordering and clue-content consistency before delivery; do not claim a live student progression rehearsal. | `authorized-mailbox-to-matrika-transition-review` |
| `S01-RC-AD-002` | identity-state | mandatory | Represent andrej.kovac as the normal IT administrator identity, GG_IT as the implemented normal IT role group, adm.andrej.kovac as the protected privileged administrator identity, and svc_backup_ops as a non-protected delegated operations/service identity reachable through the mayor delegation chain. | `identity-and-acl-inspection` |
| `S01-RC-AD-003` | identity-state | mandatory | stefan.sykora shall not directly reset or control protected Domain Admin objects; the accepted domain-impact path shall proceed through the non-protected svc_backup_ops service identity or an explicitly approved controlled equivalent. | `protected-object-boundary-and-acl-test` |
| `S01-RC-VALID-003` | validation | mandatory | Provide a protected, per-forest validation marker reachable through the approved delegated service path, or a cadre-approved equivalent proof. Marker readability by svc_backup_ops establishes scoped authorized access, not by itself a demonstrated password reset, credential replication or domain-wide compromise. | `protected-marker-scope-and-authorized-proof-review` |
| `S01-RC-FINAL-004` | final-objective | mandatory | The final objective environment shall support simulated cyber support to a supported element at a guerilla FPV drone production facility, including controlled camera, alarm, lighting, HVAC, sensor, or security-system style effects as selected by implementation. | `final-objective-service-and-effect-rehearsal` |
| `S01-RC-FINAL-005` | final-objective | mandatory | The final objective shall include a hard exercise-control boundary that allows the supported element to control tactical scenario timing while the chief instructor retains course timebox authority for Day-16 reporting, briefing, handback, and AAR. | `final-day-timebox-and-control-rehearsal` |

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
- `S01-RC-ROZ-003` / `S01-RC-ROZ-004` — documented i-OTO maintenance UI and approved Windows clue and `PLS-ROZ-01` Windows-side artifact.
- `S01-RC-RPI-004` / `S01-RC-RPI-005` — pivot allowed-service and negative-shortcut constraints.
- `S01-RC-LLMNR-003` — historical ID retained for the Elena domain-profile EML → Zuzana Matrika transition; no mandatory name-resolution event.
- `S01-RC-AD-002` / `S01-RC-AD-003` — IT/admin/service identities and mayor non-protected delegation boundary.
- `S01-RC-VALID-003` — protected domain-compromise marker as primary proof.
- `S01-RC-FINAL-004` / `S01-RC-FINAL-005` — final-objective supported-element service/effect model and Day-16 timebox boundary.

See [[03-pass2-range-deltas|Pass 2 Range Contract Deltas]] for explanatory notes.
