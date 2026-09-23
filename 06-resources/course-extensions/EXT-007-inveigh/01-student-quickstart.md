---
id: EXT-007-STUDENT
title: EXT-007 Inveigh C# / InveighZero Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-09-23
tags: [course-extension, inveigh, windows, name-resolution, sensitive, student]
extension: EXT-007-inveigh
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: sensitive
student_execution_boundary: lab-only-or-cadre-approved
cadre_controlled_components: 
  - coercive-name-resolution-behavior
  - capture-material-handling
  - listener-mode-delivery
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-23
---

# EXT-007 — Inveigh C# / InveighZero

## How to Use This Extension

This is a sensitive extension. It is included so students understand the capability, risk, evidence implications, and stop-work boundaries. Run hands-on activity only in lab-only or explicitly cadre-approved scope.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Use only authorized workflow with instructor-approved or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** Inveigh C# / InveighZero  
**Manual focus:** Windows assessment of fallback name-resolution behavior, NTLM-related exposure, WPAD/proxy behavior, WebDAV/HTTP/SMB/LDAP listener validation, packet-sniffer-supported testing, evidence handling, and scoped authorized workflows  
**Expected operator platform:** Windows workstation or Windows server inside an authorized lab or engagement scope; limited cross-platform .NET execution may be possible, but Windows provides the fullest feature support  
**Related course extensions:** [[06-resources/course-extensions/EXT-006-windows-tooling/01-student-quickstart|EXT-006-windows-tooling]], [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]], [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]]

## Where this course extension fits

This course extension covers situations where the operator is working from a Windows workstation or Windows server instead of a Kali or Linux-based assessment system. In that scenario, Inveigh provides a practical way to assess Windows network behaviors directly from inside the environment, especially where local name resolution, WPAD, WebDAV, SMB, LDAP, HTTP, HTTPS, proxy authentication, or IPv6-related behavior may influence internal attack paths.

Inveigh should be treated as an assessment and validation tool. Its value is not only in whether authentication material can be observed, but in what the result says about the environment: whether clients fall back to legacy name-resolution mechanisms, whether NTLM is exposed in unexpected places, whether WebDAV or WPAD behavior is still present, whether SMB or LDAP controls are sufficient, and whether workstation-to-workstation authentication paths create unnecessary risk.

This course extension is best used after basic Windows orientation and before deeper AD graph analysis. It complements [[06-resources/course-extensions/EXT-009-ad-graph-and-powershell/01-student-quickstart|EXT-009-ad-graph-and-powershell]] by validating network and authentication exposure that may explain attack paths seen in BloodHound CE, and it complements [[06-resources/course-extensions/EXT-011-living-off-the-land-windows-native/01-student-quickstart|EXT-011-living-off-the-land-windows-native]] by showing how Windows-based assessment can continue even when Linux tooling is not available.


> [!warning] Authorized-use boundary
> Inveigh is a dual-use penetration-testing tool. Use it only in environments where you have explicit written authorization, a defined test window, and approved rules of engagement. Captured authentication material is sensitive test evidence and must be handled according to the engagement's data-handling rules. This course extension avoids credential cracking, evasion, persistence, covert collection, or instructions for use against systems you do not own or administer.

***

## Overview

Inveigh is a cross-platform .NET IPv4/IPv6 machine-in-the-middle tool intended for penetration testers. The C# version is the current primary implementation. It can observe and, when explicitly enabled in an authorized test, respond to name-resolution and authentication-related traffic through a combination of packet sniffing and protocol-specific listeners.

In practical Windows internal assessment work, Inveigh is usually used to evaluate exposure to legacy or fallback name-resolution behavior, weak NTLM-related controls, misconfigured proxy discovery, and insufficient signing or channel-binding controls.

This course extension treats Inveigh as an **assessment and validation tool**, not as a credential-abuse tool. Captured authentication material should be treated as sensitive test evidence and handled according to the engagement's data-handling rules.

***

## C# Inveigh vs. PowerShell Inveigh

The Inveigh repository contains both the legacy PowerShell version and the newer C# version.

