---
id: DOC-002
title: CODEC Advanced Course Changelog
type: changelog
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-19
tags: [changelog, release, governance]
---
# CODEC Advanced Course Changelog

All notable changes to the controlled course repository are recorded here. Pre-release entries describe the development baseline and do not constitute production approval. Production status is controlled by [[00-course/release-information|Release Information]].

> [!note] Chronology basis
> This changelog is organized by the commit dates available in the included Git history. Pre-release entries record the working-tree package or commit baseline used for each course-development workstream.



### 0.9.0 — 2026-08-26 — In-review readiness

- Promoted the `01-program` baseline to `validated` / `1.0.0`.
- Promoted reviewed M00–M03 content and supporting files to `validated` / `1.0.0`.
- Added role-based reviewer, TCOD approval, and release-date metadata to validated content.
- Reconciled programme, module, dependency, reference, and traceability information following validation review.
- Removed obsolete M03 demonstration validation material.
- Confirmed repository metadata and structural validation passes successfully.


## 0.9.0 — 2026-08-21 — In-review readiness

Commit basis: S01 Municipal Treason Pass 6 review/readiness closure after Pass 5 overlay application.

### Changed

- Promoted S01 Municipal Treason to `0.9.0 in-review` and aligned the scenario catalog, scenario manifest, release manifest, and range contract version references.
- Promoted `S01-RANGE-001` to `0.9.0 in-review` for manual review and range-validation evidence collection.
- Reclassified former pre-0.9 blockers into manual review / pre-`1.0.0 validated` gates so no further repository-file authoring blocks the in-review package.
- Added the S01 0.9.0 readiness report, validation evidence index, manual review sign-off template, and review gate register.
- Updated S01 package wording to distinguish repository readiness from external rehearsal, deployed-content evidence, and range-validation evidence.

## 0.9.0 — 2026-08-21 — Pre-release

Commit basis: S01 Municipal Treason Pass 5 readiness review, consistency fixes, and 0.9.0 blocker assessment from the post-Pass-4 scenario baseline.

### Added

- Added the S01 Pass 5 readiness report and explicit `0.9.0 in-review` blocker list under the S01 review-checklists area.
- Added scenario metadata recording the Pass 5 readiness state and remaining pre-review blockers.

### Changed

- Promoted S01 from `0.5.0` to `0.6.0` draft while keeping `S01-RANGE-001` at `0.3.0`.
- Replaced remaining S01 IT identity placeholders with the established `andrej.kovac`, `adm.andrej.kovac`, and `svc_backup_ops` identity model.
- Corrected the stale program reference to the old `S01-scenario-name` scaffold.
- Normalized S01 wording around supported-element coordination and exercise-control roles.
- Reworded the radio-to-Pi transition as an unsafe maintenance/admin control-panel path rather than generic shell wording.
- Added explicit student-release operating guidance for staged scheduled/triggered artifacts.

### Review outcome

- Determined that S01 remains `draft` and should not advance to `0.9.0 in-review` until end-to-end rehearsal, range-contract validation evidence, deployed content-placement evidence, final-objective validation, staged-release rehearsal, leak-check sign-off, and formal review sign-off are complete.


## 0.9.0 — 2026-08-21 — Pre-release

Commit basis: S01 Municipal Treason Pass 4 artifact, content-placement, and validation-readiness integration from the post-Pass-3 scenario baseline and approved course-owner artifact decisions.

### Added

- Added the S01 artifact-control directory with artifact index, content placement manifest, VPS/CMS artifact pack, archive corpus manifest, representative archive artifacts, Elena transition image instructions, final-objective artifact controls, and domain validation marker controls.
- Added `stupid-colleagues.png` as the controlled reference asset for the `dana.cutova` to `elena.blazkova` / `PLS-ROZ-01` transition.
- Added cadre review checklists for disclosure leakage, student-release QA, pre-delivery validation, scenario rehearsal, and Pass 4 readiness.
- Added supported-element message examples using course-run-specific placeholders and no real unit names.

### Changed

- Promoted S01 from `0.4.0` to `0.5.0` draft while keeping `S01-RANGE-001` at `0.3.0`.
- Established Etela as the in-world radio-control system name supplied by the fictional Tele-hlas s.r.o. vendor.
- Moved Wi-Fi/default-password email control from direct student release to range/CMS artifact placement: students recover the credential inside the assigned CMS/VPS rather than receiving it as a generated package artifact.
- Updated S01 evidence opportunities and scenario navigation to reflect Pass 4 artifact and validation-readiness controls.

### Security and export controls

- Kept artifact-control files cadre/range-facing and excluded from student export.
- Preserved the protected validation marker as the primary domain-compromise proof and retained stronger proof only as cadre-adjudicated equivalent/advanced evidence.
- Added disclosure checks for early Wi-Fi/default-password leakage, mayor culpability, final-objective details, validation marker location, and attack-path/control-file exposure.


## 0.9.0 — 2026-08-20 — Pre-release

