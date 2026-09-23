---
id: EXT-008-STUDENT
title: EXT-008 Local Enumeration and Share Discovery Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [course-extension, windows, enumeration, shares, sensitive-data, student]
extension: EXT-008-local-enum-and-share-discovery
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - sensitive-file-evidence-handling
  - broad-share-enumeration
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-008 — Local Enumeration and Share Discovery

## How to Use This Extension

This extension may or may not be delivered live. It is still included in the student package as a standalone self-study guide for approved lab, cyber-range, or explicitly authorized environments.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Use only authorized workflow and instructor-approved or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** PrivescCheck, winPEAS, Snaffler  
**Manual focus:** Local Windows misconfiguration enumeration, privilege-escalation assessment support, SMB share discovery, and sensitive-file exposure review  
**Expected operator platform:** Windows workstation or Windows server inside an authorized lab or engagement scope  
**Related course extensions:** [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006-windows-tooling]], [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]], [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010-ghostpack-toolset]]


> [!warning] Tool-assisted enumeration is not a replacement for methodology
> Automated enumeration tools are fast, efficient, and highly useful for triage, but they must not be treated as the sole source of truth or as a replacement for disciplined manual enumeration. These tools can miss findings, misclassify issues, produce false positives, or fail silently because of permissions, endpoint controls, execution policy, network segmentation, language/runtime issues, or incomplete context. They can also generate operational noise through file access, registry queries, network connections, SMB share walking, LDAP lookups, process inspection, or security-control checks, so always run them within the approved rules of engagement and test window. Use automated results as leads: validate important findings manually, understand the underlying misconfiguration, document the exact evidence path, and explain the business impact rather than simply copying tool output into the report.

> [!warning] Authorized-use boundary
> These tools can reveal sensitive files, credentials in configuration files, weak permissions, internal documents, local privilege-escalation indicators, and share-access issues. Run them only on approved hosts, accounts, shares, domains, and time windows defined by the rules of engagement.

> [!important] Manual scope
> This course extension treats the tools as **enumeration and validation aids**. It does not require exploitation, payload placement, persistence, credential abuse, or destructive modification. Findings should be validated through controlled review and documented as security control gaps.

***

## Where this course extension fits

This course extension is used after the operator has a legitimate Windows execution context in the assessment environment. That context may be:

- a provided Windows jump host;
- a domain-joined assessment workstation;
- a lab VM provided to students;
- a client-approved workstation used for internal testing;
- a low-privileged test account session;
- an administrative test account session used for audit validation.

The operational question is not simply “can a tool find privilege escalation?” A better professional framing is:

| Assessment question | Useful tool |
|---|---|
| What local configuration issues exist on this Windows host? | PrivescCheck, winPEAS |
| Are services, scheduled tasks, autoruns, or writable paths misconfigured? | PrivescCheck, winPEAS |
| Are security controls, local policy, installed software, or network context useful for risk assessment? | winPEAS, native Windows commands |
| Are readable SMB shares exposing sensitive data? | Snaffler |
| Are files with secrets, deployment artifacts, scripts, or backups broadly readable? | Snaffler |
| Which automated findings deserve manual validation? | All tools, plus native verification |

> [!tip] Course positioning
> This is a safe and useful course extension for students because the core task is **enumeration, evidence collection, and validation discipline**. The teaching outcome is to move from noisy tool output to clean, defensible findings.

***

## Operating model

Use this sequence for controlled assessments:

1. **Confirm scope.** Record hostnames, IP ranges, domains, file servers, accounts, and test window.
2. **Prepare folders.** Separate tools, transcripts, raw output, parsed findings, and report artifacts.
3. **Record versions and hashes.** Hash each binary or script before execution.
4. **Run minimal baseline first.** Prefer one local enumeration pass before broader or extended checks.
5. **Save raw output.** Keep raw logs in protected evidence storage.
6. **Extract findings.** Convert noisy output into validated issues with context.
7. **Validate carefully.** Use read-only checks where possible.
8. **Protect secrets.** Mask sensitive values in notes and reports.
9. **Clean up.** Remove temporary working copies when required by the engagement.
10. **Map hardening actions.** Every finding should have a remediation path.

