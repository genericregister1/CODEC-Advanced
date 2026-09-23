---
id: EXT-006-STUDENT
title: EXT-006 Windows Tooling Operating Model Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [course-extension, windows, tooling, evidence-handling, active-directory, student]
extension: EXT-006-windows-tooling
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - legacy-credential-exposure-tooling
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-006 — Windows Tooling Operating Model

## How to Use This Extension

This extension may or may not be delivered live. It is still included in the student package as a standalone self-study guide for approved lab, cyber-range, or explicitly authorized environments.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Operate only with instructor-approved workflows or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Manual focus:** Windows-based internal penetration-testing and authorized security assessment use  
**Primary scenario:** The tester is not provided with Kali/Linux access and must operate from an approved Windows workstation, VDI, jump host, or domain-joined endpoint  
**Related course extensions:** Use this file as the index, governance layer, tool-selection map, and legacy-tooling awareness page for the Windows tooling course extensions

> [!warning] Authorized-use boundary
> The tooling in this course extension is dual-use. Use it only in environments where you have explicit written authorization, a defined test window, and approved rules of engagement. The fact that a tool can run from Windows does not make every action authorized.

> [!important] Evidence handling baseline
> Authentication material, Kerberos tickets, hashes, certificate exports, private keys, DPAPI material, host-to-user mappings, internal hostnames, sensitive file paths, and collected AD relationship data are engagement evidence. Store them only in the approved evidence location and do not paste raw secrets into reports, tickets, chats, screenshots, or student handouts.

> [!tip] Teaching position
> This course extension prioritizes repeatable enumeration, validation, evidence handling, and defensive mapping. Tools should support the methodology; they should not replace manual analysis or become the objective of the lesson.

***

## Why Windows-only tooling matters

A tester may not always receive a Kali VM, Linux jump box, unrestricted VPN profile, or attacker-controlled infrastructure. Many internal assessments provide only a Windows host because the client wants testing to originate from a managed asset inside the enterprise boundary.

Common scenarios:

- access is provided through RDP, VDI, Citrix, or a Windows jump host;
- NAC, Wi-Fi, VPN, or switch-port policy blocks unmanaged Linux devices;
- the engagement is designed to emulate an internal user workstation;
- sensitive VLANs allow access only from controlled Windows management workstations;
- the tester must use approved corporate shares for file transfer and evidence staging;
- the rules of engagement prohibit introducing separate attacker infrastructure;
- the client wants to understand what an authenticated internal user can discover from a normal Windows endpoint.

> [!note] Operational principle
> Kali is convenient, not mandatory. A well-prepared tester should be able to perform Windows host triage, AD discovery, Kerberos review, AD CS validation, share review, local misconfiguration checks, and evidence cleanup from Windows alone.

***

## Engagement flow from a Windows workstation

### Phase 0 — Authorization and boundaries

Confirm the following before running tools:

| Decision | What to record |
|---|---|
| Source host | Hostname, IP address, asset owner, and whether it is domain-joined |
| Operator identity | Supplied domain user, test account, admin account, or consultant account |
| Allowed domains | Domain names, forest names, trusts, and excluded domains |
| Allowed networks | Subnets, VLANs, sites, and out-of-scope ranges |
| Allowed techniques | Enumeration, authentication testing, AD CS review, poisoning, ticket review, local privesc enumeration, share discovery |
| Explicit exclusions | Domain controllers, CAs, VIP machines, medical/OT systems, production admin jump hosts, executive endpoints |
| Evidence policy | Storage path, encryption requirement, screenshots allowed/not allowed, retention period |
| Cleanup expectations | Local files, transcripts, generated outputs, exported artifacts, temporary certificates, tool folders |

### Phase 1 — Native context baseline

Start with built-in Windows commands. This proves where you are and gives a low-impact baseline before introducing external tooling.

```powershell
hostname
whoami
whoami /user
whoami /groups
whoami /priv
ipconfig /all
route print
net config workstation
klist
```

PowerShell baseline:

```powershell
$env:USERDOMAIN
$env:COMPUTERNAME
Get-ComputerInfo | Select-Object CsName,WindowsProductName,OsVersion,CsDomain
Get-NetIPConfiguration
Get-DnsClientServerAddress
```

### Phase 2 — Domain and host discovery

Use native tooling first when RSAT or the AD PowerShell component is available. Add SharpHound, PowerView, NetExec, Impacket, or other specialized tooling only when the engagement permits it and the tool answers a specific assessment question.

### Phase 3 — Specialized assessment

Use the correct tool family for the assessment objective:

| Objective | Preferred course extension or section |
|---|---|
| Name-resolution, WPAD, WebDAV, NTLM exposure validation | [[06-resources/course-extensions/EXT-007-inveigh/01-student-quickstart|EXT-007-inveigh]] |
| Native Windows and Microsoft-supported triage | [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]] |
| AD graph collection and BloodHound CE import | [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]] |
| GhostPack C# tooling: Seatbelt, Rubeus, Certify, SharpUp, SharpDPAPI | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010-ghostpack-toolset]] |
| Optional Python-dependent tools: Certipy / `certipy-ad`, NetExec, BloodHound CE Python collector, Impacket | This file, see [[#Python-based tooling note]] |
| Local privesc and share discovery: PrivescCheck, winPEAS, Snaffler | [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]] |
| Legacy tooling awareness: PowerView and Mimikatz | This file, see [[#Legacy tooling awareness]] |

### Phase 4 — Evidence normalization

Normalize outputs into predictable folders, mask secrets in report artifacts, and record tool versions.

### Phase 5 — Cleanup and defensive mapping

Stop running processes, remove temporary files where required, preserve evidence according to policy, and translate findings into hardening recommendations.

***

## Recommended portable layout

This layout mirrors the course extension structure while keeping legacy tooling as a reference area inside the operating model instead of a standalone practical file.

```text
C:\Engagements\<Client>\
  Tools\
    00-runtime\
      dotnet\
      python\
      vc-redist\
    00-legacy-reference\
      PowerView\
      Mimikatz\
    01-inveigh\
    02-living-off-the-land\
      Sysinternals\
      ADExplorer\
      RSAT-notes\
    03-ad-graph\
      SharpHound\
    04-ghostpack\
      Seatbelt\
      Rubeus\
      Certify\
      SharpUp\
      SharpDPAPI\
    05-python-tools\
      Certipy\
      NetExec\
      Impacket\
      venvs\
    06-local-enum-share-discovery\
      PrivescCheck\
      winPEAS\
      Snaffler\
    Checksums\
    README-tool-versions.md

  Evidence\
    00-transcripts\
    00-legacy-reference\
      PowerView\
      Mimikatz\
    01-native-triage\
    02-inveigh\
    03-ad-graph\
      SharpHound\
    04-ghostpack\
      Seatbelt\
      Rubeus\
      Certify\
      SharpUp\
      SharpDPAPI\
    05-python-tools\
      Certipy\
      NetExec\
      Impacket\
    06-local-enum-share-discovery\
      PrivescCheck\
      winPEAS\
      Snaffler\
    90-cleanup\
    99-report-artifacts\
```

> [!note] Path discipline
> Tool folders should contain binaries, scripts, checksums, source notes, and version notes. Evidence folders should contain outputs generated during the engagement. Do not mix tools and evidence.

> [!warning] Legacy-reference folders
> The `00-legacy-reference` folders are not a recommendation to run those tools in every assessment. They are reserved for approved labs, concept review, or strict ROE-controlled validation.

***

## Tool selection by task

### Initial workstation context

| Task | First choice | When to add another tool |
|---|---|---|
| Identify current user, groups, privileges | Native commands: `whoami`, `whoami /groups`, `whoami /priv` | Add Seatbelt or PrivescCheck when local security posture must be reviewed |
| Identify host, domain, DNS, routes | Native commands and PowerShell networking cmdlets | Add Sysinternals TCPView or Process Explorer when local process/network behavior matters |
| Check Kerberos session context | `klist` | Add Rubeus only when Kerberos assessment is explicitly in scope |
| Record an auditable session | `Start-Transcript` | Use screenshots only when approved by the evidence policy |

### Active Directory discovery

| Task | First choice | Specialized option |
|---|---|---|
| Basic AD object enumeration | RSAT / AD PowerShell component | PowerView as legacy learning/reference tooling |
| Group membership review | `Get-ADGroupMember` | PowerView for training around recursive group and ACL concepts |
| OU and GPO review | Group Policy tools, RSAT, native PowerShell | PowerView for legacy query examples and comparison |
| Attack-path graph collection | SharpHound / BloodHound CE collector | Native validation of high-risk paths before reporting |
| Trust and forest context | RSAT / AD PowerShell | PowerView as a legacy cross-check where approved |

### Authentication and exposure validation

| Task | Preferred tool | Notes |
|---|---|---|
| Name-resolution and WPAD exposure | Inveigh | Use inspect and scoped-response modes first |
| Kerberos ticket inspection and validation | Rubeus | Treat ticket material as sensitive evidence |
| AD CS enumeration from Windows C# tooling | Certify | Useful when Python is not available |
| AD CS enumeration from Python tooling | Certipy | Requires Python on the Windows host or a packaged/runtime-supported setup |
| NTLM/LDAP/SMB/WinRM authenticated validation | NetExec | Requires Python or packaged release; keep checks scoped and authenticated |
| Protocol-level Windows/AD assessment | Impacket | Requires Python; use only course extensions aligned to the ROE |

### Host and local privilege-escalation enumeration

| Task | Preferred tool | Notes |
|---|---|---|
| General host security survey | Seatbelt | Strong first-pass C# host triage |
| PowerShell local privesc checks | PrivescCheck | Useful when script execution is permitted |
| Binary local privesc checks | winPEAS | Noisy; validate every important lead manually |
| C# local privesc checks | SharpUp | GhostPack option for focused Windows checks |
| DPAPI exposure review | SharpDPAPI | Sensitive; use only with explicit authorization |

### Share and sensitive-data exposure

| Task | Preferred tool | Notes |
|---|---|---|
| SMB share discovery and triage | Snaffler | Scope carefully; share walking can create noise |
| Manual share validation | Native `net view`, PowerShell, File Explorer | Use to confirm tool findings and business impact |
| Evidence classification | Manual review | Mask secrets and avoid bulk disclosure in reports |

***

## Common Windows tool list

This list covers the practical Windows-native, Windows-executable, C#, and PowerShell-based tools used across this course extension set. Python-based tooling is handled as an optional note below because it depends on whether Python is already present or can be installed under the rules of engagement.

| Tool / family                        | Course extension                                                                                                                                | Core value                                                                                                                | Runtime requirement             | Course treatment                     |
| ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------- | ------------------------------------ |
| Inveigh C# / InveighZero             | [[06-resources/course-extensions/EXT-007-inveigh/01-student-quickstart\|EXT-007-inveigh]]                                                       | Name-resolution, WPAD, WebDAV, and authentication exposure WPAD, WebDAV, and authentication exposure assessmentassessment | .NET / Windows preferred        | Practical course extension           |
| Sysinternals Suite                   | [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart\|EXT-011-living-off-the-land-windows-native]] | Microsoft-native process, network, autorun, ACL, and binary triage                                                        | Native Windows executables      | Practical course extension           |
| AD Explorer                          | [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart\|EXT-011-living-off-the-land-windows-native]] | AD browsing and AD snapshot review                                                                                        | Native Windows executable       | Practical course extension           |
| RSAT / AD PowerShell command set     | [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart\|EXT-011-living-off-the-land-windows-native]] | Microsoft-supported AD enumeration and administration-aware review                                                        | Windows optional feature / RSAT | Practical course extension           |
| SharpHound / BloodHound CE collector | [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart\|EXT-009-ad-graph-and-powershell]]                       | AD relationship collection for BloodHound CE                                                                              | .NET / Windows executable       | Practical course extension           |
| Seatbelt                             | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart\|EXT-010-ghostpack-toolset]]                                   | Windows host security posture survey                                                                                      | .NET / Windows executable       | Practical course extension           |
| Rubeus                               | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart\|EXT-010-ghostpack-toolset]]                                   | Kerberos ticket inspection and controlled Kerberos validation                                                             | .NET / Windows executable       | Practical course extension           |
| Certify                              | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart\|EXT-010-ghostpack-toolset]]                                   | Windows-native AD CS enumeration and validation                                                                           | .NET / Windows executable       | Practical course extension           |
| SharpUp                              | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart\|EXT-010-ghostpack-toolset]]                                   | Local privilege-escalation misconfiguration checks                                                                        | .NET / Windows executable       | Practical course extension           |
| SharpDPAPI                           | [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart\|EXT-010-ghostpack-toolset]]                                   | DPAPI exposure review and defensive validation                                                                            | .NET / Windows executable       | Sensitive practical course extension |
| PrivescCheck                         | [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart\|EXT-008-local-enum-and-share-discovery]]         | PowerShell local privilege-escalation checks                                                                              | PowerShell                      | Practical course extension           |
| winPEAS                              | [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart\|EXT-008-local-enum-and-share-discovery]]         | Local privilege-escalation enumeration                                                                                    | Native Windows executable       | Practical course extension           |
| Snaffler                             | [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart\|EXT-008-local-enum-and-share-discovery]]         | SMB share and sensitive-file exposure review                                                                              | .NET / Windows executable       | Practical course extension           |
| PowerView                            | This file, [[#PowerView legacy AD enumeration reference]]                                                                                       | Legacy PowerShell AD enumeration and ACL review concepts                                                                  | PowerShell                      | Legacy reference / concept bridge    |
| Mimikatz                             | This file, [[#Mimikatz legacy credential-exposure awareness]]                                                                                   | Historical credential-exposure awareness and defensive validation framing                                                 | Native Windows executable       | Legacy awareness only                |

***

## Python-based tooling note

If Python is already present on the approved Windows workstation, or the rules of engagement allow Python to be installed, the operator can use Python-based tools normally associated with Linux penetration-testing distributions. Treat Python as an optional runtime path, not as a required dependency for the Windows tooling course extensions.

Useful Python-based tools to know:

| Tool | Typical assessment value | Requirement note | Evidence note |
|---|---|---|---|
| Certipy / `certipy-ad` | AD CS enumeration, template review, CA configuration review, and certificate-service validation | Requires Python and package installation or a prepared virtual environment | Certificate, template, and CA output can disclose sensitive domain configuration |
| NetExec | Authenticated SMB, LDAP, WinRM, MSSQL, and service validation from a Windows host | Requires Python or an approved packaged release | Keep authentication checks scoped and avoid broad output dumps |
| BloodHound CE Python collector / `bloodhound-ce-python` | Python-based BloodHound CE collection when SharpHound is not the preferred collector | Requires Python and network access to the approved domain services | Treat graph output as sensitive AD relationship evidence |
| Impacket | Protocol-level Windows and AD assessment scripts | Requires Python and careful command selection under the ROE | Some scripts can produce high-impact results; use only approved enumeration and validation functions |

> [!important] Python runtime boundary
> Python-based tooling may require package installation, virtual environments, network access, dependency resolution, and antivirus review. Confirm approval before installing Python, adding packages, or copying a prepared runtime to a client-controlled workstation.

Recommended optional folder path when Python tooling is approved:

```text
C:\Engagements\<Client>\Tools\90-python-optional\
  certipy-ad\
  netexec\
  bloodhound-ce-python\
  impacket\
  venvs\

C:\Engagements\<Client>\Evidence\90-python-optional\
  certipy-ad\
  netexec\
  bloodhound-ce-python\
  impacket\
```

> [!note] Course placement
> Python-based tools are listed here for awareness and planning. They are not maintained as separate course extensions in this set. If a lab requires them, add lab-specific instructions under the lab instructions rather than duplicating a full standalone Python tooling file.

***

## Legacy tooling awareness

Legacy tools are included because students will see them in older writeups, exam reports, adversary emulation plans, blog posts, and historical lab material. Knowing what a legacy tool represents is useful; making it the center of a modern workflow is usually not.

> [!important] Why this stays in the index
> PowerView and Mimikatz are important enough to understand, but they should not drive the course extension structure. They are covered here as legacy-reference material so the primary course emphasis remains on current enumeration-first workflows, Microsoft-native tooling, graph collection, AD CS review, share discovery, and defensive validation.

### PowerView legacy AD enumeration reference

**Tool:** PowerView from PowerSploit Recon  
**Status:** Valuable but deprecated / archived  
**Primary value:** AD enumeration methodology, LDAP query concepts, ACL review concepts, group nesting, trusts, OUs, GPOs, and historical comparison against modern tooling  
**Primary risk:** Legacy PowerShell tooling may trigger security controls, may not reflect current maintained behavior, and may be restricted by client policy

PowerView remains useful as a teaching bridge because it exposes important Active Directory concepts clearly. It helps students understand what tools are querying, how LDAP filters and AD object properties work, and why ACLs such as `GenericAll`, `GenericWrite`, `WriteDacl`, `WriteOwner`, and `WriteMembers` matter.

However, PowerView should be treated as a legacy reference tool rather than the default production dependency. In modern assessments, prefer RSAT / AD PowerShell for Microsoft-supported enumeration and SharpHound / BloodHound CE collector for graph-oriented collection.

> [!warning] Deprecated-tool note
> PowerView is useful for learning and for understanding older methodology, but its original PowerSploit home is archived. Confirm approval before using legacy PowerShell tooling in a client environment.

Common learning-oriented tasks:

| Concept | Safer current baseline | PowerView lesson value |
|---|---|---|
| Domain and DC discovery | RSAT / AD PowerShell | Shows how domain context is resolved |
| User and group review | `Get-ADUser`, `Get-ADGroup`, `Get-ADGroupMember` | Shows useful object properties and recursive group logic |
| OU and GPO review | Group Policy tools / RSAT | Shows where policy-linked objects affect host/user exposure |
| ACL review | ADUC advanced view, AD PowerShell, BloodHound validation | Teaches delegated rights and attack-path primitives |
| Trust review | AD PowerShell and admin consoles | Helps explain forest/domain boundary assumptions |

Evidence handling:

- do not paste full domain dumps into reports;
- include only the objects, groups, or ACLs required to support the finding;
- validate important findings with at least one additional method;
- identify whether the result came from current native tooling, SharpHound/BloodHound, or legacy PowerView.

Defensive mapping:

- review excessive delegated rights;
- reduce broad write permissions on groups, OUs, GPOs, and sensitive objects;
- apply tiered administration;
- monitor suspicious LDAP enumeration at scale;
- ensure privileged group membership and delegation are reviewed regularly.

### Mimikatz legacy credential-exposure awareness

**Tool:** Mimikatz  
**Status:** Old / legacy, highly sensitive, widely detected  
**Primary value:** Historical awareness and defensive understanding of Windows credential exposure  
**Primary risk:** Can expose credential material, Kerberos tickets, DPAPI-related material, and authentication artifacts if used inappropriately

Mimikatz is valuable as a lesson because it represents an entire class of Windows credential-exposure risk. Students should know what it is, why it became historically important, and why defenders invested heavily in controls such as Credential Guard, LSA protection, tiered administration, reduced NTLM usage, local administrator password management, and privileged-access workstations.

It should not be presented as a default operational step. In this course pack, Mimikatz is a concept and defensive-hardening reference, not a primary practical workflow.

> [!danger] High-sensitivity boundary
> Do not use Mimikatz as a broad production discovery tool. Any hands-on demonstration must be limited to an explicitly approved lab host, test identities, and instructor-controlled evidence handling. Raw secrets do not belong in student notes, screenshots, tickets, or report bodies.

#### What students should understand

| Question | Teaching answer |
|---|---|
| What is it? | A legacy Windows security research and assessment tool associated with credential-exposure validation. |
| Why did it become historically important? | It made memory-resident credential and Kerberos risks highly visible to both offensive and defensive communities. |
| What risk does it represent? | Reusable credential material, tickets, and authentication artifacts can become lateral-movement and privilege-escalation risk. |
| Why may modern environments block or reduce its value? | Credential Guard, LSA protection, Defender/EDR detections, attack-surface reduction, and better admin hygiene reduce or disrupt classic exposure paths. |
| What should defenders enable? | Credential Guard, LSA protection, reduced NTLM reliance, tiered administration, no privileged workstation logons, local admin password management, and monitoring for suspicious LSASS access or Kerberos behavior. |
| How should exposure be reported? | Report the class of exposure, affected host, affected account type, control status, and business impact. Do not include raw secrets. |
| Why does the course focus elsewhere? | Enumeration-first tools teach methodology, root cause, validation, and remediation without centering the course on secret extraction. |

Recommended report language:

```text
Credential-exposure risk was reviewed using approved lab-safe validation methods and defensive control checks. The assessment focused on whether reusable authentication material could be exposed from in-scope systems and whether controls such as Credential Guard, LSA protection, and tiered administration were effective. Raw secret values were not included in the report body.
```

Defensive controls to discuss:

- Windows Defender Credential Guard;
- LSA protection / RunAsPPL;
- attack surface reduction and EDR coverage;
- tiered administration and privileged access workstations;
- no privileged logons to standard workstations;
- reduced NTLM usage and Kerberos hardening;
- Remote Credential Guard for RDP where appropriate;
- local administrator password management;
- monitoring for suspicious LSASS handle access;
- monitoring unusual Kerberos ticket behavior;
- secure evidence-handling and incident-response processes.

***

## Recommended reading order

1. [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006-windows-tooling]] — operating model, flow, folders, tool map, optional Python tooling note, and legacy-tooling awareness.
2. [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]] — start with native Windows and Microsoft-supported utilities.
3. [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]] — understand SharpHound, BloodHound CE collection, and PowerShell-assisted validation.
4. [[06-resources/course-extensions/EXT-007-inveigh/01-student-quickstart|EXT-007-inveigh]] — understand name-resolution and NTLM exposure validation.
5. [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010-ghostpack-toolset]] — C# assessment tooling.
6. [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]] — local privesc enumeration and SMB share review.

***

## Course design note

For student handouts, use this index as the mandatory governance page and link only the course extensions that apply to the lab. This lets you keep high-sensitivity and legacy concepts clearly framed while preserving a consistent documentation model across course extensions.

> [!summary] Practical takeaway
> The strongest Windows-only operator is not the one who runs the most tools. The strongest operator understands the environment, chooses the least invasive tool that answers the assessment question, validates important findings manually, protects evidence, and maps every confirmed issue to a remediation path.
