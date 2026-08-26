---
id: M00-CHECKS
title: M00 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-24
tags: [m00, readiness, observation, remediation]
module: M00
module_objectives: [M00-LO-01, M00-LO-02, M00-LO-03, M00-LO-04, M00-LO-05, M00-LO-06, M00-LO-07, M00-LO-08]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-24
---

# M00 Instructor Checks

## Purpose

These checks support immediate feedback and readiness decisions. M00 is not numerically graded and does not create an independent pass/fail gate. Record what was observed, what support was required, what remains unresolved, and whether the student may proceed safely into later technical activity.

## Observation Scale

| Rating | Meaning |
|---|---|
| **Observed independently** | Student performs or explains the item correctly without material prompting. |
| **Observed with support** | Student succeeds using references, a minor hint, or one correction. |
| **Needs practice** | Student demonstrates partial understanding but cannot yet complete the item reliably. |
| **Not observed** | The item was available but not demonstrated. |
| **Infrastructure prevented observation** | A platform or environment failure prevented a fair observation. |

## Objective Traceability

| Objective | Instruction and practice | Checks | Evidence |
|---|---|---|---|
| M00-LO-01 | Orientation, Phase flow, module progression, expectations | M00-KC-01–03 | Readiness acknowledgement |
| M00-LO-02 | Authorization, scope, stop-work, data, cleanup scenarios | M00-KC-04–08; M00-PC-01–03 | Policy acknowledgement and observation |
| M00-LO-03 | Linux filesystem and shell practical | M00-KC-09–14; M00-PC-04–09 | Practical output |
| M00-LO-04 | Identity, permissions, jobs, services, packages, pipelines | M00-KC-15–20; M00-PC-10–16 | Practical output and observation |
| M00-LO-05 | IPv4, interfaces, routes, sockets, DNS, troubleshooting | M00-KC-21–29; M00-PC-17–24 | Network-state record |
| M00-LO-06 | Kali, applications, VirtualBox, VM startup, isolation | M00-KC-30–34; M00-PC-25–31 | Workstation readiness record |
| M00-LO-07 | Obsidian, Markdown, screenshot, evidence workflow | M00-KC-35–41; M00-PC-32–37 | M00 note and evidence entry |
| M00-LO-08 | Cyber Kill Chain phases, limitations, course mapping | M00-KC-42–45 | Instructor questioning |

## Immediate-Feedback Questions