> [!note] Read-only principle
> These tools are most valuable when used as discovery and validation instruments. Do not modify services, scheduled tasks, registry values, file permissions, or share contents unless the rules of engagement explicitly include remediation testing or exploitation validation.

***

## Recommended folders

Recommended layout for this course extension:

```text
C:\Engagements\<Client>\Tools\06-local-enum-share-discovery\
  PrivescCheck\
    PrivescCheck.ps1
    README-version.txt
  winPEAS\
    winPEASx64.exe
    winPEASx86.exe
    README-version.txt
  Snaffler\
    Snaffler.exe
    README-version.txt
  Checksums\
    tool-hashes.txt

C:\Engagements\<Client>\Evidence\06-local-enum-share-discovery\
  00-transcripts\
  01-host-baseline\
  02-privesccheck\
  03-winpeas\
  04-snaffler\
  05-validation-notes\
  06-report-artifacts\
  99-raw-sensitive\
```

> [!important] Sensitive output folder
> `99-raw-sensitive` is for raw files that may contain secrets, internal file paths, usernames, configuration content, or document names. Restrict access and avoid copying these files into student notes or report drafts.

Optional helper variables:

```powershell
$Client = "<Client>"
$Root = "C:\Engagements\$Client"
$Tools = "$Root\Tools\06-local-enum-share-discovery"
$Evidence = "$Root\Evidence\06-local-enum-share-discovery"
$Stamp = Get-Date -Format yyyyMMdd-HHmmss
```

Create folders:

```powershell
$Paths = @(
  "$Tools\PrivescCheck",
  "$Tools\winPEAS",
  "$Tools\Snaffler",
  "$Tools\Checksums",
  "$Evidence\00-transcripts",
  "$Evidence\01-host-baseline",
  "$Evidence\02-privesccheck",
  "$Evidence\03-winpeas",
  "$Evidence\04-snaffler",
  "$Evidence\05-validation-notes",
  "$Evidence\06-report-artifacts",
  "$Evidence\99-raw-sensitive"
)

$Paths | ForEach-Object { New-Item -ItemType Directory -Path $_ -Force | Out-Null }
```

***

## Evidence and transcript standard

Start a transcript before running tools:

```powershell
$Stamp = Get-Date -Format yyyyMMdd-HHmmss
Start-Transcript -Path "$Evidence\00-transcripts\local-enum-share-$env:COMPUTERNAME-$Stamp.txt"
```

Record host context:

```powershell
whoami /all | Out-File "$Evidence\01-host-baseline\whoami-all-$env:COMPUTERNAME-$Stamp.txt"
hostname | Out-File "$Evidence\01-host-baseline\hostname-$env:COMPUTERNAME-$Stamp.txt"
ipconfig /all | Out-File "$Evidence\01-host-baseline\ipconfig-all-$env:COMPUTERNAME-$Stamp.txt"
net user | Out-File "$Evidence\01-host-baseline\local-users-$env:COMPUTERNAME-$Stamp.txt"
net localgroup | Out-File "$Evidence\01-host-baseline\local-groups-$env:COMPUTERNAME-$Stamp.txt"
```

Hash tool files:

```powershell
Get-FileHash "$Tools\PrivescCheck\PrivescCheck.ps1" -Algorithm SHA256 | Tee-Object -FilePath "$Tools\Checksums\tool-hashes.txt" -Append
Get-FileHash "$Tools\winPEAS\winPEASx64.exe" -Algorithm SHA256 | Tee-Object -FilePath "$Tools\Checksums\tool-hashes.txt" -Append
Get-FileHash "$Tools\Snaffler\Snaffler.exe" -Algorithm SHA256 | Tee-Object -FilePath "$Tools\Checksums\tool-hashes.txt" -Append
```

> [!tip] Evidence quality
> Tool output is not a finding by itself. A finding should contain affected asset, observed condition, business impact, validation evidence, scope note, and remediation guidance.

***

## Tool selection matrix

