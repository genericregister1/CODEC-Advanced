---
id: DOC-002
title: CODEC Advanced Course Changelog
type: changelog
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-08
tags: [changelog, release, governance]
---
# CODEC Advanced Course Changelog

All notable changes to the controlled course repository are recorded here. Pre-release entries describe the development baseline and do not constitute production approval. Production status is controlled by [[00-course/release-information|Release Information]].

## 0.9.0 — 2026-08-08 — Pre-release

### Added

- Fully developed M12 Final Practical: Phase 1 as a `0.9.0` in-review assignment-style practical with eight objective–condition–standard learning objectives and an eight-hour-maximum allocation.
- Added M12 student notes, instructor guide, LAB-04 integration, instructor checks, references, compact briefing/debrief Reveal.js presentation package, and module asset authority notes.
- Established authoritative Phase 1 final practical assessment artifacts under `04-assessments/phase-1-final-practical/`, including the student brief, minimal report template, instructor control, hint ladder, milestone matrix, non-numerical rubric, and completion checklist.

### Changed

- Renamed the displayed M12 title to **M12 — Final Practical: Phase 1** while retaining “Active Directory full mission profile” as the module description.
- Updated M12 catalog, sequence, POI, traceability, course overview, assessment strategy, glossary, LAB-04 quick reference, and validation checklist alignment.
- Reworked the LAB-04 student quick reference into a sanitized M12-safe reference that preserves scope, troubleshooting, evidence, and stop-condition support without disclosing target IP addresses, credentials, hostnames, or the attack chain.
- Aligned LAB-04 validation wording to the approved host-only adapter model while preserving isolated Windows target conditions and Kali’s separate normal Internet path.

## 0.9.0 — 2026-08-04 — Pre-release

### Added


- Fully developed M11 Pivoting and Persistence as a `0.9.0` in-review module with six objective–condition–standard learning objectives and the authoritative 120-minute allocation.
- Added M11 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, references, evidence template, fallback-output map, persistence placeholder flow, creator.ps1 placeholder wrapper, and Reveal.js presentation content.
- Established Ligolo-ng single-hop route-based pivoting as the required student-follow practical, with proxychains/Chisel SOCKS and Windows portproxy as instructor quick demonstrations.
- Preserved persistence as theory plus optional instructor-led awareness demonstration only; all persistence script content remains placeholder-governed and excluded from student authoring.
- Added LAB-03 M11 internal-only Debian target references, validation endpoint `http://172.16.0.1/health.txt`, expected `CODEC-M11-PIVOT-TARGET:OK` response, and v1.1 threaded web package requirement.
- Fully developed M10 Additional AD Attacks as a `0.9.0` in-review module with seven objective–condition–standard learning objectives and the authoritative 120-minute allocation.
- Added M10 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, technical references, evidence templates, fallback-output map, optional patch-state triage card, and a compact Reveal.js presentation package.
- Preserved the supplied sanitized placeholders while covering AD CS ESC1 as a controlled identity-trust case study, `m10.certuser`, `CODEC-M10-Cert-Enrollers`, `CODEC-M10-UserAuth`, approved `g.fring` validation, optional `j.pinkman` comparison, sensitive certificate-material handling, patch-state awareness, and the M11 handoff.
- Added explicit LAB-03 validation checks for the M10 requester, enrollment group, and certificate template.

### Changed


- Updated M11 naming across program, sequence, catalog, traceability, M08/M09/M10 handoff references, glossary, and LAB-03 files from the scaffolded Post Exploitation label to Pivoting and Persistence.
- Revised CO-12 wording to emphasize controlled pivoting, persistence awareness, cleanup, restoration, smallest approved validation, and final-state documentation.
- Revised CO-11 to match the current M10 design: AD CS ESC1 controlled validation plus briefing-level patch-state and hardening awareness rather than mandatory PrintNightmare/Zerologon execution.
- Updated the M10 catalog, traceability, POI wording, module-sequence control note, and glossary terms for AD CS, ESC1, certificate authentication material, and patch-state exposure.
- Classified the patch-state triage card as optional enrichment because M10 is not a defender-course module, while retaining patch-state awareness as required core.

### Added

- Fully developed M09 AD Domain Compromise as a `0.9.0` in-review module with eleven objective–condition–standard learning objectives and the authoritative 180-minute allocation.
- Added M09 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, technical references, evidence worksheet, fallback-output map, diskshadow placeholder template, and compact Reveal.js presentation content.
- Preserved sanitized placeholders while covering DCSync, `NTDS.dit`, Backup Operators through the M08 `ehrmantraut` handoff, domain hash exposure, golden ticket, silver ticket comparison, controlled validation, evidence handling, and M10 transition.

