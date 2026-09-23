---
id: EXT-011-STUDENT
title: EXT-011 Living-off-the-Land Windows Native Tooling Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [course-extension, windows, living-off-the-land, powershell, active-directory, student]
extension: EXT-011-living-off-the-land-windows-native
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - native-file-transfer-controls
  - broad-ad-query-control
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-011 — Living-off-the-Land Windows Native Tooling

## How to Use This Extension

This extension may or may not be delivered live. It is still included in the student package as a standalone self-study guide for approved lab, cyber-range, or explicitly authorized environments.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Use authorized workflows or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** built-in Windows commands, PowerShell, WMI/CIM, `net`, `nltest`, `dsquery`, native file-transfer utilities, Sysinternals, AD Explorer, and RSAT / Active Directory PowerShell commands  
**Manual focus:** host and network triage, Active Directory situational awareness, native command-line enumeration, controlled file-transfer validation, Microsoft-native tooling, evidence handling, and reporting-quality validation  
**Expected operator platform:** Windows workstation or Windows server inside an authorized lab or engagement scope  
**Related course extensions:** [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006-windows-tooling]], [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]], [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]], [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010-ghostpack-toolset]]

> [!tip] Why this course extension matters
> Living-off-the-land work is not only a fallback for situations where third-party tools are blocked. It is a core assessment skill. Native Windows commands help an operator understand the host, domain, network path, administrative context, and file-transfer constraints before introducing heavier tooling.

> [!warning] Authorized-use boundary
> Native tooling does not mean automatically authorized. Querying AD broadly, reviewing shares, inspecting sessions, transferring files, or collecting system state can still generate sensitive evidence and operational noise. Keep all activity inside the approved rules of engagement, test window, account scope, and data-handling requirements.

***

## Where this course extension fits

This course extension is a standalone reference for performing assessment work with tools that already exist on Windows hosts or are Microsoft-published and commonly accepted in enterprise environments. It is useful when the operator is placed on a managed Windows workstation, when Kali or Linux access is not provided, when the environment has strict software allow-listing, or when the client wants to understand what an authenticated user can learn without importing a full third-party toolset.

Living-off-the-land activity should be treated as a structured workflow rather than a random list of commands. Start with local host context, then map the network and domain context, then validate specific AD relationships, access paths, and file-transfer constraints. The objective is to build reliable situational awareness using low-friction techniques before deciding whether a specialized course extension such as [[06-resources/course-extensions/EXT-007-inveigh/01-student-quickstart|EXT-007-inveigh]], [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]], or [[06-resources/course-extensions/EXT-010-ghostpack-toolset/01-student-quickstart|EXT-010-ghostpack-toolset]] is required.

