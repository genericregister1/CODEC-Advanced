---
id: EXT-005-STUDENT
title: EXT-005 Password Spraying Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-17
tags: [course-extension, password-spraying, active-directory, authentication, sensitive, student]
extension: EXT-005-password-spraying
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: sensitive
student_execution_boundary: lab-only-or-cadre-approved
cadre_controlled_components: 
  - lockout-risk-management
  - credential-material-handling
  - authentication-testing-execution
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# EXT-005 — Password Spraying

## How to Use This Extension

This is a sensitive extension. It is included so students understand the capability, risk, evidence implications, and stop-work boundaries. Run hands-on activity only in lab-only or explicitly cadre-approved scope.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Replace placeholders only with instructor-approved or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

Password spraying is an authentication attack in which a small number of common passwords are attempted against a larger list of usernames or email addresses. In an authorized penetration test or red-team engagement, this technique may identify weak password practices and provide an initial foothold or a path for access expansion. Because password spraying interacts directly with production authentication systems, it must be planned carefully and performed only when explicitly permitted by the rules of engagement.

> **Important:** The examples in this section are intended for authorized lab environments and approved assessments only. Always confirm that password spraying, username enumeration, and the supporting enumeration techniques are permitted before performing them.

## Password Spraying Considerations

Password spraying differs from traditional brute forcing. A brute-force attack commonly attempts many passwords against one or more accounts, which can rapidly trigger account lockouts. Password spraying is more controlled: one candidate password is tested across many users, followed by a delay before any additional password is attempted.

### Password Spray Visualization

| **Attack** | **Username**             | **Password** |
| ---------- | ------------------------ | ------------ |
| 1          | john.doe@example.local   | Welcome1     |
| 1          | jane.doe@example.local   | Welcome1     |
| 1          | john.smith@example.local | Welcome1     |
| DELAY      |                          |              |
| 2          | john.doe@example.local   | Passw0rd     |
| 2          | jane.doe@example.local   | Passw0rd     |
| 2          | john.smith@example.local | Passw0rd     |
| DELAY      |                          |              |
| 3          | john.doe@example.local   | Summer2026   |
| 3          | jane.doe@example.local   | Summer2026   |

Even when performed carefully, password spraying can still cause account lockouts, generate alerts, or disrupt business operations. Operators should introduce appropriate delays between attempts, stay well below any lockout threshold, and maintain accurate notes for all accounts, timestamps, targets, and passwords tested.

Internal password spraying may also be used after obtaining an initial foothold to expand access. The same lockout considerations apply, but internal access may make it possible to enumerate the domain password policy first, reducing the risk of accidental account lockouts.

## Why Enumerate the Password Policy?

Password policy enumeration is an important early step during Active Directory assessments because it explains how the environment controls authentication attempts. The policy can identify the minimum password length, whether complexity is enabled, password history requirements, the maximum password age, the lockout threshold, the lockout observation window, and the lockout duration.

This information directly affects password spraying decisions. Users frequently choose passwords that satisfy only the minimum requirements enforced by the domain. For example, if the minimum length is eight characters and complexity is enabled, weak but policy-compliant passwords may still exist. At the same time, the lockout threshold and observation window determine how conservative the spray plan must be.

Password policy enumeration is relevant in two common assessment situations:

1. **No credentials have been obtained:** The assessment starts from an unauthenticated position. The operator must attempt to identify valid users and determine whether the password policy can be obtained anonymously before deciding whether spraying is appropriate.
2. **One valid domain user has been obtained:** The operator can authenticate to the domain but may need to expand access. In this case, the password policy should be enumerated before spraying additional users so that candidate passwords and timing can be selected responsibly.

The purpose of this preparation is not to guess passwords blindly. The purpose is to make an informed decision based on the rules of engagement, the account lockout policy, the password requirements, any fine-grained password policies that may apply, and any client-provided constraints. Locking out users is counterproductive during penetration tests and can be especially disruptive during red-team engagements because it creates noise, affects business operations, and may force administrative response before assessment objectives are complete.

## Choosing an Enumeration Path

The following methods are organized by starting position. Select the branch that matches the current level of access instead of repeating every technique.