Commit basis: S01 Municipal Treason Pass 3 student-release integration from the post-Pass-2 scenario baseline and approved course-owner disclosure decisions.

### Added

- Added the first controlled S01 student release set, including baseline, scenario-start, scheduled, triggered, on-request, syndicate-specific, and reporting materials.
- Added student-facing mission order, ROE reminder, Day-8 start instructions, Day-9 pause notice, Day-10 return tasking, Day-15 final-objective brief, closeout tasking, and reporting/evidence templates.
- Added triggered VPS/CMS artifact templates for the Wi-Fi/default-password email, hidden CMS proof artifact, unpublished page drafts, file-manager note, radio maintenance note, procurement/logistics lead, and benign staff/event noise material.
- Added A/B/C syndicate-specific Wi-Fi credential artifacts using `PLIES_A/B/C` and `Passw0rd!-A/B/C`.
- Added on-request templates for RFI, access request, effect request, supported-element coordination, and range-support issue reporting.
- Added a student artifact-control manifest documenting generated/placeheld artifact classes and remaining externally generated corpora.

### Changed

- Promoted S01 from `0.3.0` to `0.4.0` draft while keeping `S01-RANGE-001` at `0.3.0`.
- Populated `student/release-manifest.yaml` with enabled scenario-release artifacts and syndicate-specific release mappings.
- Established student disclosure boundaries for mission start, Day-8 RF observation, Day-9 pause, Day-10 web return, triggered VPS/CMS artifacts, Day-15 final-objective release, and final reporting.

### Security and export controls

- Kept S01 excluded from the generic student export and used `export: generated` for all student-facing scenario materials.
- Withheld cadre architecture diagrams, attack paths, inject-control logic, mayor culpability, internal AD topology, final-objective details, and path-critical identities from early student releases.
- Preserved the required VPS-derived Wi-Fi credential path and avoided releasing Wi-Fi credentials before the triggered VPS/CMS artifact.


## 0.9.0 — 2026-08-20 — Pre-release

Commit basis: S01 Municipal Treason Pass 2 attack-path and exercise-control integration from the post-Pass-1 repository baseline and approved course-owner decisions.

### Added

- Added S01 Pass 2 cadre-control, master-state, delivery-model, daily-control, and closeout-control files.
- Added eight S01 attack-path control files plus an attack-path map covering public/VPS staging, Wi-Fi/radio access, non-domain Pi pivot, AD discovery, scoped Windows-side credential transition, archive evidence, protected domain validation, and Day-15 final objective.
- Added the S01 inject-control matrix and twelve inject-control files for mission start, pause/resume, web return, radio/Pi progression, archive support, scoped event arming, domain validation, final-objective release, and closeout.
- Added supported-element/control role cards for chief instructor, range master, liaison, supported element, and intelligence support.
- Added the S01 intervention playbook and scenario-specific assessment objective/evidence mapping.
- Added Pass 2 range-contract deltas for VPS/CMS artifact behavior, credential templating, radio maintenance panel, Pi allowed-service/negative-shortcut tests, `zuzana.kustarova` scoped Windows-side event, mayor non-protected delegation chain, protected validation marker, and final-objective timebox.

### Changed

- Promoted S01 and `S01-RANGE-001` manifests from `0.2.0` to `0.3.0` draft while retaining Pass 1 architecture as fixed authority.
- Normalized S01 terminology to supported element for the SOF/raid element receiving student cyber support.
- Established SQL injection to admin-only CMS content as the required Day-10 public-web path, with VPS shell access optional and non-required.
- Fixed Wi-Fi and credential artifacts as `PLIES_A/B/C`, `Passw0rd!-A/B/C`, and the default-domain-password clue `Passw0rd!`.
- Established the official domain-impact proof model as a protected validation marker or cadre-approved equivalent, avoiding credential-database extraction as the sole required proof.

### Security and export controls

- Kept Pass 2 files cadre-only and excluded from generic student export.
- Preserved A/B/C municipal AD isolation, no Day-15 AD merge, no direct public-VPS-to-AD route, no Pi LLMNR visibility, and no direct mayor control of protected Domain Admin objects.

## 0.9.0 — 2026-08-19 — Pre-release

Commit basis: Phase 2 scenario-framework workstream from the latest repository baseline and approved S01 architecture decisions.

### Added

- Added the Option-3 scenario package architecture with explicit package control, architecture, controlled student-release, cadre, range-contract, and scenario-assessment lanes.
- Added a detailed range-contract governance model and initial `S01-RANGE-001` contract for the three parallel S01 enterprise instances, shared-service boundary, isolation requirements, Day 9 access suspension/state preservation, and validation binding.
- Added machine-readable scenario, range-contract, and student-release schemas and the initial S01 control manifests.
- Added a separate fail-closed scenario student-release generator and scenario export configuration.
- Integrated the authoritative S01 Municipal Treason Pass 1 design basis, including organizational, logical network, AD/identity, services, security-boundary, shared-service, state-continuity, and source-authority documentation.
- Expanded `S01-RANGE-001` into a requirement-level contract with stable IDs covering public web, RF/Wi-Fi, radio workstation, non-domain Linux pivot, scoped Windows-side name-resolution state, recovery, final-objective convergence, and validation evidence.
- Added the S01 range-contract validation matrix and six editable cadre architecture diagrams with SVG renders.