The phrase “living off the land” is commonly associated with using available operating-system binaries, scripts, and administrative utilities for purposes beyond their normal administrative use. For Windows, the public [LOLBAS project](https://lolbas-project.github.io/) is a useful reference for understanding which built-in binaries can perform tasks such as download, upload, command execution, file read, file write, or bypass-like behavior. In this course extension, those capabilities are framed as assessment and validation concepts, not as stealth or evasion guidance.

> [!important] Methodology reminder
> Native commands are not automatically safer, quieter, or less sensitive than third-party tools. Some native commands are heavily monitored, and some can produce large amounts of domain, host, or user data. Use them deliberately, record what was run, and validate findings instead of copying broad command output into reports.

***

## Living-off-the-land quick navigation

Living-off-the-land assessment is not a single technique or tool category. It is a practical operating model for working with what is already available on the host: Windows commands, PowerShell, WMI/CIM, Microsoft administrative tooling, approved GUI utilities, and built-in transfer mechanisms. The main objective is to answer assessment questions with the lowest reasonable tooling footprint while keeping evidence scoped, explainable, and aligned with the rules of engagement.

```mermaid
mindmap
  root((Living off the Land))
    Operating model
      Work from available tooling
      Stay inside ROE
      Prefer targeted checks
      Record transcripts
      Store minimal evidence
    Host context
      hostname
      whoami
      whoami groups
      whoami priv
      systeminfo
      environment variables
      logged-on sessions
    Network context
      ipconfig all
      route print
      arp table
      DNS servers
      domain suffixes
      listening ports
      firewall profile
    Domain context
      logon server
      domain membership
      domain controllers
      trusts
      password policy
      groups
      users
      computers
    AD object discovery
      net commands
      nltest
      dsquery
      LDAP filters
      userAccountControl
      nested membership
      SPNs
      delegation indicators
    WMI and CIM
      host inventory
      patch level
      processes
      services
      local accounts
      domain metadata
    Microsoft-native tooling
      RSAT
      Active Directory PowerShell
      GroupPolicy cmdlets
      AD Explorer
      Sysinternals
    File movement
      SMB shares
      PowerShell transfer cmdlets
      BITS
      certutil awareness
      certreq awareness
      LOLBAS reference
      approved staging only
    Evidence handling
      version and hash
      command transcript
      timestamp
      source host
      operator account
      scoped output
      sensitive data control
    Guardrails
      Do not weaken logging
      Do not bypass controls
      Avoid broad collection
      Validate findings manually
      Explain business impact
```

Use this map as the decision layer for the course extension. Start on the left with context and scope, then move only into the branch that answers the current assessment question. For example, use host and network context before assuming domain reachability, use domain context before running broad AD queries, and use file movement only when an approved staging path exists. The strongest LOTL workflow is not the one with the most commands; it is the one that produces the smallest reliable evidence set needed to support the finding.

***
## Operating model

Use this workflow when beginning from a Windows host:

1. confirm the current host, user, domain, and privilege context;
2. identify PowerShell, shell, logging, and execution constraints without attempting to weaken them;
3. collect low-impact local host and network context;
4. identify domain controllers, DNS configuration, trusts, and reachable network segments;
5. use native AD commands only as far as needed for the objective;
6. perform file-transfer validation only with approved benign files and approved staging endpoints;
7. use Sysinternals, AD Explorer, or RSAT only when approved and necessary;
8. store transcripts, exports, screenshots, hashes, and notes in the engagement evidence path;
9. clean temporary files and close GUI tools when the activity is complete.

Recommended paths:

```text
C:\Engagements\<Client>\Tools\02-living-off-the-land\
  Sysinternals\
  ADExplorer\
  RSAT-notes\
  Transfer-tests\

C:\Engagements\<Client>\Evidence\01-native-triage\
  00-host-context\
  01-network-context\
  02-domain-context\
  03-wmi-cim\
  04-net-nltest-dsquery\
  05-file-transfer-validation\
  06-sysinternals\
  07-adexplorer\
  08-rsat\
```

Start a transcript when PowerShell is in use:

```powershell
$stamp = Get-Date -Format yyyyMMdd-HHmmss
Start-Transcript -Path "C:\Engagements\<Client>\Evidence\00-transcripts\lotl-$stamp.txt"
```

Record the source host and current operator context:

```powershell
hostname
whoami
whoami /user
whoami /groups
whoami /priv
```

> [!note] Transcript limitations
> A transcript is useful for accountability and report traceability, but it is not a complete activity log. GUI tools, CMD output not launched from the transcripted session, and some native tools may require separate screenshots, exports, or notes.

***

## PowerShell and shell readiness

Before relying on PowerShell, check what is available and how the shell is configured. This is not a bypass step; it is an operating-context check.

```powershell
$PSVersionTable
Get-ExecutionPolicy -List
Get-Command Get-Process,Get-Service,Get-CimInstance,Get-NetIPConfiguration -ErrorAction SilentlyContinue
Get-ChildItem Env: | Format-Table Key,Value -AutoSize
```

CMD environment checks:

```cmd
set
echo %USERDOMAIN%
echo %LOGONSERVER%
whoami
hostname
```

Assessment value:

- confirms whether the session is CMD or PowerShell oriented;
- confirms execution policy and available commands;
- identifies environment variables that indicate domain, logon server, profile path, proxy settings, and user context;
- supports evidence notes when a later command is unavailable.

> [!warning] Do not downgrade or weaken logging
> Some older training material discusses **PowerShell downgrade** techniques. In practice, this means intentionally starting an older PowerShell engine, such as PowerShell 2.0, instead of the normal installed version such as PowerShell 5.1, because older engines lack modern logging features such as Script Block Logging. A typical downgrade attempt would involve launching `powershell.exe` with a legacy-version argument to force an older runtime. Do not run or practice that technique in this course extension. Treat logging as part of the environment and stay aligned with the rules of engagement. If the client has enabled PowerShell logging, that is expected enterprise visibility, not a control to work around. For this course, students should understand what downgrade behavior means conceptually so they can recognize and report it, not use it to reduce monitoring.

***

## Host baseline

### Identity, OS, and patch level

```powershell
hostname
whoami /all
systeminfo
wmic qfe get Caption,Description,HotFixID,InstalledOn
Get-ComputerInfo | Select-Object CsName,WindowsProductName,WindowsVersion,OsBuildNumber,OsArchitecture
Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 20
```

Assessment value:

- identifies the workstation or server role;
- confirms OS version, architecture, and patch level;
- supports compatibility decisions for later tools;
- helps explain why certain commands or controls behave differently.

### Logged-on users and session awareness

```cmd
qwinsta
query user
```

```powershell
Get-Process -IncludeUserName -ErrorAction SilentlyContinue | Select-Object -First 20 ProcessName,Id,UserName
```

Assessment value:

- checks whether another user is actively logged on;
- reduces the chance of disrupting a real user session;
- supports coordination during time-boxed testing.

> [!important] User-disruption rule
> Do not log users off, close applications, trigger popups, restart services, or change session state unless that action is explicitly approved. LOTL enumeration should remain observational unless the exercise says otherwise.

### Local users, groups, and administrative context

```cmd
net user
net localgroup
net localgroup Administrators
```

```powershell
Get-LocalUser | Select-Object Name,Enabled,LastLogon
Get-LocalGroup | Select-Object Name
Get-LocalGroupMember Administrators -ErrorAction SilentlyContinue
```

Assessment value:

- identifies local administrative exposure;
- confirms whether domain groups are nested into local groups;
- supports local privilege and workstation-management findings.

### Processes, services, tasks, and startup points

```powershell
Get-Process | Sort-Object CPU -Descending | Select-Object -First 20 ProcessName,Id,CPU,Path
Get-Service | Sort-Object Status,Name | Select-Object Name,Status,StartType,DisplayName
Get-ScheduledTask | Select-Object TaskName,TaskPath,State
```

CMD alternatives:

```cmd
tasklist /svc
sc query
schtasks /query /fo LIST /v
```

Assessment value:

- identifies security tooling, management agents, backup agents, and business software;
- supports later service-permission review in [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]];
- helps identify whether the host is a workstation, jump host, server, or administrative machine.