| Version | Status | Notes |
|---|---:|---|
| PowerShell Inveigh | Legacy | Original implementation. The repository notes that version 1.506 is not expected to receive additional updates. |
| C# Inveigh / InveighZero | Current primary version | C# rebuild/port of much of the PowerShell functionality plus additional listeners and a newer interactive console. |

For a current Windows tooling course extension, treat **C# Inveigh** as the modern version and mention the PowerShell edition mainly for historical context or environments where PowerShell tooling is specifically being studied.

***

## Core concepts

### Spoofing

A spoofer answers selected network requests with attacker-controlled or test-controlled address information. Inveigh supports spoofing for several local-name-resolution and IPv6-related protocols. In an authorized assessment, spoofing should be tightly scoped using `ReplyTo*` and `Ignore*` parameters.

### Packet sniffer

The packet sniffer observes traffic without binding as many protocol-specific listener ports. On Windows, this can allow SMB-related NTLM challenge/response observation through the existing Windows SMB service. The tradeoff is that sniffing requires elevated privileges. The project notes that packet sniffing is Windows-only because raw socket behavior differs on Linux and macOS.

### Listener mode

Listeners bind to protocol ports such as HTTP, HTTPS, LDAP, SMB, or proxy-authentication ports. Listener mode is useful when packet sniffing is disabled or unavailable, but ports may already be in use on Windows systems. For example, TCP/445 is commonly used by Windows SMB, so an SMB listener can fail unless the local port is available.

### Inspect mode

`-Inspect Y` puts Inveigh into an observation-focused mode. Use this first when you want to verify what traffic exists before allowing any response behavior.

### Capture material

Inveigh can record NTLMv1, NTLMv2, and cleartext authentication material depending on enabled listeners, client behavior, and protocol settings. Treat any such material as highly sensitive. Store it only in the approved evidence location, mask it in reports unless explicitly authorized, and delete it according to the engagement retention policy.

***

## Supported protocols

The C# version documents support for the following assessment areas:

| Protocol / feature | Mode type | Typical assessment question |
|---|---|---|
| LLMNR | Sniffer or listener | Are hosts using fallback multicast name resolution? |
| DNS | Sniffer or listener | Are DNS requests being exposed or answerable in an unsafe way? |
| mDNS | Sniffer or listener | Are local multicast DNS requests visible or spoofable? |
| NBNS | Sniffer or listener | Is NetBIOS Name Service still in use? |
| DHCPv6 | Sniffer or listener | Are IPv6 DHCPv6 behaviors exploitable in the subnet? |
| ICMPv6 | Privileged raw socket | Are IPv6 router advertisement behaviors hardened? |
| HTTP | Listener | Are clients offering NTLM or basic authentication to HTTP endpoints? |
| HTTPS | Listener | Are clients offering authentication to HTTPS endpoints? |
| SMB | Sniffer or listener | Are SMB/NTLM captures possible and are signing controls sufficient? |
| LDAP | Listener | Are LDAP authentication/signing/channel-binding controls adequate? |
| WebDAV | Listener over HTTP/HTTPS | Are WebDAV authentication paths exposed? |
| Proxy Auth / WPAD | Listener | Are proxy discovery and proxy authentication behaviors hardened? |

***

## Requirements

### Operating system

- **Windows:** Fullest feature support, including the packet sniffer.
- **Linux/macOS:** C#/.NET builds can run, but the packet sniffer is disabled. Listener behavior depends on local permissions, port availability, and platform networking.

### Privileges

- Elevated privileges are required for packet-sniffing behavior and some low-level networking actions.
- Binding to privileged ports may require administrator/root-equivalent rights depending on platform.
- On Windows, TCP/445 is commonly already in use by the local SMB service.

### .NET version note

The README has older build text in places, while the release page for Inveigh v2.0.12 states that .NET 8 was replaced with .NET 10. For repeatable work, record the exact binary version and framework used in your test notes.

Recommended checks:

```powershell
## From the directory containing the binary
.\Inveigh.exe -?
```

```bash
## If using a DLL build
dotnet --list-runtimes
dotnet Inveigh.dll -?
```

***

## Getting and building Inveigh

### Option 1: Use a release build

