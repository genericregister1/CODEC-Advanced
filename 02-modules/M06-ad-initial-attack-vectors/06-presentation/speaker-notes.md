---
id: PRES-M06-NOTES
title: M06 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-28
tags: [presentation, active-directory, initial-access, speaker-notes]
module: M06
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-28
---

# M06 Speaker Notes

## title

**Timing:** 1 minute.

Frame M06 as a practical first-contact module: students begin on the internal network without domain credentials and test several different routes to a foothold. State that the module is a technique showcase and decision model, not a complete autonomous attack chain.

Transition: “Before we run anything, we need one clear start state and one clear stopping point.”

## scope-boundary

**Timing:** 3 minutes.

Confirm bare-metal Kali, host-only LAB-03, no Internet, no initial domain credentials, and individual student labs. Mention that low-privilege credentials are sometimes provided in corporate assessments, but that is context rather than the M06 baseline.

Ask: “What happens when a shell opens?”

Expected response: validate the approved identity/host context, preserve evidence, and stop before M07 enumeration.

Restate stop-work for unexpected addresses, interfaces, systems, credentials, instability, or external traffic.

## outcome-model

**Timing:** 5 minutes.

Use this slide as the central vocabulary check. Require students to describe each outcome without using the word “hash” for everything.

Correct these misconceptions:

- NetNTLMv2 challenge-response material is not a stored NT hash.
- Relay does not recover the password.
- A recovered password is not proof that remote execution is authorized or possible.
- A shell is not permission for unrestricted exploration.

Transition to the Responder demonstration only after the distinctions are understood.

## llmnr

**Timing:** 6 minutes before demonstration.

Define LLMNR correctly as Link-Local Multicast Name Resolution. Describe it as local-link fallback when conventional DNS resolution does not answer. Mention NBT-NS for awareness without turning it into another practical.

Use the sequence diagram in student notes if a fuller visual is needed. Demonstrate the placeholder workflow, direct the trigger event, classify the captured material, and complete the bounded cracking step. The laboratory password must crack; failure is a remediation condition.

Ask after the result:

- What exactly was captured?
- What made the capture possible?
- What control would remove or reduce the condition?

## smb-relay

**Timing:** 6 minutes before demonstration.

Build the prerequisites from the slide. Validate the actual LAB-03 target state instead of teaching a universal Windows default. Use the `heisenberg` to `capncook` relationship defined by the active instructor pack.

Demonstrate first, then let students replicate. Preserve the notes’ normal protected-data result and command proof. Show the interactive client branch when time permits; command execution remains the priority if the block compresses.

Ask: “Which failed prerequisite would make this relay invalid even when authentication arrives?”

Expected indicators: signing state, target eligibility, rights, service reachability, or wrong source/target relationship.

## shell-access

**Timing:** 6 minutes before rapid demonstrations.

Keep all four required shallow paths: Metasploit/password, Metasploit/hash, PsExec/password, and PsExec/hash. Demonstrate the method, let students replicate, require only the approved identity check, and close the session.

Show Metasploit background/session switching as useful workflow knowledge but not an assessed outcome.

Briefly compare:

- PsExec: SMB/service-control path and observable service artifacts;
- WMIExec and SMBExec: different mechanisms and fallback conditions;
- Evil-WinRM: requires configured and reachable WinRM plus compatible authorization.

Do not describe one method as universally stealthier.

## ipv6

**Timing:** 6 minutes before the controlled window.

Explain that mitm6 responds to DHCPv6 behavior and positions the approved source as an IPv6 DNS influence point. It is not simply “unused IPv6 DNS.”

Set the relay workflow, open the mitm6 window, direct the reboot or sign-in trigger, and stop at five minutes or earlier. The expected laboratory output may include bounded LDAP data and the instructor-directed account-creation result. Do not analyze directory artifacts here; defer analysis to M07.

State cleanup requirements. If M06 is not the final Day 3 block, backend operators restore baseline snapshots during the controlled break.

Mitigation discussion must explain that disabling IPv6 is possible but not the preferred blanket Windows recommendation.

## passback

**Timing:** 5 minutes before demonstration.

Identify the LAB-03 printer simulation at `10.10.10.50:8080`, the Debian Samba/Winbind member-server state, and `svc_printer`. Explain that the laboratory deliberately uses an unencrypted LDAP simple bind.

Demonstrate only the approved setting change and test-bind action. Students then replicate individually. Do not broaden the exercise into default-credential hunting or general web testing.

Ask: “What makes this a passback rather than credential cracking?”

Expected response: the device/application is directed to authenticate stored service credentials to a controlled destination.

## mitigation-matrix

**Timing:** 5 minutes.

Use the matrix after practical outputs are visible. Require students to link each control to the prerequisite it removes or constrains.

Key qualifications:

- current SMB signing behavior varies by platform and release; validate actual state;
- LDAP signing and channel binding are distinct controls;
- Protected Users and sensitive-account settings address specific authentication/delegation risks rather than every impersonation path;
- disabling IPv6 can create Windows side effects and is not the normal first recommendation.

## strategy

**Timing:** 12 minutes.

Keep the module’s teaching order, but explain that real method selection follows observed prerequisites, mission objective, disruption, and evidence—not a habit of always starting a listener.

Use a short scenario exercise. Give each student one condition set and ask for:

1. selected method;
2. evidence supporting eligibility;
3. expected output;
4. stop condition;
5. mitigation that would change the decision.

Password spraying and OSINT are awareness-only information sources here. Replace any notion of “scanning to generate traffic” with authentication observed during a separately authorized activity.

## readiness

**Timing:** 10 minutes, including evidence and handoff review.

Use M06-KC-01 through M06-KC-08 and the practical observation checklist. Review one compact evidence record per student.

A student may proceed when they can explain the chain and provide sufficient evidence. Safe failure is acceptable under course policy only where the method does not require a deterministic success. LLMNR cracking is deterministic in this lab and must succeed after remediation.

Close by asking each student for one M07 enumeration question. Do not permit them to answer it during M06.