***

## Network baseline

### Interface, DNS, route, and neighbor context

```cmd
ipconfig /all
route print
arp -a
netstat -ano
```

PowerShell equivalents:

```powershell
Get-NetIPConfiguration
Get-DnsClientServerAddress
Get-NetRoute
Get-NetNeighbor
Get-NetTCPConnection | Where-Object State -eq Listen
```

Assessment value:

- identifies DNS servers and domain suffixes;
- confirms local subnets and routes;
- identifies known neighbors and reachable networks;
- shows local listeners and outbound connections;
- supports scoping before running heavier discovery.

### Name resolution and connectivity checks

```powershell
Resolve-DnsName corp.example -ErrorAction SilentlyContinue
Resolve-DnsName _ldap._tcp.dc._msdcs.corp.example -Type SRV -ErrorAction SilentlyContinue
Test-NetConnection dc01.corp.example -Port 53
Test-NetConnection dc01.corp.example -Port 88
Test-NetConnection dc01.corp.example -Port 389
Test-NetConnection dc01.corp.example -Port 445
```

CMD alternatives:

```cmd
nslookup corp.example
nslookup -type=SRV _ldap._tcp.dc._msdcs.corp.example
ping dc01.corp.example
```

Assessment value:

- confirms whether DNS is functional;
- identifies LDAP, Kerberos, SMB, and DNS reachability;
- supports troubleshooting for AD enumeration and graph collection;
- helps distinguish account permission issues from network reachability issues.

> [!note] Scanning discipline
> Native connectivity checks are not a substitute for an approved scanning plan. Keep checks targeted to known hosts, known domain controllers, or explicitly approved ranges.

***

## Domain context without RSAT

These commands are useful when the Active Directory PowerShell commands are not installed but the host is domain joined or has domain reachability.

```cmd
net config workstation
nltest /dsgetdc:corp.example
nltest /domain_trusts
nltest /dclist:corp.example
net accounts /domain
net group /domain
net group "Domain Admins" /domain
net group "Domain Controllers" /domain
net group "Domain Computers" /domain
net user /domain
net user <username> /domain
```

Assessment value:

- confirms domain membership and workstation configuration;
- identifies domain controllers and trusts;
- reviews password and lockout policy;
- validates high-value group membership;
- confirms whether basic domain enumeration is permitted from the current account.

> [!warning] Output volume and monitoring
> Some `net` and `nltest` commands produce broad domain output and may be monitored. Run only the commands needed for the objective, avoid full dumps in large domains, and capture summarized evidence where possible.