1. Download the appropriate release asset from the official repository release page.
2. Verify the version, file origin, and hash according to your lab or engagement process.
3. Place the binary in a dedicated working folder so output files are easy to identify and remove.

Example folder layout:

```text
C:\Tools\Inveigh\
  Inveigh.exe
  output\
  notes\
```

### Option 2: Build from source

Use this when you need to review code, adjust compile-time defaults, or produce a platform-specific build.

```powershell
git clone https://github.com/Kevin-Robertson/Inveigh.git
cd Inveigh
```

Review the project file and source defaults before building:

```powershell
Get-Content .\Inveigh\Inveigh.csproj
Select-String -Path .\Inveigh\Program.cs -Pattern "begin parameters" -Context 0,80
```

Build with the installed SDK that matches the current project target:

```powershell
dotnet build .\Inveigh.sln -c Release
```

For self-contained builds, adapt the runtime identifier and framework to the version used by your local source tree:

```powershell
dotnet publish .\Inveigh\Inveigh.csproj -c Release -r win-x64 --self-contained true
```

> **Documentation note:** The README examples may lag behind current release framework targets. Prefer the current `.csproj`, release notes, and `-?` output from the binary you are actually using.

***

## Running Inveigh

### Show help

```powershell
.\Inveigh.exe -?
```

For DLL builds:

```powershell
dotnet Inveigh.dll -?
```

### First safe check: inspect mode

Use inspect mode before active testing. This helps verify traffic patterns without intentionally responding to requests.

```powershell
.\Inveigh.exe -Inspect Y -Console 5 -FileOutput N -RunTime 10
```

### Default startup behavior

The documented default startup commonly enables several IPv4/IPv6 assessment components, including DNS/LLMNR-related behavior, HTTP, WebDAV, LDAP, SMB, and file output, while other components such as DHCPv6, NBNS, mDNS, ICMPv6, HTTPS, and proxy capture may be disabled by default depending on version. Always verify the exact startup banner and `-?` output for the binary in use.

### Listener-only mode

Disable packet sniffing when you want to test listener behavior only or when the sniffer is unavailable.

```powershell
.\Inveigh.exe -Sniffer N
```

On Windows, if SMB listener startup fails because TCP/445 is already in use, either ignore the warning if SMB is not in scope or explicitly disable SMB:

```powershell
.\Inveigh.exe -Sniffer N -SMB N
```

### Limit runtime

```powershell
.\Inveigh.exe -RunTime 15
```

### Limit capture count

```powershell
.\Inveigh.exe -RunCount 5
```

### Write output to a dedicated directory

```powershell
mkdir .\output
.\Inveigh.exe -FileDirectory .\output -FilePrefix LabTest -RunTime 15
```

***

## Safe operating model

Use this model for authorized work:

1. **Define scope first.** Identify allowed subnets, domains, test accounts, test hosts, and time windows.
2. **Start with inspect mode.** Confirm traffic types before enabling response behavior.
3. **Constrain responses.** Use `ReplyToDomains`, `ReplyToIPs`, `ReplyToMACs`, and `ReplyToQueries` wherever possible.
4. **Exclude sensitive assets.** Use `IgnoreDomains`, `IgnoreIPs`, `IgnoreMACs`, and `IgnoreQueries` for domain controllers, production servers, executive workstations, medical/OT systems, or any out-of-scope hosts.
5. **Minimize collection.** Disable listeners and protocols that are not required for the test objective.
6. **Protect evidence.** Treat captured authentication material as sensitive secrets.
7. **Stop cleanly.** Use the interactive console `STOP` command or terminate the process, then validate that no test listeners remain.
8. **Remediate and retest.** Use findings to harden systems and rerun inspect-mode validation.

***

## Parameter syntax

General format:

```powershell
.\Inveigh.exe -Parameter Value -AnotherParameter Value
```

Rules:

- Enable/disable parameters use `Y` or `N`.
- Lists are comma-separated without spaces unless your shell quoting handles them properly.
- Most parameter names are case-insensitive.
- Exact available options can vary by build. Use `-?` on your binary.

Examples:

```powershell
.\Inveigh.exe -Inspect Y
.\Inveigh.exe -Console 5 -FileOutput Y -FileDirectory .\output
.\Inveigh.exe -ReplyToDomains lab.example -IgnoreIPs 10.10.10.10,10.10.10.11
```