### Changed

- Reworked `05-scenarios` from the legacy five-file scaffold to a multi-scenario design authority that remains separate from the external cyber-range deployment repository.
- Defined S01 v1 for exactly three syndicates using `pliesovce-a.reb`, `pliesovce-b.reb`, and `pliesovce-c.reb`, with identical canonical enterprise design and logically isolated runtime instances.
- Fixed the Municipal Treason Pass 1 path boundaries: `RPI-ROZ-CTRL` is non-domain with controlled own-AD pivot reachability, `PLS-ROZ-01` exposes only the radio application from Wi-Fi, and the late name-resolution condition is syndicate-local and Windows-side.
- Superseded required Wi-Fi handshake/PSK cracking; the Day-10 team VPS/CMS artifact is the authoritative source of the syndicate Wi-Fi credential.
- Defined Day-15 convergence as combined-team access to a separate non-AD final objective while all three municipal AD instances remain isolated.
- Corrected the reference Day 9 model so student access to the Phase 2 scenario remains suspended for the entire M13/M14 LAB-05 day; Day 10 resumes from the preserved end-of-Day-8 state.
- Added POI binding fields for scenario version, range contract/version, external range implementation release, range-contract validation record, and scenario student-package build identifier.
- Hardened the generic student exporter so `05-scenarios` can never enter the baseline course student package through frontmatter alone.

### Security and export controls

- Established `export: generated` as the scenario student-material boundary and an explicit release manifest for baseline, scenario-start, scheduled, triggered, on-request, and syndicate-specific releases.
- Kept infrastructure administrative secrets, Proxmox/IaC implementation detail, and management-plane configuration outside the course repository.
- Established no cross-syndicate side effects as the default shared-service contract and syndicate-local runtime scope as the default for attack paths and injects.

## 0.9.0 — 2026-08-18 — Pre-release

Commit basis: M13 web-enumeration workstream from the uploaded English enumeration source package, the missing alive-domain source file, and the latest LAB-05/M14 repository baseline.

### Added

- Added full M13 Web Application Enumeration module content at `0.9.0 in-review` for the four-hour Day 9 instructional-pause block.
- Added M13 instructor-led delivery for LAB-05 route/health validation, HTTP service liveness, domain/subdomain concepts, legal-scope public demo controls, technology identification, Burp mapping, endpoint discovery, optional screenshotting, and the M14 handoff packet.
- Added a full M13 reveal.js presentation package aligned to the four-hour delivery allocation.

### Changed

- Mapped M13 to LAB-05 as the approved web-enumeration environment and direct prerequisite handoff for M14.
- Updated LAB-05 documentation to support both M13 enumeration and M14 vulnerability validation while keeping backend and MySQL internal-only in the student-facing model.
- Updated program documentation, traceability, module catalog, module sequence, POI, lab index, root README, and export guidance from “M13 scaffold pending” to “M13 0.9.0 in-review.”
- Updated M14 linkage text so M14 consumes the M13 handoff packet as the normal path.

### Security and export controls

- Kept student-facing M13 materials spoiler-safe: no seed credentials, seed share codes, complete expected endpoint answer key, or vulnerability findings.
- Restricted public-domain/subdomain practice to cadre-selected legal-scope demonstrations only.
- Kept broad recon automation frameworks reference-only for M13 LAB-05 delivery.

## 0.9.0 — 2026-08-17 — Pre-release

Commit basis: M14/LAB-05 web application workstream from the uploaded repository package and BH web source package.

### Added

- Added LAB-05 FailSafe as the approved M14 web-application lab environment using a dedicated Debian 12 VM on `10.10.9.0/24`.
- Added the English-only FailSafe Docker Compose application source under `03-labs/LAB-05-web-app/scripts/failsafe/` as cadre-only material.
- Added M14 SQL injection, XSS with local Kali capture, optional authentication weakness checks, IDOR, evidence, remediation, and concept-only command injection/file upload/XXE coverage.
- Added a fuller M14 reveal.js presentation package aligned to the four-hour delivery allocation.

### Changed

- Promoted M14 from `0.1.0 draft` to `0.9.0 in-review` and mapped it to LAB-05.
- Promoted LAB-05 from scaffold to `0.9.0 in-review` for M14 while keeping M13 scaffolded for a later workstream.
- Updated program, traceability, lab index, lab home, root README, and lab export guidance to reflect LAB-05 approval for M14.
- Replaced public XSS capture dependency with a local Kali listener workflow while retaining public callback services as conceptual examples only.
- Modified the FailSafe Docker Compose baseline so MySQL is internal-only and the normal student API path uses the frontend `/api` reverse proxy.
- Consolidated the authoritative M14 step-by-step exploit walkthroughs into the cadre-only M14 instructor guide instead of relying on `scripts/failsafe/labs/` instructional markdown.

