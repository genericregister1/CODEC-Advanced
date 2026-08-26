---
id: M00-REFS
title: M00 References
type: references
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, references, linux, networking, virtualbox, obsidian, xfce, cyber-kill-chain]
module: M00
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 References

## Source Authority

M00 uses this authority order:

1. `00-course/` course policy, objectives, delivery, assessment, and student requirements.
2. `01-program/` timing, sequence, stable activities, and traceability.
3. Root authoring, release, and presentation standards.
4. Approved repository templates and validators.
5. The supplied Cyber Kill Chain notes for terminology, seven-phase structure, and student framing.
6. M04 `1.0.0` as the structural and quality benchmark.
7. Official primary technical sources for command and application verification.

External sources do not override course policy, scope, timing, terminology, or delivery decisions.

## Internal Sources

| Source                                                                                                                                            | Version/date      | Use in module                                                        |
| ------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- | -------------------------------------------------------------------- |
| [[../../00-course/course-overview\|Course Overview]]                                                                                              | 1.0.0             | Course identity, aim, audience, structure, Phase 1/Phase 2           |
| [[../../00-course/course-objectives\|Course Objectives]]                                                                                          | 1.0.0             | CO-01 and proficiency model                                          |
| [[../../00-course/course-policies\|Course Policies]]                                                                                              | 1.0.0             | Authorization, scope, safety, evidence, tools, cleanup               |
| [[../../00-course/student-requirements\|Student Requirements]]                                                                                    | 1.0.0             | Entry knowledge, attendance, participation, workstation requirements |
| [[../../00-course/assessment-strategy\|Assessment Strategy]]                                                                                      | 1.0.0             | Formative observation and completion model                           |
| [[../../00-course/delivery-and-teaching-method\|Delivery and Teaching Method]]                                                                    | 1.0.0             | Instructor-led practical model and remediation                       |
| [[../../00-course/glossary\|Glossary]]                                                                                                            | 1.0.0             | Course terminology                                                   |
| [[../../01-program/program-of-instruction\|Program of Instruction]]                                                                               | 1.0.0             | Authoritative Day 1 allocation and activity IDs                      |
| [[../../01-program/module-catalog\|Module Catalog]]                                                                                               | 1.0.0             | Module placement and environment                                     |
| [[../../01-program/course-traceability-matrix\|Course Traceability Matrix]]                                                                       | 1.0.0             | CO-01 implementation and M00 traceability                            |
| [[../../04-assessments/evidence-requirements\|Evidence Requirements]]                                                                             | 1.0.0             | Course evidence baseline                                             |
| [[../../04-assessments/reporting/lightweight-evidence-report\|Lightweight Evidence Report]]                                                       | 1.0.0             | Student evidence structure                                           |
| [[../../06-resources/shared-quick-reference/common-cheatsheets/19-evidence-handling-reporting-and-reset\|Evidence Handling, Reporting and Reset]] | 1.0.0             | Shared naming, capture, integrity, and reset guidance                |
| [[../M04-exploitation-basics/00-module-overview\|M04 — Exploitation Basics]]                                                                      | 1.0.0             | Structural and instructional benchmark                               |


## External Primary Technical Sources