| Situation | Recommended first tool | Why |
|---|---|---|
| You have a normal user shell on one Windows host | PrivescCheck or winPEAS | Fast local misconfiguration baseline |
| You need PowerShell-native output and report formats | PrivescCheck | Script-based checks and structured reports |
| You need broad “what is interesting on this host?” triage | winPEAS | Wide local enumeration coverage |
| You need to compare automated checks from two independent tools | PrivescCheck + winPEAS | Reduces single-tool blind spots |
| You have AD credentials and SMB share review is in scope | Snaffler | Finds readable shares and sensitive file indicators |
| You are on a production host with strict monitoring | Start with native commands and limited tool execution | Lower operational noise |
| You are preparing a formal report | Use all raw output as backing evidence, but report only validated findings | Improves defensibility |

***

## PrivescCheck

**Tool:** PrivescCheck  
**Runtime:** PowerShell  
**Best use:** Local Windows privilege-escalation misconfiguration enumeration  
**Typical permissions:** Designed to produce useful output as a low-privileged user; some checks may produce richer results with elevated rights  
**Primary output style:** Console plus optional TXT, HTML, CSV, and XML reports depending on version

PrivescCheck is a standalone PowerShell script. Its project documentation describes it as a tool for identifying Local Privilege Escalation vulnerabilities that usually come from Windows configuration issues or bad practices. The same documentation notes that `PrivescCheck.ps1` is standalone and does not require cloning the full repository.

> [!warning] Authorization and endpoint controls
> PowerShell-based enumeration may be logged or blocked by endpoint controls. Do not disable controls or change policy outside the rules of engagement. If a client or lab requires signed scripts, use the approved signed copy.

## Assessment purpose

PrivescCheck is useful for identifying and documenting issues such as:

- weak service permissions;
- weak file and directory permissions;
- unquoted service paths;
- AlwaysInstallElevated policy exposure;
- scheduled task misconfigurations;
- autorun and startup locations;
- stored credential artifacts;
- UAC and local policy posture;
- interesting local groups and privileges;
- security control posture indicators;
- configuration audit items.

## Requirements

| Requirement | Notes |
|---|---|
| PowerShell | Run from Windows PowerShell where possible. Confirm version and language mode. |
| Script execution approval | Execution policy and script signing requirements are environment-specific. |
| Local read access | Most checks are local enumeration; some output depends on current user rights. |
| Evidence path | Use report output and transcript logging for repeatability. |

Recommended prep:

```powershell
cd "$Tools\PrivescCheck"
Get-FileHash .\PrivescCheck.ps1 -Algorithm SHA256
Get-Help .\PrivescCheck.ps1 -ErrorAction SilentlyContinue
```

## Common options and modes

Exact parameters may vary by release. Check the script help or project documentation before a formal assessment.

| Option | Purpose | Practical use |
|---|---|---|
| `Invoke-PrivescCheck` | Run base checks | First local baseline |
| `-Extended` | Include extended checks | Richer host context and additional detail |
| `-Audit` | Include audit-oriented checks | Useful for posture review and formal reporting |
| `-Report <base>` | Set report filename base | Repeatable evidence naming |
| `-Format TXT,HTML` | Generate human-readable reports | Good for manual review |
| `-Format CSV,XML` | Generate machine-readable reports | Good for parsing and tracking |
| `-Experimental` | Include unstable checks | Lab use only unless explicitly approved |

> [!note] Execution policy note
> Some public examples use process-level execution-policy changes. In this course manual, treat that as an environment-specific administrative decision. Use approved execution methods and document what was used.

## Common authorized workflows

### Workflow 1: Basic local baseline

Purpose: quickly identify major local misconfiguration indicators.

```powershell
cd "$Tools\PrivescCheck"
. .\PrivescCheck.ps1
Invoke-PrivescCheck | Tee-Object -FilePath "$Evidence\02-privesccheck\privesccheck-basic-$env:COMPUTERNAME-$Stamp.txt"
```

### Workflow 2: Extended report set

Purpose: produce a human-readable evidence package for manual review.

```powershell
cd "$Tools\PrivescCheck"
. .\PrivescCheck.ps1
Invoke-PrivescCheck -Extended -Report "$Evidence\02-privesccheck\PrivescCheck-$env:COMPUTERNAME-$Stamp" -Format TXT,HTML
```

### Workflow 3: Audit-ready structured output

Purpose: produce files that can be parsed later or used for report traceability.

