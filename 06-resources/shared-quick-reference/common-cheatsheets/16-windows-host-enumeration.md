---
id: CHEAT-16
title: Windows Host Enumeration
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-19
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# Windows Host Enumeration

## Identity and Privilege

```cmd
whoami
whoami /user
whoami /groups
whoami /priv
whoami /all
hostname
```

PowerShell:

```powershell
[System.Security.Principal.WindowsIdentity]::GetCurrent()
```

## System Information

```cmd
systeminfo
ver
wmic os get Caption,Version,BuildNumber,OSArchitecture
```

PowerShell:

```powershell
Get-ComputerInfo
Get-CimInstance Win32_OperatingSystem
Get-HotFix
```

## Networking

```cmd
ipconfig /all
route print
arp -a
netstat -ano
```

PowerShell:

```powershell
Get-NetIPConfiguration
Get-NetIPAddress
Get-NetRoute
Get-NetTCPConnection
Get-DnsClientServerAddress
Get-NetConnectionProfile
```

## Users and Groups

```cmd
net user
net localgroup
net localgroup Administrators
```

Domain context:

```cmd
net user /domain
net group /domain
```

PowerShell:

```powershell
Get-LocalUser
Get-LocalGroup
Get-LocalGroupMember Administrators
```

## Sessions and Logons

```cmd
query user
qwinsta
```

PowerShell:

```powershell
Get-CimInstance Win32_LoggedOnUser
```

## Shares and Connections

```cmd
net share
net use
cmdkey /list
```

PowerShell:

```powershell
Get-SmbShare
Get-SmbMapping
Get-SmbConnection
Get-PSDrive -PSProvider FileSystem
```

## Processes

```cmd
tasklist /v
tasklist /svc
```

PowerShell:

```powershell
Get-Process
Get-CimInstance Win32_Process |
  Select-Object ProcessId,Name,ExecutablePath,CommandLine
```

## Services

```cmd
sc query
sc qc <SERVICE>
```

PowerShell:

```powershell
Get-CimInstance Win32_Service |
  Select-Object Name,DisplayName,StartName,State,StartMode,PathName |
  Sort-Object StartName
```

Review:

```text
Privileged service account
Writable binary or directory
Unquoted service path
Unexpected executable path
Weak service permissions
```

## Scheduled Tasks

```cmd
schtasks /query /fo LIST /v
```

PowerShell:

```powershell
Get-ScheduledTask
Get-ScheduledTaskInfo -TaskName '<TASK>'
```

Summarize identities/actions:

```powershell
Get-ScheduledTask | ForEach-Object {
  [pscustomobject]@{
    TaskName = $_.TaskName
    User     = $_.Principal.UserId
    RunLevel = $_.Principal.RunLevel
    Actions  = ($_.Actions | ForEach-Object Execute) -join ';'
  }
} | Format-Table -AutoSize
```

## Files and ACLs

```cmd
icacls C:\Path
icacls C:\Path\file.ps1
```

PowerShell:

```powershell
Get-Acl C:\Path\file.ps1 | Format-List
(Get-Acl C:\Path\file.ps1).Access |
  Format-Table IdentityReference,FileSystemRights,AccessControlType,IsInherited
```

Search scripts/configuration:

```powershell
Get-ChildItem C:\ -Recurse -ErrorAction SilentlyContinue \
  -Include *.ps1,*.bat,*.cmd,*.vbs,*.xml,*.config,*.ini
```

## Environment and History

```cmd
set
```

PowerShell:

```powershell
Get-ChildItem Env:
(Get-PSReadLineOption).HistorySavePath
Get-History
```

Do not collect unrelated personal data.

## Defender and Firewall

```powershell
Get-MpComputerStatus
Get-NetFirewallProfile
Get-NetFirewallRule | Where-Object Enabled -eq 'True'
```

## Domain Information

```cmd
systeminfo | findstr /B /C:"Domain"
nltest /dsgetdc:<DOMAIN>
nltest /sc_verify:<DOMAIN>
```

PowerShell with AD module:

```powershell
Get-ADDomain
Get-ADComputer $env:COMPUTERNAME -Properties DistinguishedName
```

## Local vs Domain Collision

```text
DOMAIN\name      domain account
HOST\name        local account
.\name           local account
```

Compare SIDs rather than visible names.

## Enumeration Workflow

```text
1. Identity/token.
2. OS/build.
3. Networking and domain.
4. Local users/groups.
5. Shares/saved credentials.
6. Processes/services.
7. Scheduled tasks.
8. Writable files/ACLs.
9. Security controls.
10. Evidence and reset plan.
```

## Cleanup

- Remove uploaded tools.
- Remove output files from target.
- Restore modified scripts/tasks/services.
- Stop temporary listeners.
- Clear only course-generated history where required.