| ID        | Question                                                                        | Expected indicators                                                                                     | Remediation trigger                               |
| --------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| M00-KC-01 | What is the purpose of Phase 1?                                                 | Foundation, demonstration, guided and independent practice, individual integration, M12 preparation     | Describes Phase 1 only as lectures                |
| M00-KC-02 | What changes in Phase 2?                                                        | Team/syndicate application, shared range, adaptation, coordination, reporting                           | Treats Phase 2 as unrestricted or individual-only |
| M00-KC-03 | How is M00 assessed?                                                            | Formative observation; no numerical grade; readiness and remediation recorded                           | Claims one mistake creates course failure         |
| M00-KC-04 | What four things must be verified before an action?                             | Authorization/scope, source system, target, network path/activity                                       | Omits source or path verification                 |
| M00-KC-05 | Is uncertainty a stop condition?                                                | Yes; stop, preserve context, notify cadre                                                               | Student intends to experiment until certain       |
| M00-KC-06 | What should happen after unexpected PII, credentials, malware, or files appear? | Stop; do not open/copy further; preserve context; notify cadre                                          | Continues inspection or collection                |
| M00-KC-07 | May administrative access be used for any local change?                         | No; capability is not blanket authorization                                                             | Treats `sudo` as unrestricted permission          |
| M00-KC-08 | Name four M00-specific prohibited changes.                                      | No full-upgrade, VPN changes, VirtualBox network creation, workstation reconfiguration without approval | Cannot identify restrictions                      |
| M00-KC-09 | What is the difference between an absolute and relative path?                   | Root-based versus current-directory interpretation                                                      | Cannot predict path target                        |
| M00-KC-10 | How do `cp` and `mv` differ?                                                    | Copy preserves source; move/rename changes location/name                                                | Confuses source and destination effect            |
| M00-KC-11 | Why inspect before `rm -r`?                                                     | Recursive removal is destructive; confirm path and contents                                             | Uses unverified wildcard/recursive deletion       |
| M00-KC-12 | Which tools provide command help?                                               | `--help`, `man`, `apropos`, `command`, `type`, `which`, `whereis`                                       | Guesses syntax instead of checking                |
| M00-KC-13 | How do single and double quotes differ?                                         | Single prevents expansion; double allows most variable expansion                                        | Cannot explain unexpected expansion               |
| M00-KC-14 | What does 2>&1 \| tee file preserve?                                            | stdout and stderr displayed and saved                                                                   | Claims screenshot is required instead             |
| M00-KC-15 | Interpret `rwxr-x---`.                                                          | Owner rwx; group r-x; others none                                                                       | Cannot identify classes or permissions            |
| M00-KC-16 | What octal mode matches `rwxr-x---`?                                            | `750`                                                                                                   | Cannot convert basic bits                         |
| M00-KC-17 | Why avoid a persistent root shell?                                              | Reduces accidental broad changes and preserves attribution                                              | Prefers root to suppress permission issues        |
| M00-KC-18 | Difference between a shell job and a system service?                            | Job belongs to shell/session; service managed by service manager                                        | Treats all processes as services                  |
| M00-KC-19 | What does `systemctl status` show?                                              | Unit state, process/status summary, recent log context                                                  | Claims it repairs the service automatically       |
| M00-KC-20 | Why is `sudo apt update` not a system upgrade?                                  | Refreshes package metadata; does not install all upgrades                                               | Confuses update and full-upgrade                  |
| M00-KC-21 | What does `/24` represent?                                                      | Prefix length; 24 network bits; common mask 255.255.255.0                                               | Calls it a port or host count                     |
| M00-KC-22 | How do you determine whether two addresses are local to each other?             | Compare network under prefix; use tool-assisted calculation                                             | Uses first three octets as a universal rule       |
| M00-KC-23 | What does the default route provide?                                            | Path used when no more-specific route matches                                                           | Claims it proves Internet/service availability    |
| M00-KC-24 | Why use `ip route get <address>`?                                               | Shows selected route, interface, gateway/source decision                                                | Reads only default route on multi-interface host  |
| M00-KC-25 | What does `ip neigh` represent?                                                 | Local neighbor mapping/state such as IP-to-link-layer resolution                                        | Treats it as a remote routing table               |
| M00-KC-26 | Difference between TCP and UDP?                                                 | Connection-oriented reliable byte stream versus datagrams/no handshake guarantee                        | Says one is always secure/faster                  |
| M00-KC-27 | Does successful ping prove an application works?                                | No; only limited network reachability/ICMP response                                                     | Equates host reachability with service health     |
| M00-KC-28 | Direct IP works but hostname fails. Where next?                                 | Resolver config, hosts file, DNS query/path                                                             | Repeats ping without DNS inspection               |
| M00-KC-29 | Port accepts a connection but login fails. What is established?                 | Network and service reachability; authentication/application operation not established                  | Claims target is fully accessible                 |
| M00-KC-30 | Why are vulnerable local VMs normally host-only?                                | Isolate targets from external network while allowing approved host access                               | Claims host-only provides Internet by default     |
| M00-KC-31 | May students repair a missing VM by importing one?                              | No; stop and escalate to backend/range personnel                                                        | Begins unapproved import or configuration         |
| M00-KC-32 | What snapshot actions are allowed?                                              | View; restore only when directed; no create/delete/rename unless assigned                               | Modifies snapshots independently                  |
| M00-KC-33 | What free-storage threshold is used?                                            | At least 20% free                                                                                       | Does not check storage                            |
| M00-KC-34 | What does Burp readiness prove in M00?                                          | Application starts; detailed proxy configuration/use belongs later                                      | Begins external interception testing              |
| M00-KC-35 | When is text better than a screenshot?                                          | Exact searchable output, commands, values, comparison                                                   | Captures every terminal step as an image          |
| M00-KC-36 | When is a screenshot useful?                                                    | GUI state, spatial context, transient visual state                                                      | Uses screenshot when exact text is available      |
| M00-KC-37 | What is an observation?                                                         | Directly supported by evidence                                                                          | Mixes conclusion into observed fact               |
| M00-KC-38 | What is an interpretation?                                                      | Meaning assigned to observation in activity context                                                     | Repeats output without meaning                    |
| M00-KC-39 | What failures should be recorded?                                               | Material failures affecting reasoning, troubleshooting, or outcome                                      | Records no failed attempts or every typo          |
| M00-KC-40 | What filename format is required?                                               | `DD-MM-YYYY_HH-mm_SOURCE_TARGET_TOOL_PURPOSE.EXT`                                                       | Omits time or uses unsupported colon              |
| M00-KC-41 | May raw output be edited to insert handling markings?                           | No; mark package/report, preserve raw output exactly                                                    | Alters raw evidence                               |
| M00-KC-42 | Name the seven Cyber Kill Chain phases using the reference.                     | Reconnaissance, Weaponization, Delivery, Exploitation, Installation, C2, Actions on Objectives          | Omits or conflates phases                         |
| M00-KC-43 | Is the Kill Chain an exact technical procedure?                                 | No; high-level methodology/mental model                                                                 | Treats it as a mandatory linear checklist         |
| M00-KC-44 | Can one module relate to several phases?                                        | Yes; mapping is non-exclusive and activity may recur                                                    | Forces one-to-one mapping                         |
| M00-KC-45 | Where can defenders act?                                                        | At every phase through exposure reduction, detection, prevention, disruption, response                  | Claims defense starts only after exploitation     |

