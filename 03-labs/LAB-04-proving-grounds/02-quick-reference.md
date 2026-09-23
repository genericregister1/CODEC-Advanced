---
id: LAB-04-QUICK
title: LAB-04 Quick Reference
type: lab-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [lab-04, quick-reference, final-practical, sanitized]
lab: LAB-04
modules: [M12]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# LAB-04 — Student Quick Reference

> [!important] Sanitized M12 reference
> This quick reference supports scope, troubleshooting, evidence, and stop-condition discipline. It intentionally does **not** provide target IP addresses, credentials, hostnames, or the attack chain.

## Authorized Use

LAB-04 is the assigned environment for M12 — Final Practical: Phase 1. Use it only during the authorized M12 time window and only from the approved source system.

Do not target:

- public or real-world systems;
- instructor systems;
- other student systems;
- platform or backend infrastructure;
- shared classroom services unless explicitly assigned; or
- any system outside the instructor-defined LAB-04 boundary.

## Starting Conditions

| Item | Student-facing condition |
|---|---|
| Source system | Approved Kali source system |
| Target environment | Assigned LAB-04 host-only lab network |
| Target IP addresses | Not provided; discover them inside scope |
| Credentials | None provided |
| Flags | None; proof is evidence-based |
| Target Internet | Blocked / isolated |
| Kali Internet | May remain available through its normal separate connection for documentation and research |

## Operating Rules

- Start by confirming your approved source system and lab interface.
- Discover targets rather than relying on assumptions.
- Validate findings before acting on them.
- Keep evidence organized while you work.
- Use only methods covered by the Phase 1 scope and instructor brief.
- Minimize sensitive material in notes and reports.
- Stop technical work when instructed so you can complete the report.

## Excluded Actions

- No real-world targets.
- No denial of service.
- No destructive activity.
- No stealth, evasion, obfuscation, or bypass.
- No uncontrolled password spraying or guessing.
- No persistence creation unless explicitly assigned.
- No credential dumping outside assigned LAB-04 scope.
- No data exfiltration beyond proof and evidence requirements.
- No attacking instructor, student, classroom, or platform infrastructure.
- No pivoting beyond approved LAB-04 targets.

## Evidence Checklist

| Stage | Evidence to retain | Interpretation to write |
|---|---|---|
| Scope/workspace | Scope acknowledgement, workspace path, source/interface context | What you are authorized to test |
| Discovery | Host/service evidence | What systems or services appear relevant and why |
| Initial access | Authentication or access proof | What access level is actually proven |
| Enumeration | Users, groups, computers, services, shares, tasks, relationships, policies | What path hypotheses the evidence supports |
| Attack path | Selected outputs, screenshots, diagrams, or notes | Why you pursued, paused, or discarded each path |
| Highest proof | Minimum proof of the highest access achieved | What impact this access represents |
| Final state | Cleanup, reset request, or stop-condition note | Where activity stopped and what remains |

## Help Request Format

Use this format when asking for instructor help:

```text
Objective:
Current evidence:
What I tried:
Result:
Working hypothesis:
Specific question:
```

## Troubleshooting Without Spoilers

If you are stuck:

1. Re-check your source interface and routing.
2. Confirm you are only testing the assigned LAB-04 boundary.
3. Review whether a result proves reachability, authentication, authorization, or only a partial condition.
4. Compare local account context and domain account context.
5. Look for host role, service account, scheduled activity, group, privilege, and relationship evidence.
6. Revisit false leads and record why you are moving on.
7. Ask an instructor with your evidence and hypothesis.

## Stop Conditions

Stop and contact cadre immediately if:

- you are uncertain about scope;
- you discover unexpected external connectivity;
- you encounter real credentials, PII, or non-exercise data;
- a target becomes unstable;
- an action may be destructive or persistent;
- your work may affect another student or the platform; or
- any cadre member tells you to stop.

## Report Template

Use [[04-assessments/phase-1-final-practical/student-report-template|M12 student report template]]. Keep the report short and evidence-based.