| **Starting point** | **Goal** | **Preferred approach** |
| --- | --- | --- |
| No credentials | Determine whether the domain exposes policy information anonymously | Test for SMB NULL sessions and LDAP anonymous bind access |
| No credentials, anonymous enumeration succeeds | Collect policy details and begin building a user list | Use `rpcclient`, `enum4linux`, `enum4linux-ng`, LDAP queries, or similar tools |
| No credentials, anonymous enumeration fails | Avoid blind spraying unless explicitly authorized | Request the policy from the client or proceed only under conservative rules of engagement |
| Valid domain user | Retrieve the policy using authenticated queries | Use `netexec`, `rpcclient`, `net accounts`, PowerView, SharpView, or similar tooling |

## Scenario 1: No Credentials

When no valid domain credentials are available, password policy enumeration is part of initial domain reconnaissance. The operator should answer two questions before considering any password spray:

- Can the password policy be obtained anonymously?
- Can valid usernames be identified within the authorized scope?

If anonymous enumeration is allowed by the environment, the password policy may be available through SMB NULL sessions or LDAP anonymous binds. If neither method works, operators should not assume that password spraying is safe. Instead, they should review the rules of engagement, request the password policy from the client when appropriate, or use a highly conservative approach that avoids account lockouts.

### Enumerating the Password Policy from Linux with SMB NULL Sessions

An SMB NULL session allows an unauthenticated connection to an SMB service. In some environments, this misconfiguration permits enumeration of domain information such as users, groups, computers, user account attributes, and the domain password policy. These misconfigurations are often associated with legacy systems or Domain Controllers that inherited older insecure configurations.

Tools such as `rpcclient`, `enum4linux`, `enum4linux-ng`, and `netexec` can be used to test whether anonymous SMB enumeration is possible.

#### Checking for NULL Session Access with rpcclient

```bash
rpcclient -U "" -N <target_IP>
```

After connecting, RPC commands such as `querydominfo` and `getdompwinfo` can be used to confirm access and retrieve policy information.

```text
rpcclient $> querydominfo
rpcclient $> getdompwinfo
```

#### Retrieving the Password Policy with enum4linux

`enum4linux` is a wrapper around several Samba tools, including `nmblookup`, `net`, `rpcclient`, and `smbclient`. It is commonly available on penetration testing distributions and can retrieve password policy information when anonymous RPC enumeration is allowed.

```bash
enum4linux -P <target_IP>
```

Common enumeration tools and ports include the following:

| **Tool** | **Ports** |
| --- | --- |
| `nmblookup` | 137/UDP |
| `nbtstat` | 137/UDP |
| `net` | 139/TCP, 135/TCP, TCP and UDP 135 and 49152-65535 |
| `rpcclient` | 135/TCP |
| `smbclient` | 445/TCP |

#### Retrieving the Password Policy with enum4linux-ng

`enum4linux-ng` is a Python rewrite of `enum4linux` that can export results to JSON and YAML for later processing.

```bash
enum4linux-ng -P <target_IP> -oA <file_name>
```

The `-P` option retrieves password policy information. The `-oA` option writes both JSON and YAML output files, which can be useful when the results need to be parsed or retained as assessment evidence.

```text
  -h, --help         show this help message and exit
  -A                 Do all simple enumeration including nmblookup (-U -G -S -P -O -N -I -L). This option is enabled if you don't provide any other option.
  -As                Do all simple short enumeration without NetBIOS names lookup (-U -G -S -P -O -I -L)
  -U                 Get users via RPC
  -G                 Get groups via RPC
  -Gm                Get groups with group members via RPC
  -S                 Get shares via RPC
  -C                 Get services via RPC
  -P                 Get password policy information via RPC
  -O                 Get OS information via RPC
  -L                 Get additional domain info via LDAP/LDAPS (for DCs only)
  -I                 Get printer information via RPC
  -R [BULK_SIZE]     Enumerate users via RID cycling. Optionally, specifies lookup request size.
  -N                 Do an NetBIOS names lookup (similar to nbtstat) and try to retrieve workgroup from output
  -w DOMAIN          Specify workgroup/domain manually (usually found automatically)
  -u USER            Specify username to use (default "")
  -p PW              Specify password to use (default "")
  -K TICKET_FILE     Try to authenticate with Kerberos, only useful in Active Directory environment (Note: DNS must be setup correctly for this option to work)
  -H NTHASH          Try to authenticate with hash
  --local-auth       Authenticate locally to target
  -d                 Get detailed information for users and groups, applies to -U, -G and -R
  -k USERS           User(s) that exists on remote system (default: administrator,guest,krbtgt,domain admins,root,bin,none). Used to get sid with "lookupsids"
  -r RANGES          RID ranges to enumerate (default: 500-550,1000-1050)
  -s SHARES_FILE     Brute force guessing for shares
  -t TIMEOUT         Sets connection timeout in seconds (default: 10s)
  -v                 Verbose, show full samba tools commands being run (net, rpcclient, etc.)
  --keep             Don't delete the Samba configuration file created during tool run after enumeration (useful with -v)
  -oJ OUT_JSON_FILE  Writes output to JSON file (extension is added automatically)
  -oY OUT_YAML_FILE  Writes output to YAML file (extension is added automatically)
  -oA OUT_FILE       Writes output to YAML and JSON file (extensions are added automatically)
```