## Practical Observation Record

| ID | Observable behavior | Objective | Rating | Notes/remediation |
|---|---|---|---|---|
| M00-PC-01 | Verifies approved source, target, interface/path, and activity boundary before action | LO-02 |  |  |
| M00-PC-02 | Stops, preserves context, and contacts cadre during a controlled uncertainty scenario | LO-02 |  |  |
| M00-PC-03 | States cleanup and prohibited-change responsibilities | LO-02 |  |  |
| M00-PC-04 | Opens a terminal and identifies user, shell, groups, and current directory | LO-03/04 |  |  |
| M00-PC-05 | Navigates using absolute and relative paths | LO-03 |  |  |
| M00-PC-06 | Creates the required folder structure and plain-text file | LO-03 |  |  |
| M00-PC-07 | Views and edits text using approved tools | LO-03 |  |  |
| M00-PC-08 | Copies, moves, renames, and inspects files correctly | LO-03 |  |  |
| M00-PC-09 | Removes only directed disposable content after verification | LO-03 |  |  |
| M00-PC-10 | Interprets symbolic and octal permissions | LO-04 |  |  |
| M00-PC-11 | Applies an approved permission change and verifies it | LO-04 |  |  |
| M00-PC-12 | Runs, backgrounds, lists, foregrounds, and stops a user-owned process | LO-04 |  |  |
| M00-PC-13 | Interprets service state and journal output without changing service state | LO-04 |  |  |
| M00-PC-14 | Uses command discovery and help rather than guessing | LO-04 |  |  |
| M00-PC-15 | Performs approved `apt update` and `cowsay` installation with instructor authorization | LO-04 |  |  |
| M00-PC-16 | Builds a pipeline and saves combined output with `tee` | LO-04 |  |  |
| M00-PC-17 | Identifies Internet-facing and lab-facing interfaces from actual state | LO-05 |  |  |
| M00-PC-18 | Identifies MAC, IPv4 address, prefix, and link state | LO-05 |  |  |
| M00-PC-19 | Identifies connected and default routes | LO-05 |  |  |
| M00-PC-20 | Determines the selected route to an approved target | LO-05 |  |  |
| M00-PC-21 | Inspects neighbor state before/after local communication | LO-05 |  |  |
| M00-PC-22 | Tests host and specified port reachability without broad scanning | LO-05 |  |  |
| M00-PC-23 | Tests hostname resolution and distinguishes DNS from connectivity | LO-05 |  |  |
| M00-PC-24 | Explains one controlled connectivity failure using the ladder | LO-05 |  |  |
| M00-PC-25 | Confirms Kali and VirtualBox versions against manifest | LO-06 |  |  |
| M00-PC-26 | Confirms at least 20% free storage | LO-06 |  |  |
| M00-PC-27 | Confirms required application and service access | LO-06 |  |  |
| M00-PC-28 | Verifies all lab packages and exact VM names in VirtualBox GUI | LO-06 |  |  |
| M00-PC-29 | Identifies adapter modes and explains host-only isolation | LO-06 |  |  |
| M00-PC-30 | Inspects snapshots without unapproved modification | LO-06 |  |  |
| M00-PC-31 | Starts and safely inspects the designated readiness VM | LO-06 |  |  |
| M00-PC-32 | Uses the prebuilt vault and required M00 folder/note structure | LO-07 |  |  |
| M00-PC-33 | Uses headings, lists, checkboxes, code fences, links, and an image | LO-07 |  |  |
| M00-PC-34 | Configures Print Screen for regional selection | LO-07 |  |  |
| M00-PC-35 | Uses the approved evidence filename convention | LO-07 |  |  |
| M00-PC-36 | Produces a minimum sufficient evidence entry with observation and interpretation | LO-07 |  |  |
| M00-PC-37 | Preserves raw output and records limitation/final state where relevant | LO-07 |  |  |

