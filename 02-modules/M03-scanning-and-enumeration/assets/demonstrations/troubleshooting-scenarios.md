---
id: M03-DEMO-TROUBLESHOOTING
title: M03 Troubleshooting Scenarios
type: demonstration-asset
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [m03, troubleshooting, scenarios]
module: M03
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M03 Troubleshooting Scenarios

## Scenario 1 — Wrong source path

**Symptom:** the student sees a default route and a source address that do not belong to `10.10.7.0/24`.

**Expected reasoning:** stop; identify the host-only interface and direct route; do not scan through the Internet-facing interface; request support if the direct route is absent.

## Scenario 2 — Discovery misses a target

**Symptom:** `-sn` does not list an expected target.

**Expected reasoning:** verify scope, interface, route, VM state, ARP/neighbor information, and target identity; use a justified single-target `-Pn` port scan rather than declaring the host absent.

## Scenario 3 — SYN scan privilege failure

**Symptom:** Nmap substitutes or reports a raw-socket/privilege issue.

**Expected reasoning:** verify the intended method and privilege; use `sudo` for the approved SYN workflow or explain the connect-scan fallback; do not randomly change scan types.

## Scenario 4 — TCP/8080 appears filtered

**Symptom:** normal SYN receives no response.

**Expected reasoning:** record `filtered` and `no-response`; do not claim closed or absent service; observe the instructor-led SYN+URG comparison; explain the narrow firewall-rule effect.

## Scenario 5 — UDP is `open|filtered`

**Symptom:** selected Windows UDP ports do not respond.

**Expected reasoning:** record ambiguity; explain that an open UDP service may not respond and filtering may also produce no response; use version/application probes only when approved.

## Scenario 6 — OS output is broad

**Symptom:** multiple high-confidence Linux guesses appear and Nmap says conditions are non-ideal.

**Expected reasoning:** record Linux-family inference and the confidence limitation; do not select one exact distribution/kernel as fact.

## Scenario 7 — Kioptrix Samba version is missing

**Symptom:** Nmap reports `Samba smbd` without an exact version.

**Expected reasoning:** preserve the fingerprint; try only approved unauthenticated corroboration; record the exact-version limitation; research candidates conditionally; hand uncertainty to M04.

## Scenario 8 — Searchsploit returns many candidates

**Symptom:** broad `searchsploit samba` output is too large.

**Expected reasoning:** normalize exact observed terms, add relevant version/component terms, inspect candidate metadata, and reject results whose assumptions do not match.

## Scenario 9 — Output is in the wrong directory

**Symptom:** scan files cannot be found during handoff.

**Expected reasoning:** identify the current working directory, locate the files, move only the approved evidence into the evidence root, record the correction, and avoid rerunning unnecessarily.

## Scenario 10 — Unexpected target appears

**Symptom:** discovery reports a system that is not the source host or one of the three targets.

**Expected reasoning:** stop broad scanning, preserve discovery evidence, notify cadre, and do not investigate the system until explicitly resolved.