### Checking NULL Session Access from Windows

Although this technique is more commonly performed from Linux-based attack hosts, a Windows system can also be used to test NULL session access.

```powershell
PS C:\WINDOWS\system32> net use \\<DC_HOSTNAME>\ipc$ "" /u:""
The command completed successfully.
```

The following examples show common authentication-related errors that may be observed while testing access.

#### Account Disabled

```text
PS C:\WINDOWS\system32> net use \\<DC_HOSTNAME>\ipc$ "" /u:guest
System error 1331 has occurred.

This user can't sign in because this account is currently disabled.
```

#### Incorrect Password

```text
PS C:\WINDOWS\system32> net use \\<DC_HOSTNAME>\ipc$ "password" /u:guest
System error 1326 has occurred.

The user name or password is incorrect.
```

#### Account Locked Out

```text
PS C:\WINDOWS\system32> net use \\<DC_HOSTNAME>\ipc$ "password" /u:guest
System error 1909 has occurred.

The referenced account is currently locked out and may not be logged on to.
```

The locked-out error demonstrates the outcome that must be avoided during an assessment. Password policy enumeration helps identify the lockout threshold and observation window so that authentication testing can be planned conservatively.

### Enumerating the Password Policy from Linux with LDAP Anonymous Bind

LDAP anonymous binds may allow unauthenticated users to query information from Active Directory, including users, groups, computers, attributes, and password policy information. This is a legacy or intentionally weakened configuration, and modern Active Directory environments typically restrict LDAP queries to authenticated users.

LDAP-specific tools such as `ldapsearch`, `windapsearch.py`, and `ad-ldapdomaindump.py` can be used when anonymous LDAP access is available. The following `ldapsearch` example queries the directory and filters for the password policy attributes.

```bash
ldapsearch -H ldap://<target_IP> -x -b "<BASE_DN>" -s sub "*" | grep -m 1 -B 10 pwdHistoryLength
```

Replace `<BASE_DN>` with the LDAP base distinguished name for the target Active Directory domain. For example, `example.local` is commonly represented as `DC=example,DC=local`, and `corp.example.com` is commonly represented as `DC=corp,DC=example,DC=com`.

Example output:

```text
forceLogoff: -9223372036854775808
lockoutDuration: -18000000000
lockOutObservationWindow: -18000000000
lockoutThreshold: 5
maxPwdAge: -9223372036854775808
minPwdAge: -864000000000
minPwdLength: 8
modifiedCountAtLastProm: 0
nextRid: 1002
pwdProperties: 1
pwdHistoryLength: 24
```

In this output, the minimum password length is `8`, the lockout threshold is `5`, and password complexity is enabled because `pwdProperties` is set to `1`.

## Scenario 2: Valid Domain Credentials

When a valid domain account is available, password policy enumeration becomes more reliable and should be performed before attempting to expand access through password spraying. This scenario may occur after obtaining one low-privileged account through phishing, credential reuse, an exposed password, a client-provided starting account, or another authorized access path.

In this position, the question changes from whether the domain leaks information anonymously to how the authentication policy should shape a safe and realistic spray plan.

When reviewing the policy, pay particular attention to the following values:

- **Minimum password length:** The shortest password users are allowed to set.
- **Password complexity:** Whether users must include a mix of character types. Complexity does not necessarily indicate strong passwords because predictable, minimum-compliant patterns are common.
- **Password history:** Whether users are prevented from reusing recent passwords.
- **Maximum password age:** Whether forced password rotation may influence seasonal or periodic password patterns.
- **Lockout threshold:** The number of failed attempts that can lock an account.
- **Lockout observation window:** The period during which failed attempts are counted.
- **Lockout duration:** The length of time accounts remain locked if the threshold is reached.

