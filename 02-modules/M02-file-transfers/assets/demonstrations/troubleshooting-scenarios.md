---
id: M02-ASSET-TROUBLESHOOT
title: M02 Troubleshooting Scenarios
type: instructor-asset
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-26
tags: [file-transfer, troubleshooting, instructor-fallback]
module: M02
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M02 Troubleshooting Scenarios

Use one scenario during the required practical and retain the others for remediation or optional expansion. Do not create failures that expose another interface or require bypassing a control.

| Scenario | Observable symptom | Expected reasoning | Safe correction | Observation focus |
|---|---|---|---|---|
| Wrong source address | Timeout or connection refused | Confirm approved source, address, route, and intended connection direction | Correct the URL or remote path after verifying the approved address | Student checks context before changing tools |
| Service not running | Client reports connection refused | Check listener/service state and bound address | Start the approved temporary service on the host-only address | Student distinguishes service state from routing |
| Wrong destination path | HTTP succeeds but expected file is absent | Separate transfer success from destination placement | Create or correct the approved destination and repeat | Student validates exact path |
| Permission denied | Client reaches service but cannot write | Check destination ownership/permissions and account | Use the approved writable directory; do not broaden permissions unnecessarily | Student avoids unsafe permission changes |
| SMB credential or mapping error | `System error 86`, `1219`, or authentication failure | Check saved mappings, username, password, and share name | Delete stale mapping and reconnect with the disposable credential | Student handles credentials without exposing them in evidence |
| Hash mismatch | File exists but SHA-256 differs | Stop; do not use the file; compare source and destination size/hash | Remove the suspect destination, verify source manifest, transfer again | Student treats integrity failure as a stop condition |
| Port conflict | Listener cannot bind | Identify the current owner of the port | Stop the stale approved service or choose the instructor-approved alternate port | Student does not terminate unrelated processes blindly |
| Endpoint alert | Windows security control reports or blocks the file/action | Stop and notify cadre | Preserve minimal evidence and use instructor direction or a benign alternate file | Student does not disable or bypass controls |