```powershell
cd "$Tools\PrivescCheck"
. .\PrivescCheck.ps1
Invoke-PrivescCheck -Extended -Audit -Report "$Evidence\02-privesccheck\PrivescCheck-$env:COMPUTERNAME-$Stamp" -Format TXT,HTML,CSV,XML
```

### Workflow 4: Focused review after a finding appears

Purpose: avoid over-reporting tool noise.

```powershell
Select-String -Path "$Evidence\02-privesccheck\*.txt" -Pattern "AlwaysInstallElevated","Unquoted","Writable","Service","Credential" | Out-File "$Evidence\05-validation-notes\privesccheck-review-index-$env:COMPUTERNAME-$Stamp.txt"
```

## Review checklist

For every PrivescCheck candidate finding, capture:

| Review item | Example validation |
|---|---|
| Affected asset | Hostname, IP, OS version |
| Current user context | `whoami /all` output |
| Object involved | Service name, path, registry key, scheduled task, group |
| Permission evidence | ACL or policy output |
| Risk condition | Why this creates escalation or exposure risk |
| Scope status | In scope / out of scope / lab-only |
| Remediation | Permission fix, policy change, service reconfiguration |

## Common false-positive areas

- writable directories that are not actually in an execution path;
- unquoted service paths where no writable parent path exists;
- policy settings inherited from hardened GPOs that override local values;
- stored artifacts that are stale, disabled, or non-sensitive after review;
- administrative context results misinterpreted as low-privileged exposure.

> [!tip] Validation discipline
> A weak path or weak permission is only reportable when the access is real, reachable by an in-scope identity, and connected to a plausible business-impact condition.

***

## winPEAS

**Tool:** winPEAS  
**Runtime:** Native Windows executable; project variants may include architecture-specific builds  
**Best use:** Broad local host enumeration for privilege-escalation indicators and exposure review  
**Typical permissions:** Useful as a low-privileged user; some data depends on local rights  
**Primary output style:** Color-coded console output; redirectable text output

winPEAS is part of the PEASS-ng ecosystem and is commonly used to identify Windows misconfigurations and privilege-escalation indicators. Public documentation describes it as an automated Windows enumeration tool for identifying misconfigurations and vulnerabilities that could lead to privilege escalation.

> [!warning] Operational noise
> winPEAS can be noisy and may trigger endpoint alerts. In professional engagements, coordinate execution with the test window, monitoring expectations, and evidence-handling requirements.

## Assessment purpose

winPEAS is useful for broad local triage across:

- users, groups, and privileges;
- UAC and local policy posture;
- services and service permissions;
- process and executable paths;
- scheduled tasks;
- autoruns and startup locations;
- writable folders and weak ACLs;
- installed software;
- hotfix and OS context;
- network configuration;
- firewall and Defender posture indicators;
- environment variables;
- interesting files and credential references.

## Requirements

| Requirement | Notes |
|---|---|
| Correct architecture | Prefer x64 on 64-bit systems; keep x86 available for older hosts. |
| Console capture | Redirect output or use transcript because output can be long. |
| Local execution approval | Some clients may require pre-approved hashes or allowlisted binaries. |
| Offline review plan | Raw output is often too noisy for direct reporting. |

Recommended prep:

```powershell
cd "$Tools\winPEAS"
Get-FileHash .\winPEASx64.exe -Algorithm SHA256
.\winPEASx64.exe -h
```

If `-h` is not supported by the exact build, run the binary in a lab first and record the observed supported options in `README-version.txt`.

## Common argument patterns

The exact supported arguments differ by winPEAS build and release. Validate with the binary you are using.

| Pattern | Purpose | Notes |
|---|---|---|
| `.\winPEASx64.exe` | Default broad enumeration | Best first lab run |
| `.\winPEASx64.exe quiet` | Reduce output verbosity where supported | Useful when console output is excessive |
| `.\winPEASx64.exe systeminfo` | Run a focused category where supported | Confirm category names with help output |
| `.\winPEASx64.exe > output.txt` | Save output for offline review | Preferred for formal evidence |

> [!note] Version drift
> winPEAS changes over time. Treat command examples as operational patterns, not a substitute for checking the exact binary's help output and release notes.