- Fully developed M08 AD Post-Compromise Attacks as a `0.9.0` in-review module with eleven objective–condition–standard learning objectives and the authoritative 270-minute allocation.
- Added M08 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, technical references, evidence worksheet, Reveal.js presentation content, and sanitized diagram assets.
- Preserved and typo-normalized M08 placeholders while covering pass-the-password, pass-the-hash, Windows credential storage and process context, hash dumping/cracking, Kerberoasting, token impersonation, LNK attacks, GPP `cPassword` awareness, controlled Mimikatz workflow, evidence handling, reset, and M09 handoff.
- Revised the M08 token-impersonation proof so `ehrmantraut` is created or validated as a Backup Operators member for M09 handoff rather than as a Domain Admins proof account.
- Added M08-specific LAB-03 quick-reference section for evidence folders, pass attack syntax patterns, Kerberoasting recording expectations, and student-safe post-compromise evidence handling.

- Fully developed M07 AD Post-Compromise Enumeration as a `0.9.0` in-review module with ten objective–condition–standard learning objectives, a 60-minute concept block, and a 120-minute LAB-03 practical.
- Added M07 student notes, instructor delivery guidance, LAB-03 integration, instructor checks, technical references, Reveal.js presentation content, sanitized diagrams, student-safe evidence and M08 handoff templates, ldapdomaindump and BloodHound output maps, and cadre-only fallback notes.
- Established bloodhound-ce-python as the required student BloodHound CE collector, NXC BloodHound collection as instructor demonstration, and SharpHound CE as instructor demonstration with optional student expansion.
- Recorded deferred LAB-03 alignment work for network wording, collector compatibility, and future separation of M07 enumeration from M08/M10 attack material.

- Fully developed M05 Active Directory Overview as a theory-only `0.9.0` in-review foundation module with four objective–condition–standard learning objectives and a protected 45-minute classroom allocation.
- Added beginner-focused M05 student notes, minute-level instructor delivery guidance, four oral readiness checks, explicit no-lab integration, technical references, ten core Reveal.js slides, two optional appendix slides, and five original Active Directory diagrams.
- Added a coherent `lospollos.local` mental model covering centralized identity, local/domain accounts, domain controllers and member systems, forest/domain/OU/object relationships, authentication/authorization, group-based access, introductory ACL/ACE terminology, DNS, supporting services, policy, delegation, and trust awareness.
- Fully developed M06 AD Initial Attack Vectors as a sanitized `0.9.0` in-review module with six objective–condition–standard learning objectives and the authoritative 210-minute allocation.
- Added instructor-ready and student-ready coverage of LLMNR poisoning and password recovery, SMB relay, Metasploit and PsExec password/hash shell paths, IPv6 DNS takeover via mitm6, printer passback, mitigations, evidence, troubleshooting, stop conditions, and the M07 handoff.
- Added a compact eleven-slide Reveal.js package, cadre speaker notes, placeholder register, individual-practical observation checks, fallback-output requirements, and a module-owned LAB-03 interface without rebuilding LAB-03.

### Changed

- Updated the M09 catalog and CO-10 traceability entries to `0.9.0` in-review, mapped M09-LO-01 through M09-LO-11, added concise M09 glossary terms, and recorded CO-10 persistence wording drift in the improvement backlog.
- Added minimal M09-specific LAB-03 quick-reference and validation-checklist support without rebuilding LAB-03.

- Updated the M08 catalog and CO-09 traceability entries to `0.9.0` in-review, mapped M08-LO-01 through M08-LO-11, and recorded M08 technical rehearsal and LAB-03 alignment dependencies in the improvement backlog.
- Classified pass-the-password, pass-the-hash, hash dumping/cracking, Kerberoasting, token impersonation, LNK attacks, and controlled Mimikatz workflow as required student-follow content; retained GPP `cPassword` as reference-only awareness and excluded bypass/evasion/obfuscation.

- Classified trust direction/transitivity, `Ntds.dit`, `SYSVOL`, replication detail, domain trees, and expanded delegation as optional or reference material so the required beginner core remains deliverable in 45 minutes.
- Deferred schema detail, directory-storage internals, DACL/SACL mechanics, named high-impact AD rights, administration, enumeration, credential attacks, attack-path tooling, and domain-compromise workflows to later modules.
- Updated the M05 catalog and CO-06 traceability entries to `0.9.0` in-review and confirmed that M05 has no dedicated lab, live demonstration, command sequence, submitted evidence, or scenario dependency.
- Clarified glossary definitions for forest, domain, domain controller, local/domain accounts, authentication, authorization, ACL, ACE, Group Policy, trust, Kerberos, and NTLM.
- Updated the M06 catalog and CO-07 traceability entries to `0.9.0` in-review, reinforced CO-01 and CO-02, and recorded M06-to-M07 foothold/evidence ownership.
- Preserved and normalized the supplied M06 sanitized placeholders, removed all editorial bug callouts, classified alternate branches by delivery priority, and recorded pre-pilot LAB-03 and technical-validation dependencies in the improvement backlog.