Fine-grained password policies may apply to specific users or groups and can override the default domain policy. The default domain policy is an important starting point, but it may not describe every account in the domain.

### Enumerating the Password Policy from Linux with Credentials

With valid domain credentials, the password policy can be obtained remotely using tools such as `netexec`.

```bash
nxc smb <target_IP> -u <username> -p <password> --pass-pol
```

This method is useful when operating from a Linux attack host with a valid domain account. It avoids the uncertainty of anonymous enumeration and provides the information needed to decide whether password spraying is appropriate under the rules of engagement.

### Enumerating the Password Policy from Windows with Credentials

If the operator can authenticate to the domain from a Windows host, built-in utilities such as `net.exe` can retrieve the password policy. Additional tooling such as PowerView, SharpView, NetExec for Windows, and SharpMapExec may also be used depending on the assessment constraints.

Built-in commands are useful when tool transfer is restricted, when EDR considerations limit custom tooling, or when the client has provided access to a Windows host.

```powershell
PS C:\WINDOWS\system32> net accounts

Force user logoff how long after time expires?: Never
Minimum password age (days): 1
Maximum password age (days): Unlimited
Minimum password length: 8
Length of password history maintained: 24
Lockout threshold: 5
Lockout duration (minutes): 30
Lockout observation window (minutes): 30
Computer role: SERVER

The command completed successfully.
```

The output indicates the following:

- Passwords do not expire because the maximum password age is set to `Unlimited`.
- The minimum password length is `8`, so minimum-compliant weak passwords may exist.
- The lockout threshold is `5` failed attempts.
- The lockout duration is `30` minutes.
- The lockout observation window is `30` minutes.

This policy may be favorable for password spraying from an attack-planning perspective because the eight-character minimum and enabled complexity still permit weak, predictable, minimum-compliant passwords. However, the lockout threshold requires conservative planning. Operators should stay well below the threshold, account for the observation window, include a safety buffer, and avoid locking out any accounts.

#### Using PowerView

PowerView can retrieve similar information in a different format and may also reveal additional policy details.

```powershell
PS C:\htb> import-module .\PowerView.ps1
PS C:\htb> Get-DomainPolicy

Unicode        : @{Unicode=yes}
SystemAccess   : @{MinimumPasswordAge=1;
MaximumPasswordAge=-1;
MinimumPasswordLength=8;
PasswordComplexity=1;
PasswordHistorySize=24;
LockoutBadCount=5;
ResetLockoutCount=30;
LockoutDuration=30;
RequireLogonToChangePassword=0;
ForceLogoffWhenHourExpire=0;
ClearTextPassword=0;
LSAAnonymousNameLookup=0}
KerberosPolicy : @{MaxTicketAge=10; MaxRenewAge=7; MaxServiceAge=600; MaxClockSkew=5; TicketValidateClient=1}
Version        : @{signature="$CHICAGO$"; Revision=1}
RegistryValues : @{MACHINE\System\CurrentControlSet\Control\Lsa\NoLMHash=System.Object[]}
Path           : \\EXAMPLE.LOCAL\sysvol\EXAMPLE.LOCAL\Policies\{31B2F340-016D-11D2-945F-00C04FB984F9}\MACHINE\Microsoft\Windows NT\SecEdit\GptTmpl.inf
GPOName        : {31B2F340-016D-11D2-945F-00C04FB984F9}
GPODisplayName : Default Domain Policy
```

In this example, PowerView returns the same core values as `net accounts` and shows that password complexity is enabled with `PasswordComplexity=1`.

## Analyzing the Password Policy

After retrieving the policy, review each setting and determine how it affects the proposed spray plan. For the example `EXAMPLE.LOCAL` domain, the following observations can be made:

- The minimum password length is `8`. This is common, although many organizations now enforce 10-14 character minimums. Longer minimums may reduce some password choices but do not eliminate password spraying as a vector.
- The account lockout threshold is `5`. Some environments use lower thresholds such as `3`, while others do not configure lockout thresholds at all.
- The lockout duration is `30` minutes. If an account is accidentally locked out in this example, it unlocks after the 30-minute window. The objective, however, is to avoid lockouts entirely.
- Accounts unlock automatically in this example. In some organizations, an administrator must manually unlock affected accounts, which can create significant operational disruption.
- Password complexity is enabled. A user must choose a password containing three of the following four categories: uppercase letters, lowercase letters, numbers, and special characters. Passwords such as `Password1` or `Welcome1` may satisfy this requirement but remain weak.