### Share discovery using native commands

```cmd
net view /domain
net view \\fileserver01 /all
net share
```

```powershell
Get-SmbShare -ErrorAction SilentlyContinue
Get-SmbMapping -ErrorAction SilentlyContinue
```

Assessment value:

- identifies visible domains, servers, and shares;
- confirms whether the local host exposes shares;
- supports targeted follow-up with [[06-resources/course-extensions/EXT-008-local-enum-and-share-discovery/01-student-quickstart|EXT-008-local-enum-and-share-discovery]].

> [!important] Share handling
> Seeing a share is not authorization to recursively copy or inspect everything inside it. Follow the share-review scope, use minimal sampling, and treat discovered documents or credentials as sensitive evidence.

***

## WMI and CIM enumeration

Windows Management Instrumentation and CIM can collect structured host and domain information using native Windows components. Prefer focused local queries unless remote WMI/CIM is explicitly in scope.

### Local WMI checks

```cmd
wmic computersystem get Name,Domain,Manufacturer,Model,Username,Roles /format:List
wmic qfe get Caption,Description,HotFixID,InstalledOn
wmic process list /format:list
wmic service list brief
wmic ntdomain get Caption,Description,DnsForestName,DomainName,DomainControllerAddress
wmic useraccount list /format:list
wmic group list /format:list
wmic sysaccount list /format:list
```

### Modern PowerShell CIM equivalents

```powershell
Get-CimInstance Win32_ComputerSystem | Select-Object Name,Domain,Manufacturer,Model,UserName,Roles
Get-CimInstance Win32_QuickFixEngineering | Select-Object HotFixID,Description,InstalledOn
Get-CimInstance Win32_Process | Select-Object ProcessId,Name,ExecutablePath,CommandLine
Get-CimInstance Win32_Service | Select-Object Name,State,StartMode,StartName,PathName
Get-CimInstance Win32_NTDomain | Select-Object DomainName,DnsForestName,DomainControllerAddress
Get-CimInstance Win32_UserAccount | Select-Object Name,Domain,Disabled,LocalAccount,SID
Get-CimInstance Win32_Group | Select-Object Name,Domain,LocalAccount,SID
```

Assessment value:

- provides structured host and domain context;
- helps compare legacy `wmic` output with modern PowerShell output;
- identifies service accounts, process command lines, patch state, and domain metadata;
- supports reporting when third-party enumeration tools are not allowed.

> [!warning] Command-line sensitivity
> Process and service command lines may contain internal paths, application arguments, or secrets accidentally embedded by administrators. Store output in the approved evidence location and avoid placing raw output in the report body unless required.

***

## Dsquery and LDAP-style filtering

`dsquery` is useful for finding Active Directory objects when RSAT PowerShell commands are not available. It is common on systems with AD DS administrative components and may be available in some managed environments.

### Basic object searches

```cmd
dsquery user
dsquery computer
dsquery group
dsquery ou
```

Search a specific container:

```cmd
dsquery * "CN=Users,DC=corp,DC=example"
```

Find a small sample of domain controllers:

```cmd
dsquery * -filter "(userAccountControl:1.2.840.113556.1.4.803:=8192)" -limit 5 -attr sAMAccountName distinguishedName
```

Find users with a specific User Account Control bit set, such as `PASSWD_NOTREQD`:

```cmd
dsquery * -filter "(&(objectCategory=person)(objectClass=user)(userAccountControl:1.2.840.113556.1.4.803:=32))" -attr distinguishedName sAMAccountName userAccountControl
```

### LDAP filter building blocks

LDAP filters are used to search Active Directory objects by object type, attributes, relationships, and bitwise values. Many AD enumeration tools build LDAP queries in the background, so understanding the basic syntax helps students validate findings manually and explain results more clearly in reports.

Common LDAP matching rules used in Active Directory queries:

| Matching rule | Practical meaning |
|---|---|
| `1.2.840.113556.1.4.803` | Bitwise AND match. The requested bit must be present. |
| `1.2.840.113556.1.4.804` | Bitwise OR match. At least one requested bit may be present. |
| `1.2.840.113556.1.4.1941` | Recursive matching for distinguished-name relationships, often useful for nested membership checks. |

A filter such as the following is common in AD enumeration:

```text
userAccountControl:1.2.840.113556.1.4.803:=8192
```

Breakdown:

| Filter part | Meaning |
|---|---|
| `userAccountControl` | The AD attribute being searched. |
| `1.2.840.113556.1.4.803` | The LDAP matching rule. In this case, a bitwise AND match. |
| `:=8192` | The decimal bitmask value that must be present. |
| `8192` | The `userAccountControl` value for a domain controller account. |

In other words, the filter asks Active Directory to return objects where the `userAccountControl` attribute contains the `8192` bit.

#### Common `userAccountControl` values

```mermaid
flowchart LR
    title["User Account Control Bit Values"]

    v1["1"]
    v2["2"]
    v32["32"]
    v64["64"]
    v128["128"]
    v512["512"]
    v2048["2048"]
    v4096["4096"]
    v8192["8192"]
    v65536["65536"]
    v524288["524288"]
    v1048576["1048576"]

    f1["Login Script Will Execute"] -.-> v1
    f2["Account Is Disabled"] -.-> v2
    f32["Password Not Required"] -.-> v32
    f64["Password Can't Change"] -.-> v64
    f128["Encrypted Text Password Allowed"] -.-> v128
    f512["Normal User Account"] -.-> v512
    f2048["Interdomain Trust Account"] -.-> v2048
    f4096["Domain Workstation or Member Server"] -.-> v4096
    f8192["Domain Controller"] -.-> v8192
    f65536["Password Does Not Expire"] -.-> v65536
    f524288["Trusted For Impersonation"] -.-> v524288
    f1048576["Account May Not Be Impersonated"] -.-> v1048576
```

#### Matching rule examples

Bitwise AND match:

```text
(userAccountControl:1.2.840.113556.1.4.803:=8192)
```

Returns objects where the `8192` bit is present.

Bitwise OR match:

```text
(userAccountControl:1.2.840.113556.1.4.804:=544)
```

Returns objects where any matching bit from the requested value is present.

Recursive distinguished-name match:

```text
(memberOf:1.2.840.113556.1.4.1941:=CN=Domain Admins,CN=Users,DC=corp,DC=example)
```

Returns objects that are direct or nested members of the specified group.

#### Common logical operators

| Operator | Meaning | Example concept |
|---|---|---|
| `&` | AND | Object is a user and has a specific attribute. |
| `\|` | OR | Object matches either condition. |
| `!` | NOT | Object does not have a specific flag. |

Example filter pattern:

```text
(&(objectClass=user)(!userAccountControl:1.2.840.113556.1.4.803:=64))
```

This means:

```text
Return objects where:
- objectClass is user
- AND the userAccountControl value does not contain the 64 bit
```

#### Practical assessment examples

Find disabled accounts:

```text
(&(objectCategory=person)(objectClass=user)(userAccountControl:1.2.840.113556.1.4.803:=2))
```

Find accounts where password is not required:

```text
(&(objectCategory=person)(objectClass=user)(userAccountControl:1.2.840.113556.1.4.803:=32))
```

Find domain controller accounts:

```text
(userAccountControl:1.2.840.113556.1.4.803:=8192)
```

Find accounts with password set to never expire:

```text
(&(objectCategory=person)(objectClass=user)(userAccountControl:1.2.840.113556.1.4.803:=65536))
```

Find trusted-for-delegation accounts:

```text
(userAccountControl:1.2.840.113556.1.4.803:=524288)
```

#### Assessment value

Understanding LDAP filter building blocks helps students:

- understand how many AD enumeration tools build queries underneath the interface;
- validate findings when graph, GUI, or PowerShell tooling is unavailable;
- create focused searches instead of collecting unnecessary domain-wide data;
- document the exact AD attribute, matching rule, and logic used to support a finding;
- explain why a result matters instead of only copying tool output.

> [!warning] Keep filters focused
> LDAP filters are powerful and can return large amounts of sensitive directory data. Avoid broad all-object collection unless explicitly required by the rules of engagement. Prefer targeted filters that answer a defined assessment question, and store any exported results as sensitive evidence.
***

## RSAT / Active Directory PowerShell commands

**Tool family:** Remote Server Administration Tools and Microsoft-supported Active Directory PowerShell commands  
**Best use:** supported AD enumeration and administrator-readable validation from an approved Windows host

RSAT is useful because it maps directly to how many administrators operate AD. If RSAT is not installed, do not install it unless approved by the client or lab owner.

### Availability checks

```powershell
Get-Command Get-ADDomain -ErrorAction SilentlyContinue
Get-Command Get-ADUser -ErrorAction SilentlyContinue
Get-Command Get-ADGroupMember -ErrorAction SilentlyContinue
Get-Command Get-ADComputer -ErrorAction SilentlyContinue
```

