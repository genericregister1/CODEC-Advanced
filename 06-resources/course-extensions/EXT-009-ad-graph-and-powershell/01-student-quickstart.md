---
id: EXT-009-STUDENT
title: EXT-009 AD Graph and PowerShell Enumeration Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [course-extension, active-directory, bloodhound, sharphound, powershell, student]
extension: EXT-009-ad-graph-and-powershell
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - sensitive-ad-graph-evidence
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-009 — AD Graph and PowerShell Enumeration

## How to Use This Extension

This extension may or may not be delivered live. It is still included in the student package as a standalone self-study guide for approved lab, cyber-range, or explicitly authorized environments.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Use only authorized workflows or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** SharpHound / BloodHound CE collector and PowerShell-assisted AD validation  
**Manual focus:** AD relationship collection, BloodHound CE import preparation, PowerShell-assisted validation, read-focused collection scoping, and evidence handling

> [!warning] Authorized-use boundary
> AD graph collection can expose sensitive structure: privileged groups, delegation, sessions, local-admin paths, trusts, and user-to-host relationships. Run collection only inside the approved domain, time window, and collection-method scope.

> [!note] PowerView moved
> PowerView is now covered in [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart#PowerView legacy AD enumeration reference|EXT-006-windows-tooling#PowerView legacy AD enumeration reference]] because it is useful but legacy/deprecated. This file focuses on current BloodHound CE collection with SharpHound and lightweight PowerShell validation.

***

## Recommended folders

```text
C:\Engagements\<Client>\Tools\03-ad-graph\
  SharpHound\

C:\Engagements\<Client>\Evidence\03-ad-graph\
  SharpHound\
```

Start transcript:

```powershell
$stamp = Get-Date -Format yyyyMMdd-HHmmss
Start-Transcript -Path "C:\Engagements\<Client>\Evidence\00-transcripts\ad-graph-$stamp.txt"
```

***

## SharpHound / BloodHound CE collector

**Tool:** SharpHound  
**Status:** Current BloodHound CE collector family  
**Best use:** Collect AD graph data for BloodHound CE analysis  
**Runtime:** Windows executable / .NET-dependent build behavior varies by release

### Assessment purpose

SharpHound collects AD relationship data so BloodHound CE can model attack paths, administrative relationships, group nesting, sessions, trusts, ACLs, and related AD exposure.

Use it to answer questions such as:

- which principals have privileged paths;
- which groups create unintended administrative reach;
- whether local-admin relationships create lateral-movement exposure;
- where ACLs introduce delegation risk;
- whether tiering boundaries are being crossed.

> [!important] Collection scope
> SharpHound output can reveal high-value AD relationships. Store collection ZIP files as sensitive evidence and do not upload them to unapproved systems.

### Preparation

```powershell
cd C:\Engagements\<Client>\Tools\03-ad-graph\SharpHound
Get-FileHash .\SharpHound.exe -Algorithm SHA256
.\SharpHound.exe --help
```

### Common collection concepts

| Concept | Use |
|---|---|
| Collection methods | Control what categories of AD data are collected |
| Domain | Pin collection to the approved domain |
| Domain controller | Pin collection to a known DC for repeatability |
| Output directory | Keep collection files in the approved evidence folder |
| Output prefix | Label data by client, date, and collection type |
| Zip output | Package output for BloodHound import |

### Bounded examples

A conservative first collection for domain-level metadata:

```powershell
.\SharpHound.exe --CollectionMethods DCOnly --OutputDirectory C:\Engagements\<Client>\Evidence\03-ad-graph\SharpHound --OutputPrefix baseline-dconly
```

A broader but still standard authorized collection:

```powershell
.\SharpHound.exe --CollectionMethods All --Domain corp.example --OutputDirectory C:\Engagements\<Client>\Evidence\03-ad-graph\SharpHound --OutputPrefix approved-ad-collection
```

> [!note] Operational tuning
> In production, collection method selection should be aligned to the ROE. Avoid collecting categories that are not needed for the objective.

### Evidence handling

Record:

- collector version and hash;
- source host and user;
- collection methods;
- domain and DC used;
- start and stop time;
- output ZIP filename and hash;
- whether data was imported into BloodHound CE.

### Cleanup

```powershell
Stop-Transcript
```

Move collection artifacts to:

```text
C:\Engagements\<Client>\Evidence\03-ad-graph\SharpHound\
```


***

## PowerShell-assisted AD validation

SharpHound is used for graph collection. PowerShell is used to validate high-value findings, confirm context, and produce small evidence snippets that are easier to explain in reports. Use Microsoft-supported AD cmdlets when RSAT is available. If RSAT is not available, record that limitation and validate through another approved method.

> [!note] Separation of purpose
> SharpHound produces graph data for analysis. PowerShell validation should be targeted and minimal: confirm the exact object, group, ACL, OU, GPO, host, or trust relationship that supports a finding.

### Availability checks

```powershell
Get-Command Get-ADDomain -ErrorAction SilentlyContinue
Get-Command Get-ADUser -ErrorAction SilentlyContinue
Get-Command Get-ADGroupMember -ErrorAction SilentlyContinue
```

If these commands are unavailable, use [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]] for native alternatives and record the limitation in the evidence notes.

