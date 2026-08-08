---
id: P1-FP-MILESTONES
title: M12 Milestone Matrix
type: milestone-matrix
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-08
tags: [milestones, final-practical, instructor]
phase: phase-1-final-practical
module: M12
---
# M12 Milestone Matrix

> [!danger] Instructor-only
> NLT means “no later than.” This matrix guides instructor support. Do not distribute to students.

## Timing Assumptions

M12 has an eight-hour maximum allocation including briefing, independent work, reporting, and debrief. The timings below assume a 30-minute opening brief and a protected report/debrief closeout. Adjust within the active POI only when the chief instructor records the adaptation.

| Checkpoint | NLT time after start | Evidence that confirms checkpoint | Common blocker | Appropriate support level | Escalate to stronger hint when | Restore snapshot or reset when |
|---|---:|---|---|---|---|---|
| Scope/workspace ready | 0:30 | Scope acknowledgement, workspace, evidence plan, correct source/interface awareness | Student begins tools without scope or evidence structure | Level 1 | Student cannot state target boundary after clarification | N/A |
| LAB-04 discovery underway | 1:00 | Bounded host discovery and initial service inventory from approved interface | Wrong interface, target VMs paused, scans outside scope | Level 2–3 | No valid host/service evidence by 1:00 | Lab interface or VM state invalid |
| Domain infrastructure identified | 1:30 | Evidence-supported identification of likely DC/domain services and workstations | Student misses service indicators or trusts guessed values | Level 2–3 | No domain/service role hypothesis by 1:30 | DNS/domain services fail validation |
| Initial foothold or authentication-material path identified | 2:00 | Evidence of viable initial-access method or captured/recoverable material | Student waits for credentials or misses network/authentication behavior | Level 3 | No initial-access hypothesis by 2:00 | Trigger/source behavior is broken |
| First valid domain user or equivalent foothold | 2:30 | Valid low-privilege identity, authentication proof, or documented supported failure | Material not recovered, validation confused, scope uncertainty | Level 3–4 | No valid identity by 2:30 and method evidence exists | Capture/credential validation path fails due to lab issue |
| AD enumeration producing path hypotheses | 3:30 | Users/groups/computers/policies/relationships/host roles with interpretation | Tool auth context wrong, stale BloodHound/import, insufficient ACL data | Level 3–4 | No plausible path by 3:30 | Domain services or collection consistently fail across students |
| Workstation access or clear next path | 4:30 | Evidence of host access escalation/lateral movement or well-supported alternate path | Valid credential not tested across roles; authentication mistaken for admin | Level 3–4 | Student loops on dead host or false lead past 4:30 | Workstation trust/WinRM/SMB state invalid |
| Privilege-bridge candidate identified | 5:30 | Scheduled task/service/delegated relationship or equivalent path hypothesis | Does not inspect host tasks/scripts/rights; AD CS rabbit hole | Level 4 | No privilege-bridge candidate by 5:30 | Intended task/delegation missing or broken |
| Highest compromise attempt underway | 6:30 | Student is attempting DCSync/domain-level proof or highest supported partial proof | Membership/rights/token refresh confusion; excessive credential material | Level 4–5 | Student has correct evidence but cannot execute proof before report block | Final rights path invalid in baseline |
| Technical work stops | 7:15 | Student stops activity and begins final report/evidence packaging | Student keeps chasing technical steps | Level 1 | Student ignores report deadline | Safety/scope issue |
| Report submitted and final state recorded | 8:00 | Minimal report, evidence references, highest proof/limitation, cleanup/reset note | Overlong report, missing proof, no final-state statement | Level 2–4 | Required fields still absent near closeout | Reset state uncertain or unsafe |

## Instructor Notes

- These timings are not student deadlines; they are instructor awareness triggers.
- Students may be ahead on one path and behind on another. Assess the evidence pattern, not the exact step name.
- Domain compromise is intended. A partial outcome can still be acceptable when methodology and evidence are strong.
- Stronger hints are appropriate when a student is blocked on setup, tool syntax, or a single issue that prevents broader assessment.
- Record material assistance in [[instructor-control|Instructor Control]].