### Fixed

- Removed/omitted Slovak and non-English duplicate source files from the integrated LAB-05 package.
- Removed upstream-style standalone `scripts/failsafe/labs/` instructional guides from the changed-files package to keep LAB-05 consistent with other course labs.
- Expanded the M14 instructor guide with lab-specific SQLi, hash cracking, local XSS capture, optional authentication, and IDOR step-by-step procedures and expected instructor cues.
- Preserved spoiler-free student material by excluding seed credentials, seed share codes, precomputed hashes, app source, setup, validation, and solution material from student exports.

## 0.9.0 — 2026-08-17 — Pre-release

Commit basis: course extensions expansion workstream from the uploaded repository package and EXT-tool-pack source package.

### Added

- Added `EXT-004-building-custom-wordlists` through `EXT-011-living-off-the-land-windows-native` as in-review course extensions with overview, standalone student quickstart, cadre guide, validation checklist, asset rules, and script rules.
- Added sensitive-extension delivery boundaries for `EXT-005-password-spraying`, `EXT-007-inveigh`, and `EXT-010-ghostpack-toolset`.
- Added explicit standalone self-study metadata to the new extension quickstarts, including delivery requirement, student self-study posture, presentation requirement, sensitivity, execution boundary, and cadre-controlled components.

### Changed

- Updated course-extension README and extension index to recognize optional extensions as detailed student self-study materials even when not delivered live.
- Normalized extension IDs, headings, titles, and cross-extension links to the filename-derived canonical repository identifiers.
- Updated the student export home page so optional course extensions EXT-001 through EXT-011 are visible to students.

### Fixed

- Preserved GhostPack reviewer-boundary callouts and `<NOT SAFE FOR WORK>` placeholders in both student and cadre context to prevent accidental unsafe expansion during manual review.
- Kept the no-presentation requirement for course extensions unchanged.

## 0.9.0 — 2026-08-14 — Pre-release

Commit basis: course extensions workstream from the uploaded repository package.

### Added

- Created the `06-resources/course-extensions/` lane for optional course add-ons that are not modules, labs, assessment dependencies, or guaranteed delivery content.
- Added `EXT-001-croc` as an in-review course extension with overview, student quickstart, cadre guide, validation checklist, asset rules, and script rules.
- Added `EXT-002-wormhole` as an in-review course extension with overview, student quickstart, cadre guide, validation checklist, asset rules, and script rules.
- Added `EXT-003-dns-exfil` as an in-review course extension with overview, student quickstart, cadre guide, validation checklist, asset rules, and script rules.
- Added explicit student/cadre separation for course extensions, with student export limited to quickstarts and approved student assets.

### Changed

- Updated `06-resources/README.md` and the root repository README to recognize optional course extensions under shared resources without adding module or lab dependencies.
- Updated student export tooling to include extension student quickstarts through frontmatter and support future files under `assets/approved-student-assets/`.
- Updated vault validation tooling to verify required course-extension files and enforce extension export boundaries.

### Fixed

- Preserved the no-presentation requirement for course extensions while keeping presentation validation unchanged.

## 0.9.0 — 2026-08-12 — Pre-release

Commit basis: current `03-labs` reconciliation workstream after `f2c63b8`, amended with LAB-03 VM-inventory corrections.

### Added

- Added the `LAB-05-web-app` scaffold as a `0.1.0` draft placeholder for the future M13/M14 web-application workstream.
- Added lab-specific `scripts/` directories and README files for LAB-01 through LAB-04 to reserve clear locations for lab deployment, setup automation, validation support, and reset helpers.
- Added LAB-03 printer-emulator support material for the `los-printer` VM, including LOSPOLLOS-normalized deployment notes, Linux setup material, and domain-controller setup support.
- Added the LAB-03 M11 pivot-support script placeholder and README for the future Debian pivot-target setup automation.
- Added `03-labs/shared/README.md` and `03-labs/shared/scripts/README.md` to clarify that shared lab content is reserved for cross-lab automation and operational support, not student cheat sheets.

### Changed

- Promoted and reconciled the `03-labs` baseline toward `0.9.0` in-review for LAB-01 through LAB-04 while keeping LAB-05 as a draft-only scaffold.
- Reworked `03-labs/README.md`, `lab-index.md`, and lab export metadata to align with the current module sequence, lab ownership model, student/cadre separation, and export boundaries.
- Moved common cheat sheets from `03-labs/shared/common-cheatsheets/` into `06-resources/shared-quick-reference/common-cheatsheets/` and updated resource navigation and export handling accordingly.
- Updated LAB-01 through LAB-04 documentation for current lab identity data, fixed Kali `.1` source addressing, placeholder download/checksum handling, and consistent `TCOD` owner metadata.
- Updated LAB-03 to include the permanent `los-printer` VM and M11 pivot topology, including both LAB-03 primary and internal `lab03` IPv4 addresses for `hermanos-dc`.
- Updated LAB-04 naming consistency around `COM-DC01`, `temps-commission.local`, and `TEMPS-COMMISSIO` while preserving the spoiler-free student start model.