## Common authorized workflows

### Workflow 1: Default baseline with output redirection

Purpose: capture a broad local enumeration snapshot.

```powershell
cd "$Tools\winPEAS"
.\winPEASx64.exe > "$Evidence\03-winpeas\winpeas-default-$env:COMPUTERNAME-$Stamp.txt"
```

### Workflow 2: Transcript-backed console run

Purpose: preserve what the operator saw on screen.

```powershell
cd "$Tools\winPEAS"
Start-Transcript -Path "$Evidence\00-transcripts\winpeas-console-$env:COMPUTERNAME-$Stamp.txt"
.\winPEASx64.exe
Stop-Transcript
```

### Workflow 3: Quick triage keywords

Purpose: create an analyst review index without using the full raw log as the report body.

```powershell
Select-String -Path "$Evidence\03-winpeas\*.txt" -Pattern "Interesting","Writable","Vulnerable","AlwaysInstallElevated","Unquoted","Password","Credential","Service" | Out-File "$Evidence\05-validation-notes\winpeas-review-index-$env:COMPUTERNAME-$Stamp.txt"
```

### Workflow 4: Architecture fallback

Purpose: use x86 only when x64 does not run or the host requires it.

```powershell
cd "$Tools\winPEAS"
if ([Environment]::Is64BitOperatingSystem) {
  .\winPEASx64.exe > "$Evidence\03-winpeas\winpeas-x64-$env:COMPUTERNAME-$Stamp.txt"
} else {
  .\winPEASx86.exe > "$Evidence\03-winpeas\winpeas-x86-$env:COMPUTERNAME-$Stamp.txt"
}
```

## Review checklist

| Area | What to verify manually |
|---|---|
| Services | Confirm service path, startup account, ACLs, and whether the service is in scope. |
| Writable paths | Confirm the current user or in-scope group can write to the path. |
| Scheduled tasks | Confirm task action, run-as identity, path permissions, and trigger relevance. |
| Autoruns | Confirm writable autorun location and whether it executes in a relevant context. |
| Credentials | Confirm whether the value is real, active, masked, stale, test-only, or false positive. |
| Security controls | Confirm with native commands or management console where possible. |
| Network context | Confirm interfaces, DNS suffix, routes, and domain context. |

## Common false-positive areas

- output highlights a file but the current identity cannot modify it;
- a credential-like string is a placeholder or test value;
- a writable directory is not in a trusted execution path;
- a vulnerable-looking service is disabled or not reachable by the current user;
- the host is a lab image or developer workstation with intentionally unusual settings.

> [!important] Reporting posture
> winPEAS is an excellent discovery tool, but report language should not say “winPEAS found vulnerability X” without validation. Report the verified control failure and use tool output as supporting evidence.

***

## Snaffler

**Tool:** Snaffler  
**Runtime:** Windows executable / .NET-dependent build behavior varies by release  
**Best use:** SMB share discovery and sensitive-file exposure review in AD environments  
**Typical permissions:** Domain user context is often enough to discover excessive read access; scope depends on engagement rules  
**Primary output style:** Console and log output

Snaffler is used to discover readable SMB shares, traverse allowed directory trees, and flag files that appear sensitive based on paths, names, extensions, and content indicators. It is particularly useful for demonstrating the business impact of broad share permissions and unmanaged secrets in file shares.

> [!danger] Sensitive data handling
> Snaffler output may reveal real credentials, private documents, keys, certificates, backup files, HR material, financial files, legal records, or internal project data. Store raw output in protected evidence storage and mask sensitive values in course material and reports.

## Assessment purpose

Snaffler helps answer questions such as:

- Which file servers and shares are readable by a normal domain user?
- Are broad groups such as `Domain Users`, `Authenticated Users`, or large business groups over-permissioned?
- Are deployment scripts, configuration files, backups, or admin notes exposed?
- Are secrets or credential references present in readable locations?
- Are sensitive business documents accessible outside operational need?
- Which share-access issues should be remediated first?

## Requirements