## 0.9.0 — 2026-08-03 — Pre-release

### Planned

- Replace the controlled M04 operational placeholders with validated cadre content before M04 enters formal review or release-candidate use.
- Develop and validate M00–M14 module content and final module learning objectives.
- Approve and validate the M13/M14 web technical environment.
- Develop and approve M12, Phase 2 assessment, and scenario-control packages.
- Complete technical, presentation, export, and delivery validation for `1.0.0`.

### Added

- Fully developed M03 Scanning & Enumeration as a `0.9.0` in-review fundamentals module with six objective–condition–standard learning objectives, a 75-minute concept block, and a 135-minute LAB-02 practical.
- Added M03 student notes, instructor delivery guidance, observation checks, LAB-02 integration, technical references, Reveal.js presentation content, student-safe evidence/candidate/handoff templates, sanitized validated outputs, and troubleshooting scenarios.
- Added validated LAB-02 target baselines for Windows, LinuxServices, Kioptrix, selected UDP behavior, and the instructor-led TCP/8080 SYN-versus-SYN+URG comparison.
- Fully developed M00 Course Introduction as an eight-hour `0.9.0` in-review benchmark with eight objective–condition–standard learning objectives.
- Added beginner-friendly M00 student notes using the approved Obsidian callout, checkpoint, example, warning, and readiness pattern.
- Added student-safe workstation-readiness and evidence-practice records, Linux practice data, and cadre-only fallback outputs and failure scenarios.
- Added original M00 Reveal.js diagrams and a reusable cohort environment brief template.
- Established M04 Exploitation Basics as the first `0.9.0` benchmark module while preserving the canonical six-file module structure and separate Reveal.js presentation package.
- Added controlled M04 asset records under `assets/demonstrations` and `assets/exercise-files` for proof-of-concept provenance, source pinning, package integrity, authentication demonstrations, expected behavior, troubleshooting, and export handling.
- Added stable, descriptive placeholders for exact exploit commands, payload selections, target and callback values, credentials, repository commits, checksums, expected outputs, and other cadre-only operational details.
- Fully developed M02 File Transfers as a `0.9.0` in-review fundamentals module with six objective–condition–standard learning objectives and authoritative LAB-01 integration.
- Added benign M02 text, binary, archive, and script-shaped transfer files with a controlled SHA-256 manifest; no malware, exploit, credential, sensitive-file, or download-and-execute content is included.
- Added complete M02 student notes, instructor delivery guidance, readiness checks, technical references, fallback outputs, troubleshooting scenarios, and a Reveal.js presentation package with original role, decision-model, and troubleshooting diagrams.

### Changed

- Established M03 core as source/scope validation, local discovery, selected/common-port and complete TCP scanning, service/version interpretation, focused unauthenticated enumeration, exact-term Searchsploit research, evidence, troubleshooting, and M04 handoff.
- Classified selected UDP, SYN-versus-connect, OS detection, reviewed NSE, vulnerability-candidate interpretation, and TCP/8080 packet/filter behavior as required demonstrations; excluded credential attacks, exploitation, public scanning, broad evasion instruction, and unreviewed automation from M03.
- Normalized LAB-02 to the bare-metal Kali source model at `10.10.7.1/24` recommended, retained the existing three-target architecture and snapshots, removed stale `10.10.7.50` classroom assumptions, revised the student quick reference, and separated M03 and M04 ownership.
- Updated the M03 module catalog and CO-04 traceability entries to the `0.9.0` in-review implementation and corrected the stale M04 catalog maturity entry.
- Replaced Greenshot with the Kali/XFCE `xfce4-screenshooter` regional-capture workflow in M00 and the POI.
- Established the M02 core portfolio as Python HTTP to Linux and Windows, authenticated SCP, authenticated SMB, SHA-256 verification, systematic troubleshooting, evidence, and cleanup within the approved 150-minute allocation.
- Classified `certutil` as the single required living-off-the-land demonstration; classified archive transfer, Windows SCP, Raven, Stunnel, FTP, and base64 as optional expansion; and excluded fileless execution, public payloads, WebDAV practical work, evasion, sensitive-file transfer, and control bypass.
- Narrowed the LAB-01 student quick reference and validation baseline to M02 readiness while retaining nonconflicting optional infrastructure for later lab review.
- Removed the resolved M00 downstream warning about stale Kali-VM lab assumptions after LAB-01 was normalized to the bare-metal Kali delivery model.
- Removed fixed `vboxnet0` assumptions from active LAB-01 delivery controls and introduced a deployment-resolved host-only interface variable.
- Made M00 the only blocking M02 prerequisite while preserving the Day 2 M01 → M02 → M03 delivery order and requiring instructor-supplied transfer context when M01 is incomplete.
- Updated M02 module catalog and CO-03 traceability entries to the `0.9.0` in-review implementation.
- Aligned evidence requirements, lightweight report, report template, and shared evidence cheatsheet to `DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>`.
- Extended the lightweight evidence report and reusable template with destination/context, transfer direction or relationship, artifact identity, and service/listener/authentication context fields without creating an M02-specific reporting framework.
- Expanded the evidence model with source/interface context, objective, observation, hypothesis, interpretation, result, limitation, corrective action, material assistance, and conditional final-state confirmation.
- Updated M00 catalog, POI milestone, and course traceability entries to the `0.9.0` implementation.
- Designated the current M04 benchmark as a placeholder-safe development baseline; exact operational content remains intentionally excluded until it is inserted, technically validated, and approved before formal review.
- Confirmed that controlled demonstration packages and exact authentication inputs remain excluded from standing student exports, while presentation-specific assets remain under `06-presentation/assets`.
- Corrected the reference POI from the earlier generated 18-day model to the approved 17-day calendar.
- Consolidated M00–M11 into Days 1–5, established Day 6 as a controlled stand-down, fixed M12 at eight hours maximum on Day 7, and placed the scenario introduction immediately after M12.
- Established Days 8–16 as the nine-day Phase 2 delivery window, with Day 9 protected for the formal M13/M14 instructional pause and the Phase 2 AAR protected at the end of Day 16.
- Reserved Day 17 for course-level AAR, evidence and account cleanup, equipment return, student feedback, and graduation.
- Updated module reference allocations and day placement, including an eight-hour M00, 45-minute M05, three-hour M07, four-and-a-half-hour M08, and controlled Day 4 spillover.
- Deferred detailed scenario cycles and flagged module-topic placement decisions to the appropriate future module and scenario workstreams.