### Domain and controller review

```powershell
Get-ADDomain
Get-ADForest
Get-ADDomainController -Filter * | Select-Object HostName,Site,IPv4Address,OperatingSystem
```

### Users, groups, and computers

```powershell
Get-ADUser -Filter * -Properties Description,LastLogonDate,PasswordLastSet | Select-Object SamAccountName,Enabled,LastLogonDate,PasswordLastSet
Get-ADGroup -Filter * | Select-Object Name,GroupScope,GroupCategory
Get-ADGroupMember "Domain Admins" -Recursive | Select-Object Name,SamAccountName,ObjectClass
Get-ADComputer -Filter * -Properties OperatingSystem,LastLogonDate | Select-Object Name,OperatingSystem,LastLogonDate
```

### OUs, GPO-linked review, and search bases

```powershell
Get-ADOrganizationalUnit -Filter * | Select-Object Name,DistinguishedName
Get-ADObject -LDAPFilter "(objectClass=groupPolicyContainer)" -Properties displayName | Select-Object displayName,DistinguishedName
Get-ADUser -Filter * -SearchBase "OU=Workstations,DC=corp,DC=example"
```

### ACL and delegation spot checks

```powershell
$dn = (Get-ADGroup "Domain Admins").DistinguishedName
(Get-Acl "AD:\$dn").Access | Select-Object IdentityReference,ActiveDirectoryRights,AccessControlType,ObjectType,InheritedObjectType,IsInherited
```

Assessment value:

- validates graph findings from [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]];
- produces administrator-readable output;
- helps confirm exact objects, groups, OUs, and distinguished names;
- reduces reliance on broad third-party output when only a small proof point is needed.

***

## Native file-transfer validation

File transfer is a practical part of living-off-the-land work, but it must be handled carefully. Use benign files, approved destinations, approved ports, and clear naming. Do not transfer tools, payloads, client data, or collected evidence through ad hoc channels unless the rules of engagement explicitly approve it.

Recommended evidence path:

```text
C:\Engagements\<Client>\Evidence\01-native-triage\05-file-transfer-validation\
```

Recommended benign test files:

```powershell
"LOTL transfer test - $(Get-Date -Format o)" | Out-File C:\Windows\Temp\lotl-transfer-test.txt -Encoding ascii
Get-FileHash C:\Windows\Temp\lotl-transfer-test.txt -Algorithm SHA256
```

### SMB copy pattern

Use this when an approved internal share is provided.

```powershell
Copy-Item C:\Windows\Temp\lotl-transfer-test.txt \\fileserver01\approved-share\lotl-transfer-test.txt
Get-FileHash \\fileserver01\approved-share\lotl-transfer-test.txt -Algorithm SHA256
```

### PowerShell web request pattern

Use this only with an approved internal staging server.

```powershell
Invoke-WebRequest -Uri "http://staging.corp.example/files/readme.txt" -OutFile "C:\Windows\Temp\readme.txt"
Get-FileHash "C:\Windows\Temp\readme.txt" -Algorithm SHA256
```

### BITS transfer pattern

BITS can be useful in enterprise environments because it is a Windows-native transfer service designed for background transfers.

```powershell
Start-BitsTransfer -Source "http://staging.corp.example/files/readme.txt" -Destination "C:\Windows\Temp\readme.txt"
Get-FileHash "C:\Windows\Temp\readme.txt" -Algorithm SHA256
```

CMD variant:

```cmd
bitsadmin /transfer lotltest /priority foreground http://staging.corp.example/files/readme.txt C:\Windows\Temp\readme.txt
```

### Certutil validation pattern

`certutil.exe` is a built-in Windows binary with certificate-management functions and is also widely known for file-transfer abuse. In this course extension, treat it as an awareness and validation item, not a preferred transfer method.

```cmd
certutil.exe -urlcache -split -f http://staging.corp.example/files/readme.txt C:\Windows\Temp\readme.txt
```

### Certreq upload-style validation pattern

Some environments include `certreq.exe`, which can submit certificate-related requests and may also generate outbound HTTP traffic. Use only with a benign file and an approved internal collection endpoint.

```cmd
certreq.exe -Post -config http://collector.corp.example:8000/ C:\Windows\Temp\lotl-transfer-test.txt
```

> [!warning] File-transfer noise and control expectations
> Native transfer methods may be blocked, logged, or alerted on. This is expected. The assessment value is to determine which transfer paths are available, which controls observe them, and whether the organization’s assumptions match reality. Do not frame blocked transfers as failures; they are useful control-validation outcomes.