### Module import and command discovery

```powershell
Import-Module ActiveDirectory -ErrorAction SilentlyContinue
Import-Module GroupPolicy -ErrorAction SilentlyContinue
Get-Command -Module ActiveDirectory | Select-Object Name
Get-Command -Module GroupPolicy | Select-Object Name
```

Use command discovery at the start of the test to confirm what is actually available on the provided Windows machine. Do not assume that RSAT, the Group Policy module, or the AD provider drive is installed.

### Operator, domain, and DC context

```powershell
whoami
whoami /groups
$domain = Get-ADDomain
$forest = Get-ADForest
$dc = Get-ADDomainController -Discover
$domain | Select-Object DNSRoot,NetBIOSName,DomainMode,DistinguishedName
$forest | Select-Object Name,ForestMode,RootDomain,Domains
$dc | Select-Object HostName,Site,IPv4Address,OperatingSystem
```

For repeatability, pin later AD cmdlets to an approved domain controller when useful:

```powershell
$Server = $dc.HostName
Get-ADDomain -Server $Server
```

> [!tip] Repeatability
> Pinning to a known domain controller makes screenshots, timestamps, and follow-up validation easier to explain. Record the DC name used for evidence collection.

### Password and account policy review

```powershell
Get-ADDefaultDomainPasswordPolicy | Select-Object ComplexityEnabled,MinPasswordLength,MaxPasswordAge,LockoutThreshold,LockoutDuration,LockoutObservationWindow
Get-ADFineGrainedPasswordPolicy -Filter * | Select-Object Name,Precedence,MinPasswordLength,LockoutThreshold,AppliesTo
```

Use this to support findings about weak password policy, lockout policy, or inconsistent fine-grained password policies. This is policy enumeration only; do not test passwords or perform authentication guessing from this section.

### Group-path validation

```powershell
Get-ADGroup "Domain Admins" -Properties Members,Description | Select-Object Name,Description,Members
Get-ADGroupMember "Domain Admins" -Recursive | Select-Object Name,SamAccountName,ObjectClass
Get-ADPrincipalGroupMembership alice | Select-Object Name,GroupCategory,GroupScope
```

Common groups worth validating when they appear in graph paths or report findings:

```powershell
"Domain Admins","Enterprise Admins","Schema Admins","Account Operators","Server Operators","Backup Operators","Print Operators","Remote Management Users","Group Policy Creator Owners" |
  ForEach-Object { Get-ADGroup $_ -ErrorAction SilentlyContinue | Select-Object Name,DistinguishedName }
```

### Protected and high-impact account review