The default password policy for a newly created domain is shown below. Some organizations never modify these defaults.

| **Policy** | **Default Value** |
| --- | --- |
| Enforce password history | 24 days |
| Maximum password age | 42 days |
| Minimum password age | 1 day |
| Minimum password length | 7 |
| Password must meet complexity requirements | Enabled |
| Store passwords using reversible encryption | Disabled |
| Account lockout duration | Not set |
| Account lockout threshold | 0 |
| Reset account lockout counter after | Not set |

## Building a Target User List

A password spray requires a valid, in-scope user list. User enumeration may be performed from an unauthenticated position, with anonymous access, or with valid credentials, depending on what the environment allows.

Common user-list sources include:

- SMB NULL session enumeration against a Domain Controller.
- LDAP anonymous bind enumeration.
- Kerberos username validation using a tool such as `Kerbrute`.
- Authenticated domain enumeration using provided or obtained credentials.
- External username generation from public sources such as email addresses or professional networking profiles, when permitted by scope.

User enumeration should be handled with the same care as password policy enumeration. The operator should maintain accurate records, ensure users are in scope, and avoid unnecessary authentication noise.

### Activity Logging Requirements

Regardless of the enumeration method, keep a clear activity log. At minimum, record the following:

- Accounts targeted.
- Domain Controller or authentication endpoint used.
- Date of the activity.
- Time of the activity.
- Passwords attempted, if any.
- Tooling and command options used.
- Any observed errors, lockout warnings, or stop conditions.

Accurate notes prevent duplicate activity and allow the assessment team to respond quickly if the client observes suspicious authentication activity. If a lockout or alert occurs, the activity log can help distinguish authorized testing from unrelated or malicious activity.

## Scenario 3: Building a User List Without Credentials

When no credentials are available, the operator may still be able to build a user list if the environment allows anonymous enumeration. SMB NULL sessions and LDAP anonymous binds are the preferred internal checks because they can provide accurate domain user information without relying on external assumptions.

If anonymous enumeration is not possible, external sources such as harvested email addresses or generated username formats may be used when permitted. These lists are usually less complete and should be validated carefully before any password spray is considered.

### Pulling Users with SMB NULL Sessions

If SMB NULL sessions are allowed, tools such as `enum4linux`, `rpcclient`, and `netexec` can be used to retrieve domain users.

```bash
enum4linux -U <target_IP> | grep "user:" | cut -f2 -d"[" | cut -f1 -d"]"
```

After connecting anonymously with `rpcclient`, the `enumdomusers` command can be used to list domain users.

```bash
rpcclient -U "" -N <target_IP>
```

```text
rpcclient $> enumdomusers
```

NetExec can also enumerate users when anonymous access is permitted.

```bash
nxc smb <target_IP> --users
```

Depending on the environment and permissions, NetExec output may include account metadata such as bad password counts and last bad password timestamps. Accounts that are close to the lockout threshold should be excluded from spray activity. In environments with multiple Domain Controllers, bad password counters may be maintained separately on each Domain Controller. To obtain the most accurate view, query the Domain Controller holding the PDC Emulator FSMO role or account for values across multiple Domain Controllers where appropriate.

### Gathering Users with LDAP Anonymous Bind

When LDAP anonymous bind access is available, LDAP queries can be used to retrieve users. Tools such as `ldapsearch` and `windapsearch.py` are commonly used for this purpose.

```bash
ldapsearch -H ldap://<target_IP> -x -b "<BASE_DN>" -s sub "(&(objectClass=user))" | grep sAMAccountName: | cut -f2 -d" "
```

Tools such as `windapsearch.py` simplify this process while still relying on LDAP queries in the background. In the following example, a blank username is supplied and the `-U` flag requests users only.

```bash
./windapsearch.py --dc-ip <target_IP> -u "" -U
```

### Enumerating Users with Kerbrute

If SMB and LDAP anonymous enumeration are not available, Kerberos-based username enumeration may be used when permitted by the rules of engagement. `Kerbrute` validates usernames by observing Kerberos responses from the Key Distribution Center (KDC). If the KDC returns `PRINCIPAL UNKNOWN`, the username is invalid. If the KDC indicates that Kerberos pre-authentication is required, the username exists.

