---
id: PRES-M02-NOTES
title: M02 Presentation Speaker Notes
type: presentation-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [presentation, file-transfer, delivery]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Speaker Notes

## title

**Timing:** 1 minute.

Set the outcome: a small number of reliable workflows plus a decision model. Pause for interpretation after the subtitle.

## purpose

**Timing:** 2 minutes.

Ask for one later-course reason to move a file. Correct examples include an approved tool, archive, evidence file, or configuration sample. Emphasize that operational success includes integrity and final state.

## boundary

**Timing:** 2 minutes.

State that every example uses controlled benign local files. M02 contains no payload execution, public download, sensitive-file movement, or control bypass. Students stop on endpoint alerts.

## outcomes

**Timing:** 2 minutes.

Connect the four workflows to the practical. Explain that optional methods remain in student notes but do not compete with readiness time.

## roles

**Timing:** 3 minutes.

Use the diagram to separate file roles from connection roles. Ask students to name source, destination, client, and service before discussing commands.

## pull-example

**Timing:** 2 minutes.

Ask which direction the TCP connection begins and which direction the file moves. Expected: Ubuntu to Kali for the request; Kali to Ubuntu for file content.

## push-example

**Timing:** 2 minutes.

Show that SMB upload has connection and file movement in the same broad direction, but “upload” still needs a reference point.

## decision-model

**Timing:** 4 minutes.

Walk the diagram in short units. The method is selected only after authorization, source/destination, systems/tools, and direction are known. Do not let students jump directly to a remembered command.

## core-methods

**Timing:** 2 minutes.

Explain why HTTP, SCP, and SMB form the core portfolio. HTTP is the baseline; SCP adds authenticated encrypted transfer; SMB provides Windows share semantics and later AD relevance.

## network-state

**Timing:** 1 minute.

Reinforce no gateway, DNS, or Internet. The interface name is deployment-specific; the address and route are authoritative.

## listener-control

**Timing:** 2 minutes.

Explain `--bind` and `--directory`. Mention that Python HTTP is a temporary development server and must not serve uncontrolled directories.

## linux-http

**Timing:** 2 minutes.

Break down `--fail`, `--show-error`, `--location`, and `--output`. `wget` is compared rather than practised as a separate lesson.

## windows-http

**Timing:** 2 minutes.

The delivered shell is Windows PowerShell 5.1. Use `-UseBasicParsing` and write `curl.exe` explicitly to avoid alias ambiguity.

## certutil

**Timing:** 3 minutes including demonstration.

Use only `m02-transfer-note.txt` from Kali HTTP. Verify the hash after download. Explain living-off-the-land as use of an installed native utility, not concealment or authorization. If blocked, use prepared output and do not disable controls.

## scp

**Timing:** 2 minutes.

Emphasize remote path syntax and host identity. A host-key warning is an identity question, not a prompt to delete records automatically.

## smb

**Timing:** 2 minutes.

Preview authenticated Impacket SMB. Do not display the password on the slide or preserve it in evidence. Explain mapped-drive and UNC path options.

## verification

**Timing:** 2 minutes.

Ask what a 200 response or “file copied” message fails to prove. Expected: exact destination and file integrity.

## hash-example

**Timing:** 2 minutes.

Explain what matching SHA-256 proves and does not prove. It does not establish authorization, provenance, safety, or cleanup.

## evidence

**Timing:** 2 minutes.

Link fields to the course lightweight evidence report. Prefer copied text output over screenshots for commands and hashes.

## troubleshooting

**Timing:** 3 minutes.

Require students to state the next check before changing tools. Use one symptom: connection refused. Expected first technical checks are service state and bound address, after authorization and context are confirmed.

## stop-conditions

**Timing:** 2 minutes.

Read only the first few items, then ask students for the rest. Stress integrity mismatch, endpoint alerts, unintended routes, and secret leakage.

## cleanup

**Timing:** 1 minute.

Cleanup is an observable part of readiness. Stopping a client is not the same as stopping the temporary service.

## readiness

**Timing:** 1 minute.

Explain reference-assisted independent performance. Optional methods cannot compensate for a missing core observation.

## core-summary

**Timing:** 1 minute.

Ask students to reconstruct the operating chain without reading. Transition directly to LAB-01 first-contact checks.

## optional-boundary

**Timing:** Appendix; no core time.

Use only after core readiness. State the available extension choices and select no more than one normal extension.

## optional-raven

**Timing:** Appendix.

Clarify that Raven adds HTTP upload. Stunnel is a separate TLS terminator. Validate the installed Raven multipart field before delivery.

## optional-ftp

**Timing:** Appendix.

Keep FTP to one authenticated workflow on TCP/2121. Do not introduce anonymous write or active/passive theory unless resolving a concrete lab issue.

## optional-base64

**Timing:** Appendix.

Use a small benign file. Require the phrase “encoding is not encryption” and compare hashes after decoding.