| Requirement | Notes |
|---|---|
| Domain context | Best results usually require a valid in-scope domain identity. |
| Network access | SMB access to file servers must be allowed from the operator host. |
| Scope list | Confirm allowed domains, OUs, servers, or specific shares. |
| Output protection | Treat logs as sensitive evidence. |
| Time window | Large share scans can take time and generate logs. |

Recommended prep:

```powershell
cd "$Tools\Snaffler"
Get-FileHash .\Snaffler.exe -Algorithm SHA256
.\Snaffler.exe -h
```

> [!note] Version-specific options
> Snaffler options and defaults can vary by release. Always record `Snaffler.exe -h` output or a screenshot/transcript of the version help used during the engagement.

## Common options and concepts

| Concept / option pattern | Purpose | Practical guidance |
|---|---|---|
| Output file option | Write findings to a log | Always use a dedicated evidence path. |
| Summary mode / concise mode | Reduce output volume where supported | Useful for first-pass review. |
| Domain or computer scoping | Limit discovery to approved targets | Prefer scoped testing over whole-domain scans. |
| Direct path input | Scan a specific approved share or directory | Best for validating a known file server. |
| Rule-based matching | Identify sensitive names, extensions, or content indicators | Review rule behavior before relying on severity. |
| File copy / retrieval features | Copy matched files where supported | Avoid unless explicitly approved; metadata is often enough. |

> [!warning] Do not over-collect
> For most assessments, record paths, permissions, file metadata, and masked examples. Do not copy large volumes of files or full secret values unless the rules of engagement require it.

## Common authorized workflows

### Workflow 1: Help and version capture

Purpose: document the exact build and options before scanning.

```powershell
cd "$Tools\Snaffler"
.\Snaffler.exe -h | Tee-Object -FilePath "$Evidence\04-snaffler\snaffler-help-$Stamp.txt"
```

### Workflow 2: Current-domain scoped scan

Purpose: identify accessible shares and sensitive-file indicators using the current domain context.

```powershell
cd "$Tools\Snaffler"
.\Snaffler.exe -o "$Evidence\04-snaffler\snaffler-current-domain-$Stamp.log"
```

### Workflow 3: Concise first-pass scan

Purpose: reduce output volume for initial triage where the build supports a summary or concise option.

```powershell
cd "$Tools\Snaffler"
.\Snaffler.exe -s -o "$Evidence\04-snaffler\snaffler-summary-$Stamp.log"
```

### Workflow 4: Approved target-server list

Purpose: avoid scanning out-of-scope systems.

```powershell
## Example target list for analyst tracking
@(
  "FILE01",
  "FILE02",
  "DEPLOY01"
) | Out-File "$Evidence\04-snaffler\approved-file-server-targets-$Stamp.txt"
```

Then use the exact Snaffler scoping option supported by the current build to limit scanning to those approved servers. Record the final command in the transcript.

### Workflow 5: Known share validation

Purpose: validate a specific approved share where broad domain scanning is not allowed.

```powershell
## Example approved share path for tracking and notes
"\\FILE01\Shared" | Out-File "$Evidence\04-snaffler\approved-share-paths-$Stamp.txt"
```

Run the exact Snaffler direct-path or input-list mode supported by the current build. Keep this workflow metadata-focused unless file retrieval is specifically authorized.

## Review checklist

| Review item | Why it matters |
|---|---|
| File server and share | Identifies affected asset and business owner. |
| Readable identity | Determines which user or group had access. |
| File path | Supports remediation and ownership review. |
| Match reason | Explains why the file was flagged. |
| Sensitivity category | Credentials, keys, HR, finance, legal, backups, admin scripts, source code, etc. |
| Evidence handling | Confirms whether values are masked and raw output is protected. |
| Business impact | Connects technical exposure to risk. |
| Remediation owner | Enables permission cleanup or secret rotation. |

## Suggested classification

| Severity driver | Example |
|---|---|
| Critical | Active administrative credentials or private keys readable by broad groups. |
| High | Service credentials, deployment secrets, database strings, backup files, or sensitive business documents broadly readable. |
| Medium | Internal operational documents, scripts, or configuration files exposed beyond need-to-know. |
| Low | Non-sensitive files in shares with overly broad but low-impact access. |
| Informational | Share inventory or stale paths requiring owner review. |