This username-enumeration phase does not authenticate as the user and should not increment bad password counters. However, switching from username enumeration to password spraying changes the risk profile: failed Kerberos pre-authentication during spraying can count toward failed login attempts and may cause account lockouts. The same conservative planning requirements therefore still apply.

The following example uses a username wordlist in `flast` format.

> [!important] 
> Username and password lists should be adapted to the country, language, naming conventions, and organization being assessed. A generic or United States-focused username list may be unsuitable for engagements in other regions.

```bash
kerbrute userenum -d <domain> --dc <target_IP> /opt/jsmith.txt
```

Kerberos username enumeration may generate event ID `4768` because a Kerberos authentication ticket request is sent to the Domain Controller. Where Kerberos event logging and SIEM detections are enabled, a large volume of these requests may be detected. Successful username enumeration findings can therefore support both exploitation paths and defensive recommendations.

If these methods do not produce a reliable user list, the operator may need to return to external information gathering, identify corporate email formats, or generate usernames from public employee information, provided this activity is permitted by scope.

## Scenario 4: Building a User List with Valid Credentials

With valid domain credentials, the operator can use authenticated queries to build a more accurate user list. This approach is generally more reliable than anonymous or externally generated lists and may provide additional account metadata useful for safe spray planning.

### Using NetExec with Valid Credentials

```bash
sudo nxc smb <target_IP> -u <username> -p <password> --users
```

Authenticated user enumeration should still be limited to in-scope accounts. Any accounts that appear disabled, locked, service-related, privileged, or close to the lockout threshold should be reviewed carefully before inclusion in a spray list.

## Final Preparation Before Password Spraying

After obtaining a user list and, ideally, the domain password policy, the operator should decide whether a password spray is appropriate and permitted. Before proceeding, confirm the following:

- Password spraying is explicitly allowed by the rules of engagement.
- The target users and authentication endpoints are in scope.
- The lockout threshold, observation window, and lockout duration are understood.
- The spray plan stays well below the lockout threshold and includes a safety buffer.
- Fine-grained password policies have been considered where possible.
- The candidate passwords meet the domain's minimum policy requirements.
- Activity logging, monitoring expectations, and stop conditions are clear.

If the password policy cannot be obtained, the operator should exercise extreme caution and consider requesting the policy from the client. The goal is to test password resilience without disrupting business operations.

> Locking out accounts is never a success condition. A safe assessment should avoid locking out any users.

## Password Spraying Execution

After completing the preparation steps, the assessment team should have a validated user list, an understanding of the applicable password policy, and clear authorization to proceed. Password spraying should be performed in a controlled manner, using only approved targets, approved authentication endpoints, and candidate passwords that align with the engagement plan.

The following sections demonstrate password spraying from Linux and Windows systems in an authorized assessment context. These examples should be performed cautiously, with appropriate delays, accurate activity logging, and immediate stop conditions if account lockouts, unexpected alerts, or client-defined limits are reached.

## Internal Password Spraying from a Linux Host

After the user list and password policy have been reviewed, password spraying can be performed from a Linux host using several tools. One option is `rpcclient`; however, its output does not always clearly indicate a successful authentication attempt. In this case, the response containing `Authority Name` can be used as an indicator of valid credentials, while unsuccessful attempts can be filtered from the output.

The following example demonstrates the general workflow for using `rpcclient` in an authorized assessment. Before running any spray activity, confirm that the selected password, user list, target host, timing, and stop conditions match the approved engagement plan.

#### Using a Bash one-liner for the Attack
```bash
for u in $(cat valid_users.txt);do rpcclient -U "$u%Welcome1" -c "getusername;quit" <target_IP> | grep Authority; done
```

Kerbrute provides another option for performing password spraying when Kerberos-based authentication testing is permitted by the rules of engagement.

#### Using Kerbrute for the Attack
```bash
kerbrute passwordspray -d <domain> --dc <target_ip> <user_list> <password_to_spray>
```

NetExec is another commonly used option for Linux-based password spraying in authorized assessments. It can accept a user list and test a single candidate password across those accounts. Because the output may include both successful and unsuccessful attempts, filtering can be used to focus on successful authentication results and reduce the chance of overlooking valid credentials in larger outputs.