> [!important] No unapproved tooling transfer
> Do not use this section to stage offensive binaries, payloads, credential material, or client data. Use benign test files unless the lab exercise or signed rules of engagement explicitly require something else.

***

## LOLBAS and GTFOBins references

LOLBAS and GTFOBins are public references for binaries and scripts that can perform functions beyond their obvious administrative purpose. For this Windows-focused course extension, LOLBAS is the primary reference. GTFOBins is useful context when comparing Windows and Linux assessment workflows.

Common function categories:

| Category | Assessment interpretation |
|---|---|
| Download | Can the host retrieve benign files from an approved source? |
| Upload | Can the host send benign files to an approved collection point? |
| File read | Can native tools expose files outside the expected workflow? |
| File write | Can native tools write into sensitive or unexpected locations? |
| Command execution | Can administrative tools execute child processes in ways that affect monitoring assumptions? |
| Bypass-like behavior | Does the environment rely too heavily on simple binary allow-lists? |

Use these references to understand capability classes, then validate only what is in scope. Do not use LOLBAS research as a shortcut around change-control, monitoring, or approved test boundaries.

***

## Sysinternals Suite

**Tool family:** Microsoft Sysinternals  
**Best use:** host triage, process review, network listener review, autorun review, ACL checks, file-signature checks, and evidence-quality screenshots or exports

Recommended folder:

```text
C:\Engagements\<Client>\Tools\02-living-off-the-land\Sysinternals\
```

### Why Sysinternals is useful

Sysinternals tools are Microsoft-published, widely recognized, and frequently accepted in enterprise environments. They are useful when the assessment objective is to validate system state rather than introduce offensive tooling.

Common tools:

| Tool | Assessment use |
|---|---|
| Process Explorer | Review processes, parent/child relationships, loaded DLLs, and token context |
| Process Monitor | Targeted file, registry, process, and network event capture |
| Autoruns | Startup and persistence surface review |
| TCPView | Active connection and listener review |
| AccessChk | Local file, registry, service, and object permission review |
| Sigcheck | Signature, version, and hash review for binaries |
| PsLoggedOn | Local and remote logon visibility where permitted |
| PsService | Service review and service configuration checks |
| Strings | Static string review of approved files |

### Common safe checks

```powershell
cd C:\Engagements\<Client>\Tools\02-living-off-the-land\Sysinternals
.\sigcheck.exe -accepteula -h -i C:\Windows\System32\cmd.exe
.\tcpview.exe -accepteula
.\autoruns.exe -accepteula
```

AccessChk examples for authorized local checks:

```powershell
.\accesschk.exe -accepteula -uwcqv "Authenticated Users" *
.\accesschk.exe -accepteula -uws "Users" C:\
```

> [!warning] Permission interpretation
> AccessChk findings are leads, not final conclusions. Validate whether a permission is relevant, whether it is actually reachable by the current user, and whether compensating controls exist before reporting impact.

### Evidence handling

Export or screenshot only the minimum required evidence. Avoid screenshots that expose unrelated usernames, command lines, file paths, or sensitive process arguments.

***

## AD Explorer

**Tool:** AD Explorer  
**Best use:** visual AD browsing, object inspection, and AD snapshots for offline review

Recommended folder:

```text
C:\Engagements\<Client>\Tools\02-living-off-the-land\ADExplorer\
```

### Why AD Explorer is useful

AD Explorer is a Microsoft Sysinternals tool. It is useful when students need to understand AD structure visually or when a consultant wants a read-focused snapshot of OUs, users, groups, computers, and selected attributes.

Common use cases:

- browse OUs and object placement;
- inspect group membership;
- review object attributes;
- compare AD snapshots in lab scenarios;
- support screenshots for training reports.

> [!important] Snapshot sensitivity
> AD snapshots can contain usernames, group structure, descriptions, email addresses, hostnames, delegation attributes, and other internal information. Treat snapshots as sensitive evidence.

Recommended evidence location:

```text
C:\Engagements\<Client>\Evidence\01-native-triage\07-adexplorer\
```

***

## Evidence handling

LOTL evidence can become broad quickly because native commands often return entire object lists, group membership, process lists, environment variables, or file paths. Store raw output in the approved evidence folder, but use only focused excerpts in reports.

Record the following for each command group:

- command or GUI tool used;
- source host and current user;
- time of execution;
- domain or target object reviewed;
- reason the command was run;
- output file path and hash where applicable;
- whether the output supports a finding or only provides context.

Example minimal export pattern:

```powershell
$stamp = Get-Date -Format yyyyMMdd-HHmmss
Get-ADGroupMember "Domain Admins" -Recursive |
  Select-Object Name,SamAccountName,ObjectClass |
  Export-Csv "C:\Engagements\<Client>\Evidence\01-native-triage\02-domain-context\domain-admins-$stamp.csv" -NoTypeInformation
Get-FileHash "C:\Engagements\<Client>\Evidence\01-native-triage\02-domain-context\domain-admins-$stamp.csv" -Algorithm SHA256
```

> [!note] Reporting standard
> Reports should explain what the native evidence proves. Avoid attaching full user lists, full share listings, AD snapshots, or process dumps unless the client specifically asks for them.

***

## Cleanup

Stop the transcript:

```powershell
Stop-Transcript
```

Review generated evidence:

```powershell
Get-ChildItem C:\Engagements\<Client>\Evidence\01-native-triage -Recurse | Select-Object FullName,Length,LastWriteTime
```

Cleanup actions:

- close GUI tools such as TCPView, Process Explorer, Autoruns, and AD Explorer;
- move exports into the approved evidence folder;
- remove benign transfer-test files from temporary locations if required;
- preserve transcripts, hashes, and screenshots when evidence retention is required;
- document commands that failed because of permissions, missing components, or network controls.

***

## Quick reference

### First local baseline

```powershell
hostname
whoami /all
ipconfig /all
route print
arp -a
klist
```

### Domain context without RSAT

```cmd
net config workstation
nltest /dsgetdc:corp.example
nltest /domain_trusts
net accounts /domain
net group "Domain Admins" /domain
```

### WMI/CIM context

```powershell
Get-CimInstance Win32_ComputerSystem
Get-CimInstance Win32_QuickFixEngineering
Get-CimInstance Win32_Service | Select-Object Name,State,StartName,PathName
```

### Dsquery examples

```cmd
dsquery user
dsquery computer
dsquery * -filter "(userAccountControl:1.2.840.113556.1.4.803:=8192)" -limit 5 -attr sAMAccountName
```

### Benign transfer validation

```powershell
"LOTL transfer test" | Out-File C:\Windows\Temp\lotl-transfer-test.txt -Encoding ascii
Get-FileHash C:\Windows\Temp\lotl-transfer-test.txt -Algorithm SHA256
```

***

## Sources

- Microsoft Sysinternals downloads: https://learn.microsoft.com/en-us/sysinternals/downloads/
- Microsoft AD Explorer: https://learn.microsoft.com/en-us/sysinternals/downloads/adexplorer
- Microsoft TCPView: https://learn.microsoft.com/en-us/sysinternals/downloads/tcpview
- Microsoft Autoruns: https://learn.microsoft.com/en-us/sysinternals/downloads/autoruns
- Microsoft AccessChk: https://learn.microsoft.com/en-us/sysinternals/downloads/accesschk
- Microsoft Sigcheck: https://learn.microsoft.com/en-us/sysinternals/downloads/sigcheck
- Microsoft Remote Server Administration Tools overview: https://learn.microsoft.com/en-us/troubleshoot/windows-server/system-management-components/remote-server-administration-tools
- Microsoft Active Directory PowerShell reference: https://learn.microsoft.com/powershell/
- Microsoft Group Policy PowerShell reference: https://learn.microsoft.com/powershell/
- Microsoft WMI documentation: https://learn.microsoft.com/en-us/windows/win32/wmisdk/wmi-start-page
- Microsoft CIM cmdlets reference: https://learn.microsoft.com/powershell/
- Microsoft `net` command reference: https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/net
- Microsoft `nltest` command reference: https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc731935(v=ws.11)
- Microsoft `dsquery` command reference: https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-server-2012-r2-and-2012/cc732952(v=ws.11)
- Microsoft ADSI search filter syntax: https://learn.microsoft.com/en-us/windows/win32/adsi/search-filter-syntax
- Microsoft UserAccountControl attribute flags: https://learn.microsoft.com/en-us/troubleshoot/windows-server/active-directory/useraccountcontrol-manipulate-account-properties
- Microsoft BITS overview: https://learn.microsoft.com/en-us/windows/win32/bits/background-intelligent-transfer-service-portal
- LOLBAS Project: https://lolbas-project.github.io/
- GTFOBins Project: https://gtfobins.github.io/