***

## Parameter reference

The following reference consolidates documented README parameters and current source-level defaults where visible. Because the README and source have had some drift, treat this as an operational guide and confirm with `-?` before running an engagement.

### Control parameters

| Parameter | Value type | Purpose |
|---|---|---|
| `-Inspect` | `Y/N` | Observe/inspect traffic only. Use this as the safest first-run mode. |
| `-IPv4` | `Y/N` | Enable or disable IPv4 handling. |
| `-IPv6` | `Y/N` | Enable or disable IPv6 handling. |
| `-Sniffer` | `Y/N` | Enable or disable packet-sniffer mode. Documented in examples and source. |
| `-RunCount` | Integer | Stop after a defined number of NetNTLM captures. `0` or omitted generally means unlimited. |
| `-RunTime` | Minutes | Stop after the defined number of minutes. `0` or omitted generally means unlimited. |

### Output parameters

| Parameter | Value type | Purpose |
|---|---|---|
| `-Console` | `0`-`5` | Controls console verbosity. Higher values show more operational detail. |
| `-ConsoleLimit` | Integer | Limits queued console entries. |
| `-ConsoleStatus` | Minutes | Periodically prints capture/status summaries. |
| `-ConsoleUnique` | `Y/N` | Displays only unique user/system combinations at capture time. |
| `-FileDirectory` | Path | Directory for output files. Use a dedicated evidence folder. |
| `-FileOutput` | `Y/N` | Enables or disables real-time file output. |
| `-FilePrefix` | String | Prefix for output file names. |
| `-FileUnique` | `Y/N` | Writes only unique user/system combinations to capture files. |
| `-LogOutput` | `Y/N` | Enables log output. Verify default in your build. |

Console verbosity guidance:

| Level | Practical use |
|---:|---|
| `0` | No console output. Useful only when collecting files separately. |
| `1` | Capture/spoof events only. |
| `2` | Suppresses disabled and informational events. |
| `3` | Suppresses disabled and filtered events. |
| `4` | Suppresses disabled events. |
| `5` | Full detail. Best for lab learning and troubleshooting. |

### Scope and filtering parameters

Use these to keep testing inside written scope.

| Parameter | Value type | Purpose |
|---|---|---|
| `-ReplyToDomains` | Comma list | Only respond to requests associated with listed domains. |
| `-ReplyToIPs` | Comma list | Only respond to listed source IP addresses. |
| `-ReplyToMACs` | Comma list | Only respond to listed MAC addresses for DHCPv6-related behavior. |
| `-ReplyToQueries` | Comma list | Only respond to listed queried names. |
| `-IgnoreDomains` | Comma list | Do not respond to listed domains. |
| `-IgnoreIPs` | Comma list | Do not respond to listed source IP addresses. |
| `-IgnoreMACs` | Comma list | Do not respond to listed MAC addresses for DHCPv6-related behavior. |
| `-IgnoreQueries` | Comma list | Do not respond to listed queried names. |
| `-Local` | `Y/N` | Allows testing against the host running Inveigh. Keep disabled unless deliberately testing a lab host. |
| `-Repeat` | `Y/N` | Controls whether repeated responses continue after a capture from a system. Disable when minimizing collection. |

Recommended scoping pattern:

```powershell
.\Inveigh.exe -Inspect Y -ReplyToDomains lab.example -IgnoreIPs 10.10.10.5,10.10.10.6
```

### Spoofer parameters