### Fixed

- Corrected stale LAB-03 lab-index appliance names and integrity-table entries that incorrectly referenced LAB-04 COM systems.
- Removed the lab-local cheat-sheet scope conflict by relocating reusable student references into the course-wide resources area.
- Repaired approved module-facing student export links without exposing cadre-only guides, validation checklists, instructor checks, or solution material.
- Restored student package export reliability for the markdown-only profile after the lab/resource/module-link reconciliation.
- Corrected LAB-03 topology tables so `los-printer` is represented in the VM inventory and `hermanos-dc` shows both required IPv4 addresses.

## 0.9.0 — 2026-08-11 — Pre-release

Commit basis: current M01 working-tree update package after `309ab5e`.

### Added

- Fully developed M01 Information Gathering as a `0.9.0` in-review module with a 90-minute allocation and CO-02 as the primary course-objective mapping.
- Added M01 module overview, instructor guide, student notes, no-dedicated-lab integration, instructor checks, references, compact Reveal.js presentation package, and module asset documentation.
- Added source-screenshot assets for M01 under the module asset tree, retaining the owner-approved manual review and sanitization requirement before `1.0.0` release.
- Added placeholder image records for missing source-note references so manual review can replace them without breaking the asset inventory.
- Added a course-wide Markdown Google search-operator reference under `06-resources/shared-quick-reference/`, converted from the supplied PDF source while omitting raw PDF retention from the repository.

### Changed

- Updated M01 from scaffold maturity to `0.9.0` in-review while preserving the no-dedicated-internal-lab model and the approved public-resource boundary.
- Established `zonetransfer.me` as the approved DNS resource for the M01 DNS-only student evidence activity and authorized AXFR demonstration.
- Compressed browser environment and research-hygiene content into a concise operating-discipline block with browser-neutral guidance.
- Included ADINT, commercial advertising-data exposure, physical OSINT, social OSINT, breach exposure, Google dorking, public indexes, and technology fingerprinting as bounded educational content with placeholder or sanitization handling where required.
- Updated module catalog, module sequence, course traceability, M02/M03 handoff language, M12 dependency wording, and shared quick-reference indexing to reflect M01 completion.

### Fixed

- Removed stale repository wording that treated M01 as unfinished while keeping M01 operationally non-blocking for M02/M03 when instructor-supplied context is used.
- Reworked the root changelog so development history follows the actual daily Git chronology and includes the M01 update.

## 0.9.0 — 2026-08-08 — Pre-release

Commit basis: `309ab5e`.

### Added

- Fully developed M12 Final Practical: Phase 1 as a `0.9.0` in-review final-practical module with an eight-hour maximum allocation.
- Added M12 student notes, instructor guide, LAB-04 integration, instructor checks, references, compact practical briefing/debrief Reveal.js package, and module asset authority notes.
- Added the authoritative Phase 1 final-practical assessment package under `04-assessments/phase-1-final-practical/`, including the student brief, minimal report template, instructor control material, hint ladder, milestone matrix, non-numerical rubric, and completion checklist.

### Changed

- Renamed the displayed M12 title to **M12 — Final Practical: Phase 1** while retaining “Active Directory full mission profile” as the module description.
- Associated M12 with LAB-04 as the Phase 1 final practical environment using the approved host-only target-network model.
- Updated course overview, assessment strategy, glossary, program README, module catalog, module sequence, program of instruction, traceability matrix, LAB-04 overview, LAB-04 quick reference, LAB-04 validation checklist, and changelog alignment for M12.
- Reworked LAB-04 student-facing support material so students receive scope, troubleshooting, evidence, and stop-condition guidance without target IPs, credentials, hostnames, or expected attack-chain details.

### Fixed

- Preserved the Complete/Incomplete outcome model while adding performance-band indicators and mandatory safety/scope pass/fail control for the final practical.
- Added milestone and instructor-check assets to reduce avoidable blocking during the eight-hour M12 execution window.

## 0.9.0 — 2026-08-07 — Pre-release

Commit basis: `c58179d`, `9a4d5b9`, `2d429ce`.

### Added

- Fully developed M10 Additional AD Attacks as a `0.9.0` in-review module with the authoritative 120-minute allocation.
- Added M10 module overview, instructor guide, student notes, LAB-03 integration, instructor checks, references, fallback-output guidance, optional patch-state triage material, and compact Reveal.js presentation package.
- Established M10 AD CS ESC1 as a controlled identity-trust case study with approved placeholder-governed requester, enrollment-group, template, validation, comparison, and certificate-material handling.
- Fully developed M11 Pivoting and Persistence as a `0.9.0` in-review module with the authoritative 120-minute allocation.
- Added M11 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, references, evidence template, fallback-output map, persistence demonstration flow, placeholder-wrapped creator script record, and compact Reveal.js presentation package.
- Added LAB-03 M11 internal-only Debian pivot-target references, the validation endpoint model, expected health indicator, route-validation expectations, and threaded web package requirement.