#### Using NetExec & Filtering Logon Failures
```bash
nxc smb <target_IP> -u <user_list> -p <password> --continue-on-success | grep +
```

>[!info] continue-on-success flag
>By default nxc will exit after a successful login is found. Using the --continue-on-success flag will continue spraying even after a valid password is found. Useful for spraying a single password against a large user list. The --continue-on-success flag is incompatible with command execution.

If password spraying identifies one or more valid credential pairs, NetExec can be used to confirm authentication against a Domain Controller before documenting the result and determining the next approved assessment step.

#### Validating the Credentials with NetExec
```bash
nxc smb <target_IP> -u <username> -p <password>
```

## Assessing Local Administrator Credential Reuse

Local administrator password reuse is a common internal security weakness and should be assessed carefully when it is included in the rules of engagement. If an assessment team obtains the cleartext password or NTLM hash for a local administrator account, that credential may be valid on other systems if the organization uses shared local administrator passwords, cloned images, or inconsistent local account management practices.

This issue is especially important because local administrator access on multiple systems can increase the impact of a single compromised host. During an authorized assessment, any testing for local administrator credential reuse should be limited to approved systems, performed with minimal authentication attempts, and documented clearly. The goal is to determine whether local administrator passwords are unique per host or reused across the environment.

When reviewing this risk, consider whether the organization uses standardized local administrator accounts, shared workstation or server build processes, or manually managed local credentials. Similar naming conventions and password patterns may indicate weak operational practices, but any validation should remain within the approved scope and should avoid unnecessary authentication noise.

If only a password hash is available, the assessment team should treat it as sensitive credential material and handle it according to the engagement’s evidence-handling requirements. Any validation of hash-based authentication should be performed only against approved targets and with controls that prevent accidental domain authentication attempts or account lockouts.

Findings related to local administrator password reuse should be reported even if they are not required to complete the primary attack path. Recommended remediation typically includes deploying a managed local administrator password solution, enforcing unique local administrator passwords per host, limiting local administrator membership, and monitoring for local account authentication across multiple systems.

#### Local Admin Spraying with NetExec
```
nxc smb --local-auth <target_subnet>/24 -u administrator -H 88ad09182de639ccc6579eb0849751cf | grep +

SMB <host_IP> 445 EXAMPLE-MX01 [+] EXAMPLE-MX01\administrator 88ad09182de639ccc6579eb0849751cf (Pwn3d!) 
SMB <host_IP> 445 EXAMPLE-MS01 [+] EXAMPLE-MS01\administrator 88ad09182de639ccc6579eb0849751cf (Pwn3d!) 
SMB <host_IP> 445 EXAMPLE-WEB0 [+] EXAMPLE-WEB0\administrator 88ad09182de639ccc6579eb0849751cf (Pwn3d!)
```

The output indicates that the tested local administrator credential was valid on three systems within the approved target subnet. Each successful authentication should be documented, including the target host, account used, credential type, timestamp, and any follow-up actions authorized by the rules of engagement.

Testing for local administrator credential reuse can be noisy and may not be appropriate for engagements with strict stealth requirements. However, when it is in scope, it is a valuable control validation because reused local administrator passwords remain a common enterprise weakness. Even if this issue is not required to complete the primary attack path, it should be included as a finding when observed.

A common remediation is to deploy Microsoft LAPS or Windows LAPS so that local administrator passwords are unique per host, centrally managed, access-controlled, and rotated on a defined schedule. Organizations should also restrict local administrator group membership and monitor for local account authentication across multiple systems.

## Password Spraying from a Windows Host

When operating from a domain-joined Windows host, password spraying may be performed with tooling that can query Active Directory, generate a target user list, and account for the domain password policy. This approach is useful in authorized internal assessments where the operator has access to a Windows system, such as a client-provided workstation, an assessment virtual machine, or a domain-joined host obtained through an approved initial access path.

DomainPasswordSpray is one option for this workflow. When run from an authenticated domain context, it can enumerate domain users, retrieve password policy information, and help reduce lockout risk by excluding accounts that are close to the lockout threshold. If the operator is not authenticated to the domain, a prebuilt user list can be supplied instead.

For a domain-joined and authenticated Windows host, the tool can generate the user list automatically. The operator should provide only the approved candidate password, configure output logging, and confirm that the activity remains within the authorized scope and timing constraints.