| Parameter | Value type | Purpose |
|---|---|---|
| `-DHCPv6` | `Y/N` | Enables DHCPv6 assessment behavior. Disabled by default in common builds. |
| `-DHCPv6TTL` | Seconds | Lease lifetime or TTL value used in DHCPv6 responses. Verify default in your build. |
| `-DNS` | `Y/N` | Enables DNS assessment behavior. |
| `-DNSHost` | FQDN | Hostname used for DNS SOA/SRV style responses. |
| `-DNSSRV` | Comma list | SRV services to answer, commonly LDAP in lab examples. |
| `-DNSSuffix` | Domain suffix | DNS search suffix used with DHCPv6/ICMPv6-related behavior. |
| `-DNSTTL` | Seconds | TTL for DNS responses. |
| `-DNSTypes` | Comma list | DNS record types to handle, such as `A`, `AAAA`, `SOA`, `SRV`. |
| `-ICMPv6` | `Y/N` | Enables ICMPv6 router advertisement assessment behavior. |
| `-ICMPv6Interval` | Seconds | Interval for ICMPv6 router advertisement activity. |
| `-ICMPv6TTL` | Seconds | TTL value for ICMPv6-related behavior. |
| `-LLMNR` | `Y/N` | Enables LLMNR assessment behavior. |
| `-LLMNRTTL` | Seconds | TTL for LLMNR responses. |
| `-LLMNRTypes` | Comma list | LLMNR record types, such as `A` or `AAAA`. Documented in examples/source. |
| `-MAC` | MAC address | MAC address used for DHCPv6-related behavior. |
| `-mDNS` / `-MDNS` | `Y/N` | Enables mDNS assessment behavior. |
| `-MDNSQuestions` | Comma list | mDNS question types, such as `QU` and `QM`. |
| `-MDNSTTL` | Seconds | TTL for mDNS responses. |
| `-MDNSTypes` | Comma list | mDNS record types, such as `A`, `AAAA`, `ANY`. |
| `-MDNSUnicast` | `Y/N` | Controls unicast response behavior for compatible mDNS requests. |
| `-NBNS` | `Y/N` | Enables NBNS assessment behavior. |
| `-NBNSTTL` | Seconds | TTL for NBNS responses. |
| `-NBNSTypes` | Comma list | NBNS suffix/type values, such as `00`, `03`, `20`, `1B`. |
| `-SpooferIP` | IPv4 address | IPv4 address placed into spoofed responses. Auto-assigned when omitted. |
| `-SpooferIPv6` | IPv6 address | IPv6 address placed into spoofed responses. Auto-assigned when omitted. |

### Listener and capture parameters

| Parameter | Value type | Purpose |
|---|---|---|
| `-Cert` | Base64 certificate | TLS certificate material for HTTPS. Use engagement-approved certificates only. |
| `-CertPassword` | String/Base64 depending on build | Password for the TLS certificate material. Do not reuse production secrets. |
| `-Challenge` | 16-char hex | NetNTLM challenge for TCP listeners. Empty value generally means random per request. |
| `-HTTP` | `Y/N` | Enables HTTP listener. |
| `-HTTPAuth` | `Anonymous`, `Basic`, `NTLM` | Authentication mode for HTTP/HTTPS listener behavior. Prefer minimizing collection. |
| `-HTTPPorts` | Comma list | HTTP listener ports. Default commonly includes TCP/80. |
| `-HTTPBasicRealm` / `-HTTPRealm` | String | Realm shown for Basic authentication, depending on build naming. |
| `-HTTPResponse` | String | Default body served by HTTP/HTTPS/proxy responses. |
| `-HTTPS` | `Y/N` | Enables HTTPS listener. Startup defaults can differ from help text; verify. |
| `-HTTPSPorts` | Comma list | HTTPS listener ports. Default commonly includes TCP/443. |
| `-IgnoreAgents` | Comma list | HTTP user agents to ignore for WPAD/proxy-auth behavior. |
| `-LDAP` | `Y/N` | Enables LDAP listener. |
| `-LDAPPorts` | Comma list | LDAP listener ports. Default commonly includes TCP/389. |
| `-ListenerIP` | IPv4 address | IPv4 address listeners bind to. |
| `-ListenerIPv6` | IPv6 address | IPv6 address listeners bind to. |
| `-MachineAccount` | `Y/N` | Controls capture of machine-account NetNTLM material. Disable if not required. |
| `-Proxy` | `Y/N` | Enables proxy-authentication listener behavior. |
| `-ProxyAuth` | `Basic`, `NTLM` | Proxy authentication mode where supported by build. Verify with `-?`. |
| `-ProxyPort` | Port | Proxy listener port. Common default is TCP/8492. |
| `-SMB` | `Y/N` | Enables SMB sniffer/listener behavior. |
| `-SMBPorts` | Comma list | SMB listener ports. Default commonly includes TCP/445. |
| `-SnifferIP` | IPv4 address | IPv4 address used by sniffer-related responses. Auto-assigned when omitted. |
| `-SnifferIPv6` | IPv6 address | IPv6 address used by sniffer-related responses. Auto-assigned when omitted. |
| `-WebDAV` | `Y/N` | Enables WebDAV over HTTP/HTTPS listener behavior. |
| `-WebDAVAuth` | `Anonymous`, `Basic`, `NTLM` | WebDAV authentication mode. |
| `-WPADAuth` | `Anonymous`, `Basic`, `NTLM` | Authentication mode for `wpad.dat` requests. |
| `-WPADResponse` | String | Custom `wpad.dat` response content. Use only approved benign test content. |