### Changed

- Revised CO-11 to align with AD CS ESC1 controlled validation plus patch-state awareness instead of legacy exploit-demonstration language.
- Updated M10 catalog, traceability, POI wording, module-sequence control notes, glossary, LAB-03 validation checklist, and LAB-03 M10 boundary controls.
- Renamed M11 from the scaffolded post-exploitation concept to **M11 — Pivoting and Persistence** and updated program, sequence, catalog, traceability, adjacent module handoffs, glossary, and LAB-03 references.
- Revised CO-12 to emphasize controlled pivoting, proxying, forwarding, persistence awareness, cleanup, restoration, smallest approved validation, and final-state documentation.
- Established Ligolo-ng single-hop route-based pivoting as the required M11 student-follow practical, with proxychains/Chisel SOCKS and Windows portproxy retained as instructor quick demonstrations.
- Preserved persistence as instructor-directed awareness content only, with placeholder-governed assets and no student-authored persistence technique lab.
- Normalized module navigation links and related template references affected by the M11 rename and module-folder transition.

### Fixed

- Removed the previous M11 post-exploitation scaffold content and replaced it with the approved pivoting-and-persistence module structure.
- Added explicit M10 and M11 stop conditions to prevent boundary drift into unrelated exploitation, persistence reuse, unrestricted internal scanning, stealth, evasion, data exfiltration, or uncontrolled post-exploitation.

## 0.9.0 — 2026-08-06 — Pre-release

Commit basis: `0873407`.

### Added

- Fully developed M09 AD Domain Compromise as a `0.9.0` in-review module with the authoritative 180-minute allocation.
- Added M09 module overview, instructor guide, student notes, LAB-03 integration, instructor checks, references, evidence worksheet, fallback-output map, diskshadow placeholder template, and compact Reveal.js presentation package.
- Added placeholder-governed student and instructor material for domain-level impact, controlled material handling, validation workflows, evidence collection, and M10 transition.

### Changed

- Established the M08 handoff model for M09 using the tracked account state on the approved LAB-03 domain controller, with cadre-only fallback handling for lab drift or incomplete prerequisite state.
- Updated the module catalog, course traceability matrix, glossary, LAB-03 quick reference, LAB-03 validation checklist, improvement backlog, and changelog for M09 `0.9.0` in-review status.
- Kept tooling variants, detection notes, and platform comparisons as short awareness, demonstration, optional, or reference-only material rather than expanding the assessed M09 workflow.

### Fixed

- Preserved the M09 operational boundary by stopping at controlled validation, evidence review, and M10 handoff.
- Added evidence expectations, fallback-output guidance, troubleshooting decisions, readiness checks, stop-work boundaries, and downstream handoff criteria.

## 0.9.0 — 2026-08-05 — Pre-release

Commit basis: `77142dd`, `d285b03`.

### Added

- Fully developed M07 AD Post-Compromise Enumeration as a `0.9.0` in-review module with a 60-minute concept block and 120-minute LAB-03 practical.
- Added M07 module overview, instructor guide, student notes, LAB-03 integration, instructor checks, references, Reveal.js presentation package, sanitized diagrams, student-safe evidence and M08 handoff templates, ldapdomaindump output map, BloodHound output map, and cadre-only fallback notes.
- Established BloodHound CE-compatible collection using `bloodhound-ce-python`, with NXC BloodHound collection and SharpHound CE positioned as instructor demonstrations or optional expansion.
- Fully developed M08 AD Post-Compromise Attacks as a `0.9.0` in-review module with the authoritative 270-minute allocation.
- Added M08 module overview, instructor guide, student notes, LAB-03 integration, instructor checks, references, evidence worksheet, fallback handling, troubleshooting guidance, reset guidance, M09 handoff model, and Reveal.js presentation package.
- Added LAB-03 M08 quick-reference support for evidence folders, pass-style attack syntax patterns, Kerberoasting recording expectations, and student-safe post-compromise evidence handling.

### Changed

- Made NXC the primary M07 student-facing domain-enumeration workflow, with Impacket, NXC BloodHound collection, and SharpHound CE positioned according to the approved demonstration/reference boundary.
- Kept SPN and AD CS content in M07 at enumeration and awareness level only, deferring attack execution, privilege escalation, domain compromise, persistence, and deeper post-exploitation to later modules.
- Implemented the approved M08 sequence for pass-style attacks, Windows credential storage and process context, hash dumping and cracking, Kerberoasting, token impersonation, LNK attacks, GPP `cPassword` awareness, controlled Mimikatz workflow, and post-compromise attack strategy.
- Revised M08 token-impersonation proofing so the `ehrmantraut` handoff state supports Backup Operators continuity into M09 instead of functioning as a Domain Admin proof account.
- Updated M07 and M08 catalog entries, course traceability mappings, LAB-03 quick reference material, improvement backlog entries, and changelog status.

### Fixed

- Preserved sanitized placeholders across M07 and M08 while correcting approved placeholder typos and keeping sensitive command/output areas parameterized.
- Recorded remaining LAB-03 alignment and rehearsal dependencies without rebuilding unrelated lab content.