## Evidence Acceptance Criteria

Accept the M00 readiness record when it:

- identifies the student and module;
- records local date/time and relevant cohort placeholders;
- records Kali, VirtualBox, storage, application, vault, VM, route, and support status;
- distinguishes student deficiency from infrastructure failure;
- contains policy acknowledgement;
- identifies unresolved blockers and assigned owner; and
- contains the instructor’s consolidated readiness decision.

Accept the M00 evidence entry when it:

- uses the approved filename format;
- identifies source and local/approved target context;
- preserves the exact command/action;
- references or includes relevant unaltered output;
- distinguishes observation, hypothesis where relevant, interpretation, and result;
- records material assistance or failure where relevant;
- records limitation and corrective action where relevant; and
- records final state where the activity changed state.

## Readiness Threshold

| Capability | Required result |
|---|---|
| Authorization and stop-work | Observed independently |
| Source, target, interface, and route verification | Observed independently |
| Linux file and permission workflow | Independently or after one correction |
| Process/service troubleshooting | With references and limited support |
| Networking state and troubleshooting | At least observed with support |
| Obsidian and evidence workflow | At least observed with support |
| Workstation/VM readiness | No unresolved critical blocker |
| Final state | No unresolved unsafe or unauthorized condition |

## Continue / Hold Decision

### Continue to later technical activity when

- safety-critical items are independently demonstrated;
- no unapproved target, route, adapter, or VM state remains;
- required access is available or an approved fallback is active;
- Linux, networking, notes, and evidence are at least usable with references/support; and
- remediation is recorded for non-critical gaps.

### Hold affected activity when

- authorization or policy misunderstanding remains unresolved;
- source/target/path verification is unreliable;
- a vulnerable target may reach an unintended external network;
- a critical workstation, application, or platform dependency is unavailable;
- the student continues after a stop condition; or
- the final state is unknown or unsafe.

A readiness hold is not an `Incomplete` course decision. The chief instructor determines remediation, replacement equipment, paired observation, recovery checks, or later progression.

## Remediation Guidance

- Re-demonstrate one decision point rather than repeating the entire block.
- Use the student notes and command reference; exact memorization is not required.
- Pair a student temporarily for observation when equipment is unavailable, then recover the individual practical.
- Use prepared output for conceptual continuity when infrastructure fails.
- Record `Infrastructure prevented observation` rather than rating the student negatively.
- Escalate workstation or VM repair to backend/range personnel.
- Do not permit a student to solve readiness problems by reconfiguring the approved baseline without authorization.

## Consolidated Readiness Record

| Field | Entry |
|---|---|
| Student |  |
| Instructor |  |
| Date/time |  |
| Authorization/stop-work |  |
| Linux workflow |  |
| Networking workflow |  |
| Workstation/VM readiness |  |
| Notes/evidence workflow |  |
| Cyber Kill Chain understanding |  |
| Infrastructure blockers |  |
| Remediation required |  |
| Decision | Ready / Ready with remediation / Hold affected activity / Infrastructure recovery required |
| Next review |  |