> [!tip] Business-language framing
> Snaffler findings are often most impactful when reported as **excessive data exposure** and **secret-management failure**, not as a tool-specific issue.

***

## Cross-tool workflow

Use this complete flow when all three tools are in scope:

### Step 1: Host baseline

```powershell
whoami /all | Out-File "$Evidence\01-host-baseline\whoami-all-$env:COMPUTERNAME-$Stamp.txt"
systeminfo | Out-File "$Evidence\01-host-baseline\systeminfo-$env:COMPUTERNAME-$Stamp.txt"
ipconfig /all | Out-File "$Evidence\01-host-baseline\ipconfig-all-$env:COMPUTERNAME-$Stamp.txt"
```

### Step 2: PrivescCheck structured report

```powershell
cd "$Tools\PrivescCheck"
. .\PrivescCheck.ps1
Invoke-PrivescCheck -Extended -Audit -Report "$Evidence\02-privesccheck\PrivescCheck-$env:COMPUTERNAME-$Stamp" -Format TXT,HTML,CSV
```

### Step 3: winPEAS broad comparison

```powershell
cd "$Tools\winPEAS"
.\winPEASx64.exe > "$Evidence\03-winpeas\winpeas-$env:COMPUTERNAME-$Stamp.txt"
```

### Step 4: Local finding index

```powershell
Select-String -Path "$Evidence\02-privesccheck\*.txt","$Evidence\03-winpeas\*.txt" -Pattern "Writable","Unquoted","AlwaysInstallElevated","Credential","Password","Vulnerable","Service","Task" | Out-File "$Evidence\05-validation-notes\local-enum-candidate-index-$env:COMPUTERNAME-$Stamp.txt"
```

### Step 5: Snaffler share review

```powershell
cd "$Tools\Snaffler"
.\Snaffler.exe -s -o "$Evidence\04-snaffler\snaffler-summary-$Stamp.log"
```

### Step 6: Analyst validation notes

Create a manual validation file:

```powershell
@"
## Local Enumeration and Share Discovery Validation Notes

Host: $env:COMPUTERNAME
User: $(whoami)
Date: $(Get-Date -Format s)

## Candidate findings

| ID | Source | Asset | Condition | Validation status | Notes |
|---|---|---|---|---|---|
| LE-001 | PrivescCheck |  |  | Pending |  |
| LE-002 | winPEAS |  |  | Pending |  |
| SD-001 | Snaffler |  |  | Pending |  |

## Sensitive evidence handling

- Raw output stored in: $Evidence
- Secrets masked in report artifacts: Yes / No
- Raw values retained only in protected evidence: Yes / No
"@ | Out-File "$Evidence\05-validation-notes\validation-notes-$env:COMPUTERNAME-$Stamp.md"
```

***

## Finding validation model

Classify every candidate before reporting:

| Status | Meaning | Report action |
|---|---|---|
| Confirmed | Manually validated and in scope | Report with evidence and remediation |
| Likely | Strong signal, needs one more check | Track as pending or limited-confidence issue |
| Informational | Useful context, no direct issue | Include only if it supports another finding |
| False positive | Tool output does not apply after review | Do not report as a vulnerability |
| Out of scope | Valid issue but outside approved scope | Record privately and follow ROE escalation process |

Recommended evidence minimum:

| Finding type | Minimum evidence |
|---|---|
| Weak service permission | Service name, executable path, service account, ACL evidence, current user/group context |
| Unquoted service path | Service path, writable parent-path review, startup state |
| AlwaysInstallElevated | Both relevant policy locations or validated policy output |
| Writable scheduled task path | Task name, action path, ACL evidence, run-as context |
| Credential in file | Masked sample, file path, readable identity, owner, rotation recommendation |
| Sensitive share exposure | Share path, group access, file category, owner, business impact |

***

## Reporting guidance

Do not report tool names as the root cause. Report the underlying control issue.

| Weak report language | Better report language |
|---|---|
| “winPEAS found an issue.” | “A low-privileged user could write to a service executable directory used by a service running under a privileged account.” |
| “PrivescCheck found AlwaysInstallElevated.” | “Windows Installer policy allows elevated MSI execution for non-administrative users on the affected host.” |
| “Snaffler found passwords.” | “Service credentials were stored in a broadly readable deployment script on an SMB share.” |
| “Interesting files found.” | “Sensitive operational files were readable by users without a business need.” |