***

## Interactive console

While Inveigh is running, press **Escape** to enter or exit the interactive console. Type `?` or `HELP` to view console help in the running build.

The prompt shows capture counters in this general format:

```text
C(unique:total) NTLMv1(unique:total) NTLMv2(unique:total)>
```

### Console commands

| Command | Purpose |
|---|---|
| `GET CONSOLE` | Show queued console output. |
| `GET DHCPv6Leases` | Show assigned DHCPv6 lease information. |
| `GET LOG` | Show log entries. Add a search string to filter. |
| `GET NTLMV1` | Show captured NTLMv1 entries. Add a search string to filter. |
| `GET NTLMV2` | Show captured NTLMv2 entries. Add a search string to filter. |
| `GET NTLMV1UNIQUE` | Show one NTLMv1 entry per user/system combination. |
| `GET NTLMV2UNIQUE` | Show one NTLMv2 entry per user/system combination. |
| `GET NTLMV1USERNAMES` | Show usernames and source details associated with NTLMv1 entries. |
| `GET NTLMV2USERNAMES` | Show usernames and source details associated with NTLMv2 entries. |
| `GET CLEARTEXT` | Show cleartext entries if any were collected. Handle as secrets. |
| `GET CLEARTEXTUNIQUE` | Show unique cleartext entries. Handle as secrets. |
| `GET REPLYTODOMAINS` | Show startup values for domain response scoping. |
| `GET REPLYTOIPS` | Show startup values for IP response scoping. |
| `GET REPLYTOMACS` | Show startup values for MAC response scoping. |
| `GET REPLYTOQUERIES` | Show startup values for query response scoping. |
| `GET IGNOREDOMAINS` | Show startup values for ignored domains. |
| `GET IGNOREIPS` | Show startup values for ignored IPs. |
| `GET IGNOREMACS` | Show startup values for ignored MACs. |
| `GET IGNOREQUERIES` | Show startup values for ignored queries. |
| `SET CONSOLE` | Change console verbosity while running. |
| `HISTORY` | Show console command history. |
| `RESUME` | Resume real-time console output. |
| `STOP` | Stop Inveigh cleanly. |

### Console data-handling rule

Do not paste raw captures, usernames, or cleartext material into tickets, chats, or reports unless your engagement policy explicitly allows it. Prefer summarized evidence such as host counts, protocol exposure, and representative masked examples.

***

## Common authorized workflows

### Workflow 1: Passive discovery / inspect-only baseline

Purpose: learn which relevant protocols are present without intentionally answering requests.

```powershell
mkdir .\output
.\Inveigh.exe -Inspect Y -Console 5 -FileOutput Y -FileDirectory .\output -FilePrefix InspectBaseline -RunTime 15
```

Recommended report output:

- Protocols observed
- Source subnets and host counts
- Whether LLMNR/NBNS/mDNS/DHCPv6/WPAD-like activity appears present
- No raw secrets unless explicitly approved

### Workflow 2: Strictly scoped lab validation

Purpose: validate a known lab domain or test subnet while reducing risk to production systems.

```powershell
.\Inveigh.exe -ReplyToDomains lab.example -IgnoreIPs 10.10.10.5,10.10.10.6 -RunTime 15 -FileDirectory .\output -FilePrefix LabScoped
```

Use `ReplyToQueries` for an even narrower query-name test:

```powershell
.\Inveigh.exe -ReplyToQueries wpad.lab.example,fileshare-lab -RunTime 10 -FileDirectory .\output
```

### Workflow 3: Listener-only behavior check

Purpose: avoid packet sniffer mode and focus on listener startup behavior.

```powershell
.\Inveigh.exe -Sniffer N -Console 5 -RunTime 10
```

If SMB listener fails on Windows due to TCP/445 being occupied:

```powershell
.\Inveigh.exe -Sniffer N -SMB N -Console 5 -RunTime 10
```

### Workflow 4: IPv6 exposure assessment in a lab

Purpose: validate whether IPv6-related controls are hardened in a controlled VLAN or lab subnet.

```powershell
.\Inveigh.exe -Inspect Y -IPv6 Y -IPv4 N -Console 5 -RunTime 10
```

Only after written approval for active IPv6 testing:

```powershell
.\Inveigh.exe -IPv6 Y -IPv4 N -DHCPv6 Y -ReplyToDomains lab.example -RunTime 10
```

### Workflow 5: HTTP/WebDAV/WPAD surface review

Purpose: check whether clients attempt to authenticate to HTTP/WebDAV/WPAD-like services in a test scope.

```powershell
.\Inveigh.exe -HTTP Y -WebDAV Y -WPADAuth NTLM -ReplyToDomains lab.example -RunTime 10 -FileDirectory .\output
```

For minimal observation before active testing:

```powershell
.\Inveigh.exe -Inspect Y -HTTP Y -WebDAV Y -Console 5 -RunTime 10
```

### Workflow 6: Output-only evidence collection

Purpose: collect a bounded dataset with clear file naming.

```powershell
$stamp = Get-Date -Format yyyyMMdd-HHmmss
mkdir ".\output-$stamp"
.\Inveigh.exe -RunTime 15 -Console 1 -FileOutput Y -FileDirectory ".\output-$stamp" -FilePrefix "ROE-approved-test"
```

***

## Output and evidence handling

### Output file location

By default, Inveigh may write files to the current working directory. Always set `-FileDirectory` during an engagement so evidence does not scatter across tool folders.

```powershell
.\Inveigh.exe -FileDirectory C:\Engagements\ACME\Evidence\Inveigh -FilePrefix ACME-Inveigh
```

### Evidence classification

Treat the following as sensitive:

- NTLMv1 or NTLMv2 challenge/response captures
- Cleartext credentials
- Usernames paired with hosts or IP addresses
- Machine-account authentication material
- Internal hostnames, domain names, and IP mappings

### Recommended report format

Prefer summary language:

```text
Observed LLMNR and NBNS fallback traffic from 14 Windows workstations in VLAN 20 during the approved test window. Inveigh confirmed that NTLMv2 authentication material could be solicited from in-scope lab workstations. Raw captures were stored in the approved encrypted evidence folder and were not included in the report body.
```

Avoid raw secret material in the report body unless explicitly required.

***

## Troubleshooting

### `Failed to start SMB listener on port 445`

Likely cause: Windows SMB service already owns TCP/445.

Options:

```powershell
.\Inveigh.exe -SMB N
```

or use sniffer mode when authorized and elevated:

```powershell
.\Inveigh.exe -Sniffer Y
```

### No captures appear

Check:

- Are you running in `-Inspect Y` mode?
- Is the test subnet generating LLMNR/NBNS/mDNS/WPAD/HTTP/SMB/LDAP traffic?
- Are local firewall rules blocking inbound listener ports?
- Are you on the correct network interface/VLAN?
- Are `ReplyTo*` filters too restrictive?
- Are `Ignore*` filters excluding expected test hosts?
- Are SMB signing, LDAP signing/channel binding, or other protections preventing the expected result?

### Listener starts but clients do not connect

Check:

- Name-resolution behavior may be hardened.
- DNS may be correctly resolving names before fallback protocols are used.
- Host firewall or network ACLs may block inbound test ports.
- Endpoint protection or browser/network configuration may block WPAD or WebDAV behavior.
- The target may not be in scope or may not be using the tested protocol.

### Linux/macOS sniffer unavailable

The project documents that packet sniffing is Windows-only. Use listener-focused tests where authorized and where ports can be bound.