## 0.9.0 — 2026-08-04 — Pre-release

Commit basis: `cd7a6de`, `c143d32`.

### Added

- Fully developed M05 Active Directory Overview as a theory-only `0.9.0` in-review foundation module with a protected 45-minute classroom allocation.
- Added M05 module overview, instructor guide, student notes, no-lab integration, instructor checks, references, ten core Reveal.js slides, two optional appendix slides, and five original Active Directory diagrams.
- Added beginner-focused M05 coverage of centralized identity, workgroups versus domains, local and domain accounts, domain controllers, member systems, forests, domains, OUs, directory objects, authentication, authorization, groups, introductory ACL/ACE terminology, DNS, supporting services, policy, delegation, and trust awareness.
- Fully developed M06 AD Initial Attack Vectors as a sanitized `0.9.0` in-review LAB-03 module with the authoritative 210-minute allocation.
- Added M06 module overview, instructor guide, student notes, LAB-03 integration, instructor checks, references, placeholder register, observation checks, fallback-output requirements, and compact Reveal.js presentation package.
- Added M06 instructional coverage for the approved initial-access method families, mitigation awareness, evidence handling, troubleshooting, stop conditions, and the M07 handoff.

### Changed

- Preserved the approved M05 classroom-only and no-dedicated-lab boundary while using a simplified `lospollos.local` mental model for later LAB-03 readiness.
- Retained deeper M05 topics such as `Ntds.dit`, `SYSVOL`, replication detail, schema, trust characteristics, and expanded delegation as optional or reference material.
- Established the M06 no-initial-domain-credential starting state, with corporate low-privilege-account context retained only as an instructor note.
- Updated module catalog, course traceability matrix, glossary, LAB-03 interface notes, improvement backlog, and changelog entries for M05 and M06.

### Fixed

- Excluded live demonstrations, student practical work, command execution, evidence submission, AD administration, enumeration, credential attacks, BloodHound, lateral movement, privilege escalation, and domain exploitation from M05.
- Preserved the sanitized placeholder model across M06 and avoided unrelated module, lab, scenario, validator, export-tooling, and generated-dist changes.

## 0.9.0 — 2026-08-03 — Pre-release

Commit basis: `672a667`, `e6ea977`, `9abe9f7`.

### Added

- Fully developed M00 Course Introduction as an eight-hour `0.9.0` in-review benchmark with course orientation, authorization, stop-work guidance, Linux and networking refreshers, workstation readiness, Obsidian workflow, XFCE screenshot capture, evidence reporting, and Cyber Kill Chain instruction.
- Added M00 instructor guidance, readiness checks, exercises, demonstration assets, original diagrams, Reveal.js presentation content, development report, workstation-readiness records, evidence-practice records, Linux practice data, cadre-only fallback outputs, and failure scenarios.
- Fully developed M02 File Transfers as a `0.9.0` in-review fundamentals module with the authoritative LAB-01 integration.
- Added M02 complete student notes, instructor delivery guidance, readiness checks, technical references, fallback outputs, troubleshooting scenarios, Reveal.js presentation package, original diagrams, and benign text, binary, archive, checksum, expected-output, and script-shaped transfer assets.
- Fully developed M03 Scanning and Enumeration as a `0.9.0` in-review fundamentals module with a 75-minute concept block and 135-minute LAB-02 practical.
- Added M03 student notes, instructor delivery guidance, observation checks, LAB-02 integration, technical references, Reveal.js presentation package, student-safe evidence/candidate/handoff templates, sanitized validated outputs, troubleshooting scenarios, method-selection worksheets, candidate-research records, target-service inventory, and M04 handoff templates.

### Changed

- Improved M04 student notes with beginner-friendly Obsidian callouts, clearer decision models, checkpoints, examples, warnings, evidence guidance, and readiness criteria.
- Replaced Greenshot with the Kali/XFCE `xfce4-screenshooter` regional-capture workflow in M00 and the POI.
- Established the M02 core portfolio as Python HTTP transfer to Linux and Windows, authenticated SCP, authenticated SMB, SHA-256 verification, systematic troubleshooting, evidence, cleanup, and the controlled `certutil` living-off-the-land demonstration.
- Classified M02 optional expansion and excluded unsafe or out-of-scope transfer patterns including malicious payloads, download-and-execute workflows, evasion, public-payload dependencies, sensitive-file transfers, practical WebDAV configuration, pivoting, tunnelling, and unrelated techniques.
- Established the M03 core as source/scope validation, local discovery, selected/common-port and complete TCP scanning, service/version interpretation, focused unauthenticated enumeration, exact-term research, evidence, troubleshooting, and M04 handoff.
- Normalized LAB-02 to the bare-metal Kali source model at `10.10.7.1/24` recommended, retained the three-target architecture and snapshots, removed stale classroom assumptions, revised the student quick reference, and separated M03 and M04 ownership.
- Updated M00, M02, and M03 catalog entries, POI milestones, course traceability, LAB-01/LAB-02 guidance, evidence reporting, export controls, improvement backlog, and changelog entries.