| Source                                                                                                            | Version/date reviewed | Use in module                                              | Validation note                                                               |
| ----------------------------------------------------------------------------------------------------------------- | --------------------- | ---------------------------------------------------------- | ----------------------------------------------------------------------------- |
| Kali Linux 2026.2 release announcement, `https://www.kali.org/blog/kali-linux-2026-2-release/`                    | 2026-06-29            | Reference OS release and version-sensitive changes         | Cohort manifest remains authoritative                                         |
| Kali Network Repositories, `https://www.kali.org/docs/general-use/kali-apt-sources/`                              | 2026-05-08            | Kali 2026.2 deb822 repository format and package readiness | M00 does not alter repository branch/configuration                            |
| Kali Updating a Package, `https://www.kali.org/docs/general-use/updating-a-package/`                              | 2025-07-30            | `apt update` and package installation context              | General full-upgrade remains prohibited in M00                                |
| Kali Xfce FAQ, `https://www.kali.org/docs/general-use/xfce-faq/`                                                  | 2025-07-30            | Kali Print Screen/screenshooter baseline                   | Exact cohort shortcut must be rehearsed                                       |
| Xfce Screenshooter Usage, `https://docs.xfce.org/apps/xfce4-screenshooter/usage`                                  | 2025-01-15            | `-r`, `-c`, `-s`, active-window and fullscreen options     | Delivered package version must be checked                                     |
| GNU Coreutils manuals, `https://www.gnu.org/software/coreutils/manual/`                                           | current at review     | Files, text, permissions, process-related command behavior | Prefer local `man` output during delivery                                     |
| GNU Bash manual, `https://www.gnu.org/software/bash/manual/`                                                      | current at review     | Variables, quoting, redirection, pipes, jobs               | Examples kept compatible with Bash/Zsh where practical                        |
| Debian APT User’s Guide and man pages, `https://www.debian.org/doc/manuals/apt-guide/`                            | current at review     | Package inspection and installation concepts               | Kali documentation takes precedence for Kali-specific repository behavior     |
| systemd `systemctl`, `https://www.freedesktop.org/software/systemd/man/systemctl.html`                            | current at review     | Service-state inspection                                   | Student service-state changes excluded                                        |
| systemd `journalctl`, `https://www.freedesktop.org/software/systemd/man/journalctl.html`                          | current at review     | Journal inspection and filtering                           | Local permissions may affect visible logs                                     |
| iproute2 manual pages, `https://man7.org/linux/man-pages/man8/ip.8.html`                                          | current at review     | Interfaces, addresses, routes, neighbors                   | Validate local output on cohort image                                         |
| `ss(8)`, `https://man7.org/linux/man-pages/man8/ss.8.html`                                                        | current at review     | Listening and established sockets                          | Output depends on privileges and active services                              |
| `resolvectl(1)`, `https://www.freedesktop.org/software/systemd/man/resolvectl.html`                               | current at review     | Resolver inspection where available                        | Kali image may use another resolver path; provide `getent`/`dig` alternatives |
| Oracle VirtualBox User Manual, networking chapter, `https://www.virtualbox.org/manual/ch06.html`                  | current at review     | NAT, bridged, internal, and host-only concepts             | Cohort VirtualBox version and UI remain authoritative                         |
| Obsidian Help, `https://help.obsidian.md/`                                                                        | current at review     | Core Markdown, links, attachments, callouts                | No community-plugin dependency for essential work                             |
| Lockheed Martin Cyber Kill Chain, `https://www.lockheedmartin.com/en-us/capabilities/cyber/cyber-kill-chain.html` | current at review     | Attribution and original framework context                 | Supplied notes remain primary student-content source                          |

## Version-Sensitive Command Notes

- Kali 2026.2 introduced the standard repository file `/etc/apt/sources.list.d/kali.sources`; M00 does not direct students to modify it.
- `resolvectl` availability and output depend on the active resolver implementation. Use `getent hosts`, `dig`, `host`, and `/etc/resolv.conf` as controlled alternatives.
- `tracepath` may be absent while `traceroute` is present, or vice versa. Validate the cohort image and select the installed tool.
- `nc` implementations differ. M00 uses it only for a controlled connectivity check and must validate supported options before delivery.
- `xfce4-screenshooter` supports regional capture with `-r`, clipboard output with `-c`, and save-path selection with `-s`; the exact Print Screen binding must be confirmed on the cohort image.
- VirtualBox GUI labels may vary by major version. The cohort build manifest owns the supported version and screenshots.
- Sample outputs in M00 are illustrative. Students must interpret their actual workstation state rather than matching addresses or interface names mechanically.

## Revalidation Triggers

Revalidate M00 when:

- the Kali reference release changes;
- the cohort image changes desktop environment or shell defaults;
- VirtualBox major/minor version changes;
- the student VM inventory changes;
- screenshot shortcuts or package options change;
- network-manager or resolver behavior changes;
- course evidence fields, naming, handling marking, or submission route change;
- the Phase 2 range access model changes; or
- repository validators/export tooling change.

## Controlled Placeholder Register

| Placeholder                                | Required value                                     | Owner                                  | Resolve before              |
| ------------------------------------------ | -------------------------------------------------- | -------------------------------------- | --------------------------- |
| `M00-PLH-001-APPROVED-EVIDENCE-ROOT`       | Approved evidence storage root                     | Hosting organization/backend operators | Student vault deployment    |
| `M00-PLH-002-COHORT-SUBMISSION-ROUTE`      | Approved submission platform/location              | Hosting organization/backend operators | Day 1 delivery              |
| `M00-PLH-003-COHORT-ENVIRONMENT-BRIEF`     | Completed environment brief                        | Chief instructor/hosting organization  | Instructor rehearsal        |
| `M00-PLH-004-COHORT-BUILD-MANIFEST`        | Approved OS, applications, VirtualBox, VM versions | Backend operators                      | Workstation validation      |
| `M00-PLH-005-APPROVED-LOCAL-TEST-ENDPOINT` | Hostname/IP and permitted tests                    | Backend operators                      | Networking rehearsal        |
| `M00-PLH-006-DESIGNATED-READINESS-VM`      | VM used for startup check                          | Chief instructor/backend operators     | Delivery                    |
| `M00-PLH-007-COHORT-ROE-BRIEF`             | Cohort-specific authorization additions            | Chief instructor                       | Opening briefing            |
| `M00-PLH-008-CLASSROOM-SERVICE-LIST`       | Available services and access methods              | Hosting organization                   | Student package publication |
| `M00-PLH-009-SUPPORT-CONTACT-PATH`         | Technical support/escalation route                 | Chief instructor/hosting organization  | Day 1 delivery              |
