---
id: PRES-M03-NOTES
title: M03 Presentation Speaker Notes
type: presentation-notes
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [presentation, scanning, enumeration, speaker-notes]
module: M03
---

# M03 Speaker Notes

## title

**Timing:** 1 minute.

Frame M03 as the conversion of an authorized range into a defensible service inventory. State that students are evaluated on decisions, interpretation, evidence, and boundaries—not command memorization.

Transition: “Before we ask what is reachable, we must prove where our traffic will originate and where it is allowed to go.”

## authorization

**Timing:** 5 minutes.

Restate the bare-metal Kali source, host-only segment, three target addresses, no gateway/DNS design, and stop-work conditions. Explain that the interface name varies and must be identified from the direct route.

Ask: “What would make you stop before the first scan?”

Expected indicators: wrong interface/address, unexpected route/gateway, target outside scope, external connectivity, missing evidence location, unclear authorization.

## objectives

**Timing:** 3 minutes.

Read the objectives as one operating chain. Clarify that selected UDP and TCP/8080 are demonstrations; complete TCP and Kioptrix enumeration are required student practice.

## scan-enum-boundary

**Timing:** 6 minutes.

Use the chain to distinguish discovery, scanning, service detection, enumeration, research, and exploitation. Ask for one statement that is an observation and one that is an inference.

Expected example: “TCP/443 returned SYN-ACK” is an observation; “the web service may be an assessment priority” is an inference.

## decision-model

**Timing:** 5 minutes.

Have students identify the point at which scope, coverage, service-specific tools, candidate research, and stop conditions are decided. Emphasize that a command is the implementation of a decision.

## target-notation

**Timing:** 4 minutes.

Explain single hosts, lists, CIDR, selected ports, and complete TCP range. Avoid ranges that include external systems. Use `-sL` only as optional awareness when discussing sanity-checking target expressions.

## host-discovery

**Timing:** 7 minutes.

Explain local ARP behavior, `-sn`, and `-Pn`. Do not describe `-Pn` as proof that a target is up. Use the prepared discovery output if the live network is unavailable.

Question: “Why might the source workstation appear in a subnet discovery result?”

Expected: it has an address on the same segment and is not automatically an assigned target.

## tcp-coverage

**Timing:** 7 minutes.

Contrast selected, common, and complete coverage. Reference the validated Windows high ports and Kioptrix TCP/32768 as examples of findings that narrow lists can miss. Start complete scans early during the practical.

## port-states

**Timing:** 8 minutes.

Use prepared outputs for open, closed, filtered, and UDP ambiguity. Require students to name the scan method and state reason. Avoid absolute firewall claims when the evidence is only no response.

## fingerprints

**Timing:** 6 minutes.

Explain service-name association, version probes, banners, signatures, CPE, and OS confidence. Use the LinuxServices broad OS guesses and exact Kioptrix Apache banner as contrasting examples.

## focused-enumeration

**Timing:** 5 minutes.

Introduce the service-enumeration template. Emphasize justified follow-up and stopping at authentication or exploitation. Preview the allowlisted scripts without reading every command.

## lab-targets

**Timing:** 5 minutes.

Orient students to the three target roles without giving complete results. State that the Windows and LinuxServices work is guided; Kioptrix is the independent readiness activity feeding M04.

## incomplete-results

**Timing:** 4 minutes in the concept block; execute the full demonstration during the practical.

Explain the intended TCP/8080 behavior and the narrow authorization. Do not use “stealth” or “bypass” as the instructional goal. The lesson is that packet construction and firewall rules affect observed state.

## candidates-not-proof

**Timing:** 5 minutes.

Model exact-term Searchsploit research from observed fingerprints. State that the Samba exact version is not established by the validated Nmap output; students must record that limitation. Search results are handed to M04 for revalidation.

## evidence

**Timing:** 4 minutes.

Show the evidence template. Emphasize copied text, `-oA`, source-side timestamps, observation versus interpretation, and target clock differences.

## troubleshooting

**Timing:** 4 minutes.

Walk the sequence once. Ask students where privilege and filtering belong. State that changing multiple variables at once weakens the evidence.

## readiness

**Timing:** 5 minutes.

Explain the M04 handoff and the no-exploitation confirmation. Require students to preserve exact Apache/mod_ssl/OpenSSL output and the Samba-version limitation.

Transition directly to the LAB-02 brief.

## appendix-syn-connect

Use during the practical before or after the connect-scan demonstration. Explain privilege and system-call differences. Avoid framing SYN as a stealth objective.

## appendix-udp

Use before the selected Windows UDP demonstration. The validated scan took approximately 106 seconds; use prepared output when the schedule or hardware cannot support live completion.

## appendix-nse

Use when introducing scripts. Show the allowlist and explain why category-wide execution is not approved. If a local script differs from the validated behavior, remove it from delivery and use prepared output.

## appendix-timing

Use only if time permits or when a scan-duration question arises. Demonstrate one controlled comparison; do not encourage arbitrary `--min-rate`, retry, or timeout experimentation during the readiness activity.