Recommended report fields:

```text
Finding title:
Affected assets:
Affected identities/groups:
Observed condition:
Validation evidence:
Business impact:
Likelihood:
Remediation:
Retest procedure:
Evidence location:
```

> [!danger] Secret handling in reports
> Mask secrets in the report body. Prefer partial values such as `passw***`, hash-only identifiers, or evidence references. Provide full raw values only through the approved confidential evidence channel if required.

***

## Cleanup

Stop transcript if still running:

```powershell
Stop-Transcript
```

Confirm no tool process remains:

```powershell
Get-Process winPEAS,Snaffler -ErrorAction SilentlyContinue
```

Hash key outputs:

```powershell
Get-FileHash "$Evidence\02-privesccheck\*" -Algorithm SHA256 -ErrorAction SilentlyContinue | Out-File "$Evidence\06-report-artifacts\privesccheck-output-hashes-$Stamp.txt"
Get-FileHash "$Evidence\03-winpeas\*" -Algorithm SHA256 -ErrorAction SilentlyContinue | Out-File "$Evidence\06-report-artifacts\winpeas-output-hashes-$Stamp.txt"
Get-FileHash "$Evidence\04-snaffler\*" -Algorithm SHA256 -ErrorAction SilentlyContinue | Out-File "$Evidence\06-report-artifacts\snaffler-output-hashes-$Stamp.txt"
```

Cleanup checklist:

- [ ] Move raw outputs into the correct evidence folders.
- [ ] Restrict access to `99-raw-sensitive`.
- [ ] Mask secrets in validation notes and report artifacts.
- [ ] Remove temporary copies of tools if the ROE requires it.
- [ ] Preserve checksums and version notes.
- [ ] Confirm no scans are still running.
- [ ] Notify the engagement lead that the enumeration window is complete.

***
## Quick reference

### Start course-extension variables

```powershell
$Client = "<Client>"
$Root = "C:\Engagements\$Client"
$Tools = "$Root\Tools\06-local-enum-share-discovery"
$Evidence = "$Root\Evidence\06-local-enum-share-discovery"
$Stamp = Get-Date -Format yyyyMMdd-HHmmss
```

### Start transcript

```powershell
Start-Transcript -Path "$Evidence\00-transcripts\local-enum-share-$env:COMPUTERNAME-$Stamp.txt"
```

### PrivescCheck basic

```powershell
cd "$Tools\PrivescCheck"
. .\PrivescCheck.ps1
Invoke-PrivescCheck
```

### PrivescCheck reports

```powershell
Invoke-PrivescCheck -Extended -Audit -Report "$Evidence\02-privesccheck\PrivescCheck-$env:COMPUTERNAME-$Stamp" -Format TXT,HTML,CSV
```

### winPEAS output file

```powershell
cd "$Tools\winPEAS"
.\winPEASx64.exe > "$Evidence\03-winpeas\winpeas-$env:COMPUTERNAME-$Stamp.txt"
```

### Snaffler summary-style run

```powershell
cd "$Tools\Snaffler"
.\Snaffler.exe -s -o "$Evidence\04-snaffler\snaffler-summary-$Stamp.log"
```

### Stop transcript

```powershell
Stop-Transcript
```

***

## Sources

- PrivescCheck repository and usage notes: https://github.com/itm4n/PrivescCheck
- PrivescCheck standalone-script and report-mode examples: https://github.com/itm4n/PrivescCheck
- PEASS-ng / winPEAS project: https://github.com/peass-ng/PEASS-ng
- winPEAS project information: https://winpeas.com/
- Snaffler project: https://github.com/SnaffCon/Snaffler
- Snaffler original documentation mirror: https://gitlab.com/b1gbroth3r/Snaffler
- Microsoft PowerShell transcript documentation: https://learn.microsoft.com/en-us/powershell/cmdlet-reference/microsoft.powershell.host/start-transcript
- Microsoft SMB security hardening: https://learn.microsoft.com/en-us/windows-server/storage/file-server/smb-security-hardening