### Fixed

- Removed resolved M00 downstream warnings about stale Kali-VM lab assumptions after LAB-01 normalization to the bare-metal Kali delivery model.
- Expanded shared evidence/reporting language with source/interface context, objective, observation, hypothesis, interpretation, result, limitation, corrective action, material assistance, and conditional final-state confirmation.
- Corrected stale M04 catalog maturity while preserving M04 ownership over LAB-02 exploitation content.

## 0.9.0 — 2026-08-02 — Pre-release

Commit basis: `17ee3ad`.

### Added

- Established M04 Exploitation Basics as the first `0.9.0` benchmark module with the canonical six-file module structure and separate Reveal.js presentation package.
- Added controlled M04 asset records under `assets/demonstrations` and `assets/exercise-files` for proof-of-concept provenance, source pinning, package integrity, authentication demonstrations, expected behavior, troubleshooting, and export handling.
- Added stable, descriptive placeholders for exact exploit commands, payload selections, target/callback values, credentials, repository commits, checksums, expected outputs, and other cadre-only operational details.

### Changed

- Corrected the reference POI from the earlier generated 18-day model to the approved 17-day calendar.
- Consolidated M00-M11 into Days 1-5, established Day 6 as a controlled stand-down, fixed M12 at eight hours maximum on Day 7, and placed the scenario introduction immediately after M12.
- Established Days 8-16 as the nine-day Phase 2 delivery window and reserved Day 17 for course-level AAR, evidence/account cleanup, equipment return, student feedback, and graduation.
- Updated module reference allocations and day placement, including an eight-hour M00, 45-minute M05, three-hour M07, four-and-a-half-hour M08, and controlled Day 4 spillover.

### Fixed

- Designated the M04 benchmark as a placeholder-safe development baseline pending formal content replacement, technical validation, and pre-review approval.
- Confirmed that controlled demonstration packages and exact authentication inputs remain excluded from standing student exports while presentation-specific assets remain under `06-presentation/assets`.

## 0.9.0 — 2026-07-31 — Pre-release

Commit basis: `23023f6`.

### Added

- Developed the complete `01-program` content package, including the reference program of instruction, cohort activation model, module catalog, module sequence, course traceability matrix, program overview, and schedule variants.
- Added complete 0.9.0 course-definition and governance baseline content under `00-course`.
- Added detailed sixteen-objective traceability to modules, program activities, environments, observations, evidence, and deliverables.
- Added approved Phase 2 schedule variants, cadre-assigned syndicate model, M13/M14 instructional-pause and scenario-resume model, and repository status/release-priority documentation.

### Changed

- Aligned course objectives, module ownership, laboratory mappings, Phase 2 syndicate operations, M13/M14 sequencing, stable program activity identifiers, assessment evidence, and delivery contingencies with the approved course baseline.
- Normalized direct lab relationships so LAB-01 maps to M02, LAB-02 maps to M03/M04, LAB-03 maps to M06-M11, and LAB-04 maps to M12.
- Distinguished the main-branch reference POI from delivery-branch cohort operating POIs.
- Updated root, course-home, module, lab, assessment, scenario, and export-control metadata to reflect directory-by-directory development.

### Fixed

- Hardened repository validation and student-export tooling so local virtual environments, caches, generated exports, build directories, and Git metadata are excluded from content scanning.
- Added controlled frontmatter and documentation to the Markdown lab export manifest note.
- Converted empty migration-staging legacy files into explicit archived placeholders with valid metadata.
- Corrected the stale common-cheatsheet Wikilink in the lab index.
- Updated the student-package exporter to derive controlled course metadata from root repository metadata instead of hard-coded scaffold values.
- Excluded the unapproved S01 placeholder student brief from generated student packages.
- Validated the Markdown-only student export boundary and all generated reveal.js app-import presentation packages.

### Known Release Blockers

- Detailed module objectives and module-level traceability were still pending for scaffold modules after the program baseline.
- The authoritative M13/M14 technical environment was not yet selected or validated.
- Phase 2 scenario, reporting, observation, and instructor-operations packages remained incomplete or at scaffold maturity.
- Technical validation and final human inspection of release-candidate student exports remained required.
- Formal TCOD approval for `1.0.0` remained pending.

## 0.1.0 — 2026-07-30 — Initial Scaffold

Commit basis: `5c4685c`.

### Added

- Established the initial CODEC Advanced module-centric Obsidian course repository baseline.
- Added course governance, program structure, module scaffolds, laboratory scaffolds, assessment scaffolds, scenario scaffolds, shared resources, templates, and tooling.
- Added Reveal.js-compatible Markdown presentation support and controlled student-export controls.
- Added the in-review `00-course` document suite that later program and module development builds from.

### Known Release Blockers

- All module content, lab validation, detailed traceability, Phase 2 scenarios, final assessments, release-candidate exports, and formal `1.0.0` approval remained pending at scaffold creation.