```powershell
Get-ADUser -LDAPFilter "(adminCount=1)" -Properties AdminCount,Enabled,LastLogonDate,PasswordLastSet |
  Select-Object SamAccountName,Enabled,AdminCount,LastLogonDate,PasswordLastSet

Get-ADGroup -LDAPFilter "(adminCount=1)" -Properties AdminCount |
  Select-Object Name,AdminCount,DistinguishedName
```

Use this to understand why certain accounts or groups may be protected by administrative SDProp behavior. Keep the output minimal and tied to a specific finding.

### Computer and local-admin path support

```powershell
Get-ADComputer -Filter * -Properties DNSHostName,OperatingSystem,Enabled,LastLogonDate,IPv4Address |
  Select-Object Name,DNSHostName,OperatingSystem,Enabled,LastLogonDate,IPv4Address
```

For targeted host validation:

```powershell
Get-ADComputer "WS-01" -Properties DNSHostName,OperatingSystem,MemberOf,ManagedBy,LastLogonDate |
  Select-Object Name,DNSHostName,OperatingSystem,ManagedBy,LastLogonDate,MemberOf
```

### Service account and SPN inventory

```powershell
Get-ADUser -LDAPFilter "(servicePrincipalName=*)" -Properties ServicePrincipalName,Enabled,PasswordLastSet,LastLogonDate,Description |
  Select-Object SamAccountName,Enabled,PasswordLastSet,LastLogonDate,Description,ServicePrincipalName
```

Use this to identify service-principal exposure and support AD hygiene findings. Treat service-account inventories as sensitive because they can reveal application architecture and privileged service boundaries.

### Delegation-related validation

```powershell
Get-ADComputer -Filter * -Properties TrustedForDelegation,TrustedToAuthForDelegation,msDS-AllowedToDelegateTo |
  Where-Object { $_.TrustedForDelegation -or $_.TrustedToAuthForDelegation -or $_.'msDS-AllowedToDelegateTo' } |
  Select-Object Name,TrustedForDelegation,TrustedToAuthForDelegation,msDS-AllowedToDelegateTo

Get-ADUser -Filter * -Properties TrustedForDelegation,TrustedToAuthForDelegation,msDS-AllowedToDelegateTo |
  Where-Object { $_.TrustedForDelegation -or $_.TrustedToAuthForDelegation -or $_.'msDS-AllowedToDelegateTo' } |
  Select-Object SamAccountName,TrustedForDelegation,TrustedToAuthForDelegation,msDS-AllowedToDelegateTo
```

This supports review of delegation relationships shown in BloodHound CE. Do not extend this into ticket manipulation or credential abuse in this course extension.

### Trust and forest relationship review

```powershell
Get-ADTrust -Filter * | Select-Object Name,Source,Target,Direction,TrustType,TrustAttributes
Get-ADForest | Select-Object Name,Domains,GlobalCatalogs,Sites
```

Use this to validate cross-domain or cross-forest relationships that may change the interpretation of BloodHound paths.

### Site, subnet, and domain-controller placement

```powershell
Get-ADReplicationSite -Filter * | Select-Object Name
Get-ADReplicationSubnet -Filter * -Properties Site | Select-Object Name,Site
Get-ADDomainController -Filter * | Select-Object HostName,Site,IPv4Address,IsGlobalCatalog,OperationMasterRoles
```

This is useful when graph data shows unexpected session paths, authentication flows, or domain-controller selection patterns.

### OU and GPO support

```powershell
Get-ADOrganizationalUnit -Filter * | Select-Object Name,DistinguishedName
Get-ADObject -LDAPFilter "(objectClass=groupPolicyContainer)" -Properties displayName,gPCFileSysPath |
  Select-Object displayName,DistinguishedName,gPCFileSysPath
```

If the Group Policy module is available, use it for cleaner GPO validation:

```powershell
Get-GPO -All | Select-Object DisplayName,Owner,CreationTime,ModificationTime,GpoStatus
Get-GPInheritance -Target "OU=Workstations,DC=corp,DC=example"
Get-GPOReport -Name "Workstation Baseline" -ReportType Html -Path "C:\Engagements\<Client>\Evidence\03-ad-graph\gpo-workstation-baseline.html"
```

> [!important] GPO report handling
> GPO reports can contain scripts, software deployment paths, registry settings, local group changes, and internal server names. Store them as sensitive evidence and only extract the specific settings needed for the finding.

### ACL and ownership spot checks

```powershell
$dn = (Get-ADGroup "Helpdesk Operators").DistinguishedName
Get-Acl "AD:\$dn" |
  Select-Object Owner,Group,AccessToString
```

Use ACL spot checks to confirm a specific BloodHound edge or administrative delegation. Avoid dumping broad ACL sets unless the ROE explicitly requires it.

### Focused object review

```powershell
Get-ADUser alice -Properties MemberOf,Description,LastLogonDate,PasswordLastSet,Enabled |
  Select-Object SamAccountName,Enabled,LastLogonDate,PasswordLastSet,Description,MemberOf

Get-ADGroup "Helpdesk Operators" -Properties Members,ManagedBy,Description |
  Select-Object Name,Description,ManagedBy,Members

Get-ADObject -Identity "CN=alice,CN=Users,DC=corp,DC=example" -Properties whenCreated,whenChanged,adminCount |
  Select-Object Name,ObjectClass,whenCreated,whenChanged,adminCount,DistinguishedName
```

### LDAP filter examples for targeted validation

```powershell
## Disabled users
Get-ADUser -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=2)" | Select-Object SamAccountName,Enabled

## Users with SPNs
Get-ADUser -LDAPFilter "(servicePrincipalName=*)" -Properties ServicePrincipalName | Select-Object SamAccountName,ServicePrincipalName

## Computers with unconstrained delegation flag
Get-ADComputer -LDAPFilter "(userAccountControl:1.2.840.113556.1.4.803:=524288)" -Properties TrustedForDelegation |
  Select-Object Name,TrustedForDelegation
```

### Minimal evidence export

For course labs, console output is usually enough. For larger engagements, export small, finding-specific datasets only:

```powershell
Get-ADGroupMember "Domain Admins" -Recursive |
  Select-Object Name,SamAccountName,ObjectClass |
  Export-Csv "C:\Engagements\<Client>\Evidence\03-ad-graph\domain-admins-recursive.csv" -NoTypeInformation
```

> [!warning] Avoid broad exports
> Do not export full user, computer, group, or ACL inventories unless the ROE explicitly allows it and there is a clear assessment objective. Prefer targeted evidence that explains one finding at a time.

### Evidence standard

Record only the minimum output needed to support the finding:

- object name and distinguished name;
- group membership path;
- relevant OU or GPO relationship;
- relevant host, site, or domain controller;
- timestamp and operator account;
- whether the same point was visible in BloodHound CE.

Avoid pasting full domain dumps or broad user/computer lists into report artifacts.

***

## Sources

- BloodHound documentation — SharpHound Community Edition collector: https://bloodhound.specterops.io/collect-data/ce-collection/sharphound
- BloodHound documentation — SharpHound CE flags and collection tuning: https://bloodhound.specterops.io/collect-data/ce-collection/sharphound-flags
- SpecterOps SharpHound repository: https://github.com/SpecterOps/SharpHound
- Microsoft Learn — Active Directory PowerShell module: https://learn.microsoft.com/en-us/powershell/module/activedirectory/
- Microsoft Learn — `Get-ADUser`: https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-aduser
- Microsoft Learn — `Get-ADGroupMember`: https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adgroupmember
- Microsoft Learn — `Get-ADTrust`: https://learn.microsoft.com/en-us/powershell/module/activedirectory/get-adtrust
- Microsoft Learn — GroupPolicy PowerShell module: https://learn.microsoft.com/en-us/powershell/module/grouppolicy/

***