## 0.9.0 — 2026-07-31 — Pre-release

### Added

- Complete 0.9.0 course-definition and governance baseline in `00-course`.
- Complete 0.9.0 program architecture in `01-program`.
- Fully populated 18-day relative reference POI with stable activity identifiers and cohort activation controls.
- Approved seven-, eight-, and nine-day Phase 2 schedule patterns.
- Detailed sixteen-objective traceability to modules, program activities, environments, observations, evidence, and deliverables.
- Cadre-assigned syndicate model with balanced seating and designated cadre coordinators.
- Explicit M13/M14 Phase 2 instructional-pause and scenario-resume model.
- Repository status and release-priority documentation at the root level.

### Changed

- Aligned module ownership to the stable sixteen-objective architecture:
  - M10 → CO-11;
  - M11 → CO-12;
  - M12 → CO-13 as its primary objective;
  - M13 → CO-14;
  - M14 → CO-15; and
  - Phase 2 Integrated Scenario → CO-16.
- Made M10 required, with a protected mandatory core and reducible enrichment only.
- Established the reference delivery as nine days for M00–M11, one full M12 day, and eight Phase 2 days.
- Established net module-planning durations for M00–M14.
- Normalized direct lab relationships:
  - LAB-01 → M02;
  - LAB-02 → M03 and M04;
  - LAB-03 → M06 through M11; and
  - LAB-04 → M12.
- Removed LAB-02 as an assumed environment for M13/M14 and recorded the web environment as `TBD` until approved.
- Distinguished the main-branch reference POI from the delivery-branch cohort operating POI.
- Updated root and course-home maturity and release-blocker statements to reflect directory-by-directory development.

### Fixed

- Added controlled frontmatter and documentation to the Markdown lab export manifest note.
- Converted two empty migration-staging legacy files into explicit archived placeholders with valid metadata.
- Corrected the stale common-cheatsheet Wikilink in the lab index.
- Resolved program, module, and lab metadata contradictions covered by the approved 0.9.0 program decisions.
- Updated the student-package exporter to derive the controlled course title, code, owner, and version from root repository metadata instead of hard-coded scaffold values.
- Excluded the unapproved S01 placeholder student brief from generated student packages.
- Validated the Markdown-only student export boundary and all generated reveal.js app-import presentation packages.

### Known Release Blockers

- Final module learning objectives and detailed module traceability are pending module development.
- The authoritative M13/M14 technical environment is not yet selected or validated.
- Phase 2 scenario, M12, reporting, observation, and instructor-operations packages remain incomplete or at scaffold maturity.
- Technical validation and final human inspection of release-candidate student exports remain required.
- Formal TCOD approval for `1.0.0` remains pending.

## 0.1.0 — 2026-07-29 — Initial Scaffold

### Added

- Initial module-centric repository scaffold.
- Normalized laboratory identifiers and baseline metadata.
- Reveal.js-compatible Markdown presentation workflow.