### README and binary help disagree

Prefer this order:

1. The exact binary's `-?` output
2. The startup banner printed by the exact binary
3. The source tree used to compile it
4. Release notes for the version
5. README examples

Document any difference in your notes.

***

## Cleanup after testing

1. Stop Inveigh with `STOP` in the console or terminate the process.
2. Confirm the process is gone:

```powershell
Get-Process Inveigh -ErrorAction SilentlyContinue
```

3. Confirm no unexpected listeners remain:

```powershell
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalPort -in 80,443,389,445,8492 }
```

4. Move output files into the approved encrypted evidence location.
5. Securely delete temporary working copies if required by the rules of engagement.
6. Restore any lab firewall, route, proxy, or interface changes.
7. Notify stakeholders that the active test window has ended.

***

## Defensive hardening notes

Use Inveigh results to validate mitigations, not merely to demonstrate exposure.

### Name-resolution hardening

- Disable LLMNR where operationally possible.
- Disable NetBIOS over TCP/IP where legacy dependencies have been removed.
- Reduce or segment mDNS exposure where it is not required.
- Ensure DNS is reliable so clients do not fall back to multicast or broadcast resolution.

### SMB hardening

- Require SMB signing where feasible.
- Remove SMBv1.
- Restrict inbound and outbound SMB to required systems and ports.
- Monitor for unexpected SMB authentication to workstations.

### LDAP hardening

- Require LDAP signing.
- Enable and enforce LDAP channel binding where supported.
- Prefer LDAPS or SASL-protected LDAP flows where appropriate.
- Monitor domain-controller events for unsigned or simple binds.

### NTLM and authentication hardening

- Reduce NTLM usage where Kerberos or modern authentication is available.
- Audit NTLM use before blocking it.
- Consider Extended Protection for Authentication on supported services.
- Use tiered administration and avoid privileged logons to workstations.

### WPAD/proxy hardening

- Disable WPAD where not needed.
- Control proxy configuration centrally.
- Avoid automatic proxy discovery on untrusted or unmanaged networks.
- Monitor unexpected requests for `wpad` names.

### IPv6 hardening

- Do not disable IPv6 blindly in enterprise networks without testing dependencies.
- Use RA Guard, DHCPv6 Guard, and network segmentation where supported.
- Monitor for rogue router advertisements and unexpected DHCPv6 responses.

### Detection ideas

- Look for spikes in LLMNR/NBNS/mDNS responses from non-server hosts.
- Alert on workstations listening on unexpected HTTP, LDAP, SMB, or proxy ports.
- Monitor for authentication attempts to unusual internal hosts.
- Correlate endpoint firewall events, DNS fallback behavior, and NTLM audit events.

***

## Quick reference

### Safest first run

```powershell
.\Inveigh.exe -Inspect Y -Console 5 -FileOutput N -RunTime 10
```

### Help

```powershell
.\Inveigh.exe -?
```

### Dedicated output folder

```powershell
mkdir .\output
.\Inveigh.exe -FileDirectory .\output -FilePrefix TestRun
```

### Bounded runtime

```powershell
.\Inveigh.exe -RunTime 15
```

### Listener-only

```powershell
.\Inveigh.exe -Sniffer N
```

### Listener-only without SMB

```powershell
.\Inveigh.exe -Sniffer N -SMB N
```

### Narrow response scope

```powershell
.\Inveigh.exe -ReplyToDomains lab.example -ReplyToQueries wpad.lab.example -RunTime 10
```

### Interactive console

```text
ESC        enter/exit console
? or HELP  show console help
STOP       stop Inveigh
```

***

## Sources

- Inveigh official repository: https://github.com/Kevin-Robertson/Inveigh
- Inveigh README: https://raw.githubusercontent.com/Kevin-Robertson/Inveigh/master/README.md
- Inveigh releases: https://github.com/Kevin-Robertson/Inveigh/releases
- Inveigh current source defaults: https://raw.githubusercontent.com/Kevin-Robertson/Inveigh/master/Inveigh/Program.cs
- Inveigh license: https://raw.githubusercontent.com/Kevin-Robertson/Inveigh/master/LICENSE