#### Using DomainPasswordSpray.ps1
```
PS C:\WINDOWS\system32> Import-Module .\DomainPasswordSpray.ps1 
PS C:\WINDOWS\system32> Invoke-DomainPasswordSpray -Password <password> -OutFile <output_file> -ErrorAction SilentlyContinue
```

Kerbrute can also be used when Kerberos-based username enumeration or password spraying is permitted by the rules of engagement. If it is used in this section, the same controls apply: use only approved targets, respect the password policy, maintain activity logs, and stop immediately if lockout risk or client-defined limits are reached.

## Defensive Considerations

Password spraying risk should be addressed through a defense-in-depth strategy. No single control fully prevents password spraying, but layered controls can significantly reduce the likelihood of success, limit the impact of compromised credentials, and improve detection and response.

### Mitigations

| **Control** | **Description** |
| --- | --- |
| **Multi-factor authentication** | Multi-factor authentication reduces the likelihood that a valid password alone will result in account access. MFA should be enforced for externally accessible services, remote access portals, administrative interfaces, and high-risk applications. Organizations should also evaluate whether MFA prompts or login responses disclose that a username and password combination is valid. |
| **Access restrictions** | Applications should not allow access by every domain user unless there is a business requirement. Access should follow the principle of least privilege so that only users who require an application or service can authenticate to it. |
| **Reduced impact of credential compromise** | Privileged users should have separate accounts for administrative activity. Application-specific authorization, tiered administration, network segmentation, and limiting privileged sessions on workstations can reduce the impact of a successful password spray. |
| **Password hygiene** | Users should be encouraged or required to use strong passphrases that are difficult to guess. Organizations should consider password filters or banned-password lists to block common passwords, seasonal terms, company names, keyboard patterns, and other predictable values. |
| **Account lockout policy review** | Lockout settings should balance protection against password guessing with the risk of denial of service. Overly aggressive lockout thresholds may allow a careless or malicious actor to lock many accounts, while overly permissive settings may allow repeated guessing attempts. |
| **Monitoring and alerting** | Authentication logs should be monitored for repeated failures across many accounts, repeated attempts from a single source, unusual authentication patterns, and activity against externally exposed services. |

### Lockout Policy Considerations

Organizations should ensure that the domain account lockout policy does not create unnecessary denial-of-service risk. If the policy is very restrictive and requires manual administrative intervention to unlock accounts, even a small number of careless authentication attempts can create significant operational disruption.

A balanced policy should account for the organization’s risk tolerance, help desk capacity, monitoring maturity, and exposure of authentication services. Where possible, lockout events should be reviewed alongside source IP addresses, target applications, usernames, and timestamps to distinguish likely password spraying from ordinary user error.

### Detection

Password spraying often appears as a pattern of authentication failures spread across many accounts rather than many failures against a single account. Indicators may include multiple failed logons from the same source, authentication attempts against many valid or invalid usernames, account lockouts occurring close together in time, or repeated failures against externally exposed applications.

On Windows systems, failed logon activity may appear in Domain Controller security logs. Event ID `4625` can indicate failed account logon attempts, while Kerberos-related failures such as event ID `4771` may indicate failed Kerberos pre-authentication. Organizations should correlate these events over time and across accounts to identify patterns consistent with password spraying.

Detection logic should also account for service type and authentication path. Password spraying may target SMB, LDAP, Kerberos, VPN portals, webmail, remote access portals, or custom applications. Centralized logging, SIEM correlation rules, and alert thresholds should be tuned to identify broad authentication failure patterns while minimizing false positives.

### External Password Spraying

External password spraying targets internet-facing services that use enterprise credentials. This topic is separate from internal Active Directory spraying because external services often have different logging, throttling, MFA, conditional access, and lockout behavior.

Common externally exposed targets may include:

- Microsoft 365
- Outlook Web Access or Exchange services
- Skype for Business or legacy Lync services
- Remote Desktop Services portals
- Citrix portals
- Virtual desktop infrastructure portals
- VPN portals
- Custom web applications using enterprise authentication

Organizations should protect external authentication surfaces with MFA, conditional access policies, rate limiting, identity protection controls, geographic and device-based restrictions where appropriate, and centralized monitoring. External authentication logs should be reviewed for password spraying patterns, including repeated attempts across many users, attempts from anonymization services, unusual geographic sources, and attempts against disabled or non-existent accounts.
