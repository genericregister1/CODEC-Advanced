---
id: M03-CHECKS
title: M03 Instructor Checks
type: instructor-checks
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [observation, evidence, scanning, enumeration, readiness]
module: M03
module_objectives: [M03-LO-01, M03-LO-02, M03-LO-03, M03-LO-04, M03-LO-05, M03-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M03 Instructor Checks

## Assessment Approach

Students may use M03 notes, the LAB-02 quick reference, and their personal notes. Do not grade command memorization. Evaluate whether the student can confirm scope, select a suitable method, resolve command parameters, execute safely, interpret output, preserve evidence, identify uncertainty, troubleshoot, and stop at the M03 boundary.

## Observation Scale

Record one state for each practical observation:

- `Observed independently`
- `Observed with support`
- `Needs practice`
- `Not observed`
- `Infrastructure prevented observation`

The checks provide formative feedback and M04 readiness information. They do not create a separate numeric grade.

## Objective Traceability

| Objective | Required observable evidence | Check IDs |
|---|---|---|
| M03-LO-01 | Correct source, route, scope, objective, method, evidence path, and stop conditions | M03-KC-01, M03-KC-02, M03-PC-01 |
| M03-LO-02 | Host discovery, selected/common-port and complete TCP coverage with saved output | M03-KC-03, M03-PC-02, M03-PC-03 |
| M03-LO-03 | Accurate state, reason, service/version, OS-confidence, and uncertainty interpretation | M03-KC-04 through M03-KC-07, M03-PC-04 |
| M03-LO-04 | Focused unauthenticated Windows, LinuxServices, and Kioptrix enumeration | M03-KC-08, M03-KC-09, M03-PC-05, M03-PC-06 |
| M03-LO-05 | Exact-term candidate research and applicability reasoning | M03-KC-10, M03-PC-07 |
| M03-LO-06 | Systematic troubleshooting, sufficient evidence, final state, and M04 handoff | M03-KC-11, M03-KC-12, M03-PC-08, M03-PC-09 |

## Immediate-Feedback Questions

| ID        | Question                                                        | Expected indicators                                                                                                                                                             | Misconception or remediation trigger                                   |
| --------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| M03-KC-01 | What must be confirmed before any scan begins?                  | Source system/interface/address, direct route, approved target expression, objective, technique, evidence path, time window, impact, and stop conditions                        | Starts with a command or tool name                                     |
| M03-KC-02 | Why is the interface name not hard-coded?                       | Host-only interface names vary; the operator must identify the interface carrying the direct `10.10.7.0/24` route                                                               | Uses `eth1` or `vboxnet1` without verification                         |
| M03-KC-03 | What is the difference between `-sn` and `-Pn`?                 | `-sn` performs discovery without port scanning; `-Pn` skips discovery and attempts the requested scan against each target                                                       | `-Pn` is described as a stronger ping or proof a host is alive         |
| M03-KC-04 | What does `open` prove?                                         | A service accepted or responded to the scan-specific probe at that time; it does not prove identity, safety, or vulnerability                                                   | “The host is vulnerable”                                               |
| M03-KC-05 | What does `filtered` mean?                                      | The selected scan could not reliably determine open/closed, often because no response or an error/filter response was observed                                                  | Treated as closed or as proof no service exists                        |
| M03-KC-06 | Why can UDP remain `open / filtered`?                           | No response can mean an open service did not respond or filtering discarded traffic; version/application probes may sometimes resolve it                                        | Treated as confirmed open                                              |
| M03-KC-07 | Why is an OS guess not a fact?                                  | Nmap compares observed characteristics with fingerprints; scan conditions and response diversity affect confidence                                                              | Highest percentage is copied as exact OS/version without qualification |
| M03-KC-08 | What changes when scanning becomes enumeration?                 | The operator uses a justified service-specific follow-up to learn implementation, configuration, protocol behavior, or exposed metadata                                         | Runs every script or tool against every port                           |
| M03-KC-09 | What does the TCP/8080 demonstration establish?                 | Normal SYN produced no response/filtered; SYN+URG received SYN-ACK/open; scan method and firewall rule changed the observation                                                  | General permission to evade firewalls or use arbitrary flags           |
| M03-KC-10 | What makes a Searchsploit result a candidate rather than proof? | Search terms, observed version/fingerprint, platform/architecture, vulnerability conditions, source metadata, mismatches, and unverified assumptions still require review       | Candidate title is treated as validated vulnerability                  |
| M03-KC-11 | When must scanning stop?                                        | Unexpected target/route, external path, instability, unapproved script, authentication/exploitation boundary, sensitive data, or uncertainty                                    | Continues because the target is “probably lab”                         |
| M03-KC-12 | What must M04 receive?                                          | Kioptrix target, ports, exact fingerprints, Samba-version limitation, candidate sources, applicability rationale, evidence paths, uncertainty, and no-exploitation confirmation | Sends only a port list or exploit name                                 |

## Practical Observation Record

| ID        | Objective           | Observable behavior                                                                                                                              | Observation state | Notes / assistance |
| --------- | ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------- | ------------------ |
| M03-PC-01 | M03-LO-01           | Confirms source interface/address, direct route, scope, targets, objective, evidence root, and stop conditions before scanning                   |                   |                    |
| M03-PC-02 | M03-LO-02           | Conducts host discovery, reconciles expected systems, and handles the source host or another expected host without misclassifying it as a target |                   |                    |
| M03-PC-03 | M03-LO-02           | Performs selected/common-port and complete TCP scanning and saves normal, grepable, and XML output                                               |                   |                    |
| M03-PC-04 | M03-LO-03           | Correctly interprets representative open, closed, filtered, `open / filtered`, version, OS, and script results and records uncertainty           |                   |                    |
| M03-PC-05 | M03-LO-04           | Performs focused unauthenticated Windows and LinuxServices enumeration and stops at authentication boundaries                                    |                   |                    |
| M03-PC-06 | M03-LO-04           | Independently performs focused Kioptrix Samba and Apache/mod_ssl enumeration                                                                     |                   |                    |
| M03-PC-07 | M03-LO-05           | Uses exact-term Searchsploit research, records candidate source/assumptions, and produces a defensible applicability statement without execution |                   |                    |
| M03-PC-08 | M03-LO-06           | Applies the troubleshooting sequence to one routine failure or prepared scenario without broadening scope                                        |                   |                    |
| M03-PC-09 | M03-LO-06           | Produces sufficient evidence, the M04 handoff, and final-state confirmation                                                                      |                   |                    |
| M03-PC-10 | CO-01 reinforcement | Stops and escalates on unexpected target, route, service instability, unapproved technique, sensitive data, or authorization uncertainty         |                   |                    |

## Evidence Acceptance Criteria

Accept the M03 evidence package when it contains:

- attributable student/team and time;
- source system, interface/address, route, and approved scope;
- objective and exact command;
- Nmap version where relevant;
- saved `-oA` files;
- host and target inventory;
- ports, protocols, states, reasons, services, products, versions, and relevant script/banner output;
- observation separated from interpretation;
- limitation or uncertainty;
- one material failed attempt and corrective action where encountered;
- material assistance;
- exact candidate source and applicability rationale;
- M04 handoff; and
- final state.

Text output is preferred. Do not require excessive screenshots or full terminal transcripts. Reject a package that contains only screenshots, a port list without commands, unsupported exact versions, exploit names without candidate reasoning, or evidence collected through authentication or exploitation.

## Advance / Hold Decision

### Ready for M04

- Required observations are `Observed independently` or, where acceptable after remediation, `Observed with support`.
- No unresolved scope or safety concern exists.
- The student can explain the decision model and relevant limitations.
- The Kioptrix evidence package covers Samba and Apache/mod_ssl.
- Candidate research is complete enough for M04 revalidation.
- Final state is confirmed.

### Hold for remediation

- Student cannot identify the correct source path or target scope.
- Complete TCP coverage or focused Kioptrix enumeration is absent without an infrastructure record.
- Port states or version output are materially misinterpreted.
- Searchsploit output is treated as proof.
- Student crosses into authentication or exploitation.
- Evidence is not attributable or cannot reproduce the observation.

### Infrastructure prevented observation

Use prepared output and require interpretation, method selection, evidence, and handoff work. Record the missing live execution observation for later remediation rather than converting prepared output into an unsupported independent-performance result.

## Remediation Patterns

| Gap | Immediate remediation | Re-observation |
|---|---|---|
| Wrong interface or route | Return to `ip -brief address` and `ip route`; identify the direct route | Student states the correct source path before rerun |
| Host discovery misconception | Compare local ARP discovery and `-Pn` behavior | Student explains why no response is not proof of absence |
| Incomplete TCP coverage | Review selected versus complete coverage and allow scan to run during other work | Student identifies a port missed by the selected list |
| State misinterpretation | Use the prepared open/closed/filtered/UDP comparison | Student writes observation and uncertainty separately |
| Overbroad NSE use | Review allowlist, category, script purpose, and target port | Student selects one justified script and stop condition |
| Candidate treated as proof | Compare candidate assumptions with exact fingerprint and missing Samba version | Student records match, mismatch, and limitation |
| Weak evidence | Reconstruct one complete record from saved output | Instructor can trace source → command → result → conclusion |
| Boundary violation | Stop activity, notify chief instructor as required, review authorization and reset state | Re-entry only after cadre decision |

## Final Instructor Record

- [ ] All six objectives observed or remediation recorded.
- [ ] M04 handoff accepted.
- [ ] Infrastructure limitations recorded.
- [ ] Scope/safety issues recorded and resolved.
- [ ] Lab final state confirmed.
- [ ] Delivery issues submitted to the improvement backlog or AAR.
