---
id: M03-STUDENT
title: M03 Student Notes
type: student-notes
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-26
tags: [scanning, enumeration, nmap, service-detection, evidence, troubleshooting]
module: M03
module_objectives: [M03-LO-01, M03-LO-02, M03-LO-03, M03-LO-04, M03-LO-05, M03-LO-06]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-26
---

# M03 Student Notes

## Module Purpose

Scanning and enumeration turn an authorized target scope into a verified record of reachable systems, exposed ports, service identities, versions, useful service details, and remaining uncertainty.

The goal is not to run the largest command or memorize every Nmap option. The goal is to select a method that answers a specific question, interpret the result accurately, preserve exact evidence, choose a justified next action, and stop before authentication attacks or exploitation.

> [!abstract] M03 operating model
> ```text
> Authorize
> → Confirm source path and target scope
> → Discover hosts
> → Discover ports
> → Identify services and versions
> → Perform focused enumeration
> → Research candidates
> → Record uncertainty
> → Hand off to M04 or stop
> ```

## Learning Objectives

By the end of M03, you should be able to:

- confirm the approved source, interface, route, target expression, objective, evidence location, and stop conditions;
- discover hosts and conduct selected, common-port, and complete TCP scanning;
- interpret host status, port state, reason, service, product, version, OS estimates, and script output;
- perform focused unauthenticated enumeration of approved Windows, Linux, and Kioptrix services;
- research and prioritize candidate vulnerabilities from exact observed fingerprints without executing code;
- troubleshoot a routine failure, preserve sufficient evidence, and produce an M04-ready handoff.

> [!warning] Reference-assisted performance
> You may use these notes and the LAB-02 quick reference. Readiness is based on safe decisions, accurate execution, interpretation, evidence, and boundaries—not memorizing every option.

# 1. Authorization and Operating Boundary

Before any scan, identify:

| Control | Question |
|---|---|
| Authorization | Who approved the activity and for what purpose? |
| Source system | Which approved workstation sends the traffic? |
| Source interface/address | Which interface reaches the isolated target network? |
| Target scope | Which exact IPs, CIDR ranges, ports, or protocols are assigned? |
| Method boundary | Which scan and enumeration families are approved? |
| Evidence location | Where will commands and output be saved? |
| Stop conditions | What result requires you to stop and notify an instructor? |
| Final state | What must remain unchanged when the activity ends? |

LAB-02 uses:

```text
Authorized network: 10.10.7.0/24
Expected targets:    10.10.7.10, 10.10.7.20, 10.10.7.30
Gateway:             none on the lab segment
DNS dependency:      none
Source:              bare-metal Kali workstation
Source address:      10.10.7.1/24 recommended
Interface name:      deployment-variable
```

Do not assume the interface is named `vboxnet0`, `vboxnet1`, or `eth1`. Identify the interface that actually owns the approved address and direct route.

> [!danger] Stop work immediately when
> - a route or gateway could send traffic outside the isolated network;
> - an address outside the assigned scope appears in a command;
> - an unexpected responsive system appears;
> - a target becomes unstable or repeatedly stops responding;
> - a script, custom flag, credential, or tool is outside the approved activity;
> - sensitive, real, or non-exercise data appears;
> - authentication or exploitation would be required to continue; or
> - you cannot explain the purpose and likely effect of the next command.

## Prepare an evidence workspace

```bash
export M03_ROOT="$HOME/CODEC-M03"
mkdir -p "$M03_ROOT"/{scans,notes,research,handoff}
cd "$M03_ROOT"
```

Record the source-side state:

```bash
date -Is | tee notes/source-state.txt
nmap --version | tee -a notes/source-state.txt
ip -brief address | tee -a notes/source-state.txt
ip route | tee -a notes/source-state.txt
ip neigh | tee -a notes/source-state.txt
```

What to verify:

- the approved host-only address is present;
- `10.10.7.0/24` has a direct route through the host-only interface;
- the lab segment has no unexpected default gateway;
- the evidence root is writable;
- the target list matches the instructor brief.

> [!question]- Why record the route before scanning?
> The route shows which interface and next hop will carry packets to the target. A correct target address is not sufficient if the workstation would send the traffic through the wrong interface or gateway.

# 2. Scanning and Enumeration Are Different Stages

Use this chain:

```text
Host discovery
→ Port discovery
→ Service identification
→ Version/fingerprint collection
→ Service-specific enumeration
→ Candidate research
→ M04 handoff
```

| Stage | Main question | Example evidence |
|---|---|---|
| Host discovery | Which assigned systems responded to discovery probes? | host status, latency, MAC/ARP result |
| Port discovery | Which TCP or UDP ports produced a state? | port, protocol, state, reason |
| Service identification | What service appears to be behind the port? | service name and probe response |
| Version detection | What product, implementation, or version was observed or estimated? | banner, product, version, extra info |
| Focused enumeration | What service-specific detail can be collected without crossing the boundary? | SMB dialect, HTTP title, certificate, SMTP commands |
| Candidate research | Which vulnerability records may apply to the exact fingerprint? | Searchsploit result and applicability comparison |
| Exploitation | Can a weakness be executed to obtain access? | **Owned by M04, not M03** |

> [!abstract] Observation, inference, and conclusion
> - **Observation:** what the command and target directly produced.
> - **Inference:** a reasoned explanation supported by observations.
> - **Conclusion:** a decision that should state confidence and limitations.
>
> Example:
> ```text
> Observation: 443/tcp open; Apache 1.3.20, mod_ssl 2.8.4, OpenSSL 0.9.6b.
> Inference: The legacy HTTPS stack justifies candidate research.
> Limitation: A matching search result does not prove vulnerability or exploitability.
> ```

# 3. Nmap Syntax and Target Expressions

General syntax:

```bash
nmap [scan type] [options] TARGET
```

Examples of target expressions:

```bash
nmap -n -sL 10.10.7.30
nmap -n -sL 10.10.7.10,10.10.7.20,10.10.7.30
nmap -n -sL 10.10.7.0/24
```

`-sL` lists the resolved target expression without performing a port scan. In LAB-02, `-n` disables name resolution because DNS is not required.

> [!tip] Sanity-check broad target expressions
> Before active scanning, verify that the target expression contains only the assigned addresses. Never use a wider range merely because it is easier to type.

## Common port expressions

```bash
-p 22
-p 22,80,443
-p 1-1024
--top-ports 20
-p-
```

| Expression | Meaning |
|---|---|
| `-p 22` | one port |
| `-p 22,80,443` | selected ports |
| `-p 1-1024` | inclusive range |
| `--top-ports 20` | twenty ports ranked by Nmap’s frequency data |
| `-p-` | all TCP ports `1–65535` for a TCP scan |

# 4. Host Discovery

Host discovery asks whether an assigned system responds to one or more discovery methods. It does not identify every open port and it does not prove that a non-responsive system is absent.

## Discover the local LAB-02 range

```bash
sudo nmap -n -sn 10.10.7.0/24 \
  -oA "$M03_ROOT/scans/lab02-host-discovery"
```

Command breakdown:

| Part | Meaning |
|---|---|
| `sudo` | permits raw-packet and local discovery behavior where required |
| `-n` | disables DNS resolution |
| `-sn` | performs host discovery without a port scan |
| `10.10.7.0/24` | assigned network range |
| `-oA ...` | saves normal, grepable, and XML output with one basename |

Representative output:

```text
Nmap scan report for 10.10.7.10
Host is up (... latency).
Nmap scan report for 10.10.7.20
Host is up (... latency).
Nmap scan report for 10.10.7.30
Host is up (... latency).
```

On a directly attached Ethernet network, ARP or neighbor discovery may establish that a host is present even when ICMP echo is filtered. Your own source system may also appear.

## Scan one assigned IP when discovery is inconclusive

```bash
sudo nmap -n -Pn -sS --reason -p 22,80,443 10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-selected-pn"
```

`-Pn` skips Nmap’s normal host-discovery decision and attempts the requested scan against the specified address.

> [!warning] `-Pn` does not mean “host proven up”
> It means “treat the specified address as eligible for the requested scan.” Large ranges with `-Pn` can be slow and can contact every address. Use it only against assigned targets for a justified reason.

## Discovery evidence checkpoint

Record:

- source interface and address;
- target expression;
- exact command;
- discovered assigned systems;
- unexpected systems;
- missing assigned systems;
- discovery limitation and follow-up.

# 5. Port States

Nmap reports states from the perspective of the selected scan method.

| State | Practical interpretation |
|---|---|
| `open` | A service accepted or responded to the selected probe. |
| `closed` | The host responded, but no service accepted the selected probe on that port. |
| `filtered` | Nmap could not reliably determine open or closed from the selected probes and responses. |
| `open|filtered` | Nmap could not distinguish an open service from filtering; common in UDP scanning. |
| `unfiltered` | The port is reachable by the specific ACK-style test, but open/closed was not determined. Reference only in M03. |
| `closed|filtered` | The selected method could not distinguish closed from filtered. Reference only in M03. |

Use `--reason` to preserve why Nmap selected the state:

```bash
sudo nmap -n -Pn -sS --reason -p 21,22,23 TARGET
```

Possible reason examples:

```text
syn-ack
reset
no-response
port-unreach
user-set
arp-response
```

> [!example] Interpret the result, not just the label
> ```text
> 22/tcp open ssh syn-ack
> ```
> Observation: the SYN scan received a SYN-ACK from TCP/22.
>
> ```text
> 23/tcp closed telnet reset
> ```
> Observation: the target responded with a reset; the host is reachable but no service accepted this TCP probe.
>
> ```text
> 8080/tcp filtered http-proxy no-response
> ```
> Observation: no decisive response was received for the normal SYN probe. Do not state that no service exists.

# 6. TCP Scan Selection

## Selected-port scan

Use when the approved question names specific services or ports:

```bash
sudo nmap -n -Pn -sS --reason \
  -p 22,80,139,443 \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-selected"
```

## Common/top-port scan

Use for rapid orientation:

```bash
sudo nmap -n -Pn -sS --reason --top-ports 100 \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-top100"
```

## Complete TCP scan

Use when the readiness standard requires full TCP coverage:

```bash
sudo nmap -n -Pn -sS -p- --reason --stats-every 10s \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-full-tcp"
```

Command breakdown:

| Part | Meaning |
|---|---|
| `-sS` | TCP SYN scan |
| `-p-` | scan TCP ports `1–65535` |
| `--reason` | report the response or reason supporting the state |
| `--stats-every 10s` | print progress every ten seconds |
| `-oA` | preserve three output formats |

> [!tip] Start complete scans early
> In the validated LAB-02 environment, full scans completed quickly, but student hardware can differ. Start them early, preserve progress, and continue focused work only when the scan results justify it.

## Why selected and complete scans both matter

A selected scan is efficient but can miss unexpected listeners. Complete scans in LAB-02 reveal examples such as Windows dynamic RPC ports and Kioptrix TCP/32768.

```text
Selected scan: answers the selected question
Complete scan: tests the complete TCP port range
Focused scan: asks for detail about discovered ports
```

# 7. TCP SYN and TCP Connect

## TCP SYN scan

```bash
sudo nmap -n -Pn -sS --reason -p 80 TARGET
```

A SYN scan sends raw TCP probes and normally requires elevated privilege on Linux.

## TCP connect scan

```bash
nmap -n -Pn -sT --reason -p 80 TARGET
```

A connect scan asks the operating system to establish a TCP connection. It is the normal fallback when raw-packet privilege is unavailable.

| SYN scan | Connect scan |
|---|---|
| Raw-packet method | Operating-system `connect()` method |
| Normally requires privilege | Can run without raw-packet privilege |
| Normal LAB-02 TCP method | Demonstrated fallback |
| Does not normally complete a full application connection | Completes a normal TCP connection when open |

> [!warning] Not a stealth lesson
> M03 uses these scans to explain privilege, packet behavior, and evidence. Do not select a scan for concealment or log avoidance.

# 8. Saving and Reviewing Output

## `-oA` output

```bash
sudo nmap ... -oA "$M03_ROOT/scans/example"
```

Creates:

```text
example.nmap   normal human-readable output
example.gnmap  grepable legacy output
example.xml    structured XML output
```

Review normal output:

```bash
less "$M03_ROOT/scans/example.nmap"
```

Find open ports:

```bash
grep '/open/' "$M03_ROOT/scans/example.gnmap"
```

Check the XML file is well formed:

```bash
python3 -c "import xml.etree.ElementTree as ET; ET.parse('scans/example.xml'); print('XML parse: OK')"
```

> [!note] Raw output before parsing
> Preserve the original `.nmap`, `.gnmap`, and `.xml` files before extracting values into tables. Parsed summaries should always remain traceable to the raw command output.

## Evidence filenames

Use the course naming convention where a formal evidence filename is required:

```text
DD-MM-YYYY_HH-mm_<SOURCE>_<TARGET>_<TOOL>_<PURPOSE>.<EXT>
```

Example:

```text
03-08-2026_14-25_KALI_KIOPTRIX_NMAP_FOCUSED-SERVICE-SCAN.nmap
```

# 9. Service and Version Detection

Once ports are known, focus version detection on those ports:

```bash
sudo nmap -n -Pn -sV --reason \
  -p 22,80,139,443 \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-services"
```

Nmap may report:

| Field | Meaning |
|---|---|
| `SERVICE` | service label inferred from port and probes |
| `PRODUCT` | identified product or implementation |
| `VERSION` | observed or matched version text |
| `EXTRAINFO` | distribution, protocol, hostname, or build detail |
| `CPE` | standardized platform/product identifier when available |
| `Service Info` | combined host/OS/device clues |

> [!warning] Fingerprints are not guaranteed truth
> Services can hide, alter, or omit banners. Signature matches can be incomplete. Record the exact output and confidence rather than silently converting a guess into fact.

## Operating-system detection

```bash
sudo nmap -n -Pn -sS -O --reason TARGET
```

OS detection compares network responses with fingerprints. It may return:

- one likely OS;
- a broad family;
- multiple guesses;
- a warning that conditions were not ideal;
- no reliable match.

Use language such as:

```text
Nmap estimated Linux based on the available fingerprint responses.
The result was broad and did not establish an exact distribution/version.
```

# 10. Nmap Scripting Engine

NSE scripts perform service-specific checks. Scripts can be safe, intrusive, credential-related, external, exploit-oriented, or otherwise outside M03.

## Review before execution

```bash
nmap --script-help banner
nmap --script-help http-title
nmap --script-help smb-protocols
```

Ask:

1. What exact script will run?
2. Which category is it in?
3. Which port/service does it target?
4. Does it require credentials?
5. Does it use an external service?
6. Could it create significant load or modify state?
7. What stop condition applies?

## Approved M03 service-information examples

```text
banner
ftp-syst
ssh-hostkey
smtp-commands
http-title
http-headers
http-server-header
ssl-cert
ssl-enum-ciphers
smb-os-discovery
smb-protocols
smb2-time
rdp-enum-encryption
rpcinfo
```

A focused example:

```bash
sudo nmap -n -Pn -sV -p 80,443 \
  --script 'http-title,http-headers,http-server-header,ssl-cert' \
  TARGET -oA scan-http-focused
```

> [!danger] Script categories are not blanket authorization
> Do not run category-wide `brute`, `dos`, `exploit`, `intrusive`, `fuzzer`, `malware`, or external-service scripts. Do not assume `default` or `vuln` is automatically appropriate. The instructor validates exact scripts against the delivered Nmap version.

## Vulnerability-assessment output

A vulnerability-oriented script or scanner may report a candidate. That output must still be checked against:

- exact product/version evidence;
- target platform and configuration;
- script behavior and detection method;
- false-positive and false-negative limits;
- local database or reference date;
- M03/M04 boundary.

The normal student path in M03 is exact fingerprinting plus Searchsploit research. Vulnerability-oriented NSE is an instructor-controlled demonstration only.

# 11. UDP Scanning

UDP does not use the TCP three-way handshake. A service may respond only to a valid application payload. No response can also result from filtering. UDP scanning is often slower and more ambiguous.

General selected UDP command:

```bash
sudo nmap -n -Pn -sU -sV --reason \
  -p 53,123,137,161 TARGET \
  -oA scan-selected-udp
```

LAB-02 instructor demonstration:

```bash
sudo nmap -n -Pn -sU -sV --reason \
  -p 137,138,1900,3702,5353,5355 \
  10.10.7.10 \
  -oA "$M03_ROOT/scans/windows-selected-udp"
```

Representative validated pattern:

```text
137/udp  open
138/udp  open|filtered
1900/udp open|filtered
3702/udp open|filtered
5353/udp open|filtered
5355/udp open|filtered
```

> [!question]- Does `open|filtered` mean the service is open?
> No. It means the selected probes did not distinguish an open service from filtering. A protocol-specific response, another approved probe, service-side evidence, or a documented limitation may be required.

# 12. Focused Enumeration Model

Use the same pattern for every service:

```text
What the scan established
→ Why follow-up is justified
→ Exact command or tool
→ Significant output
→ Observation
→ Interpretation
→ Limitation
→ Stop condition
→ Evidence
→ Downstream action
```

## Manual banner checks

### FTP

```bash
nc -nv TARGET 21
```

Record the banner and stop at the authentication prompt.

### SSH

```bash
nc -nv TARGET 22
```

Record the SSH protocol/product banner and close the connection.

### SMTP

```bash
nc -nv TARGET 25
```

Approved commands:

```text
EHLO codec.local
HELP
QUIT
```

Do not use `VRFY` or `EXPN`, enumerate users, test relay, or authenticate.

### HTTP

```bash
curl -i http://TARGET/
curl -I http://TARGET/
```

For the intentionally legacy Kioptrix HTTPS service:

```bash
curl -kI https://10.10.7.30/
```

Record:

- status code;
- redirect location;
- server header;
- title where available;
- authentication prompt;
- unusual headers;
- TLS/certificate limitations.

> [!warning] HTTP boundary
> Do not begin directory brute forcing, broad content discovery, subdomain/vhost enumeration, screenshots at scale, or web-application testing. Those activities belong to M13 and later approved workflows.

# 13. LAB-02 Target 1 — Windows 10

Target:

```text
10.10.7.10
```

## Focused command

```bash
sudo nmap -n -Pn -sV -O --reason \
  -p 135,139,445,3389,5985 \
  --script 'banner,smb-os-discovery,smb-protocols,smb2-time,rdp-enum-encryption,http-title' \
  10.10.7.10 \
  -oA "$M03_ROOT/scans/windows-focused"
```

What to identify:

| Service family | Typical evidence in this lab |
|---|---|
| RPC | TCP/135 and dynamic high ports |
| NetBIOS/SMB | TCP/139 and TCP/445 |
| RDP | TCP/3389 and security-layer information |
| WinRM/HTTPAPI | TCP/5985 |
| OS estimate | Windows family/build clues with confidence limits |

Validated SMB dialects include:

```text
2.0.2, 2.1, 3.0, 3.0.2, 3.1.1
```

Do not authenticate. Record the authentication boundary as a limitation and stopping point.

> [!example] Observation and interpretation
> Observation: TCP/445 is open and `smb-protocols` reports modern SMB 2/3 dialects.
>
> Interpretation: SMB is exposed and supports the reported dialects. This does not establish share access, credentials, misconfiguration, or vulnerability.

# 14. LAB-02 Target 2 — LinuxServices

Target:

```text
10.10.7.20
```

## Focused command

```bash
sudo nmap -n -Pn -sV --reason \
  -p 21,22,25,80,8080 \
  --script 'banner,ftp-syst,ssh-hostkey,smtp-commands,http-title,http-headers' \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-focused"
```

Validated baseline:

```text
21/tcp   open      vsftpd 3.0.5
22/tcp   open      OpenSSH 10.2p1 Ubuntu
25/tcp   open      Postfix
80/tcp   open      Gunicorn / AuthLab
8080/tcp filtered  under the normal SYN scan
```

## HTTP checks

```bash
curl -i http://10.10.7.20/
curl -i http://10.10.7.20/health
```

Validated behavior:

- `/` returns `302 FOUND` and redirects to `/login`;
- `/health` returns `200 OK`;
- `X-Lab-Target: AuthLab` is present;
- the server identifies as Gunicorn.

Record what these observations establish. Do not authenticate to AuthLab in M03.

# 15. Controlled TCP/8080 Demonstration

This is an instructor-led required demonstration. Students interpret the results; student execution is not required.

## Normal SYN scan

```bash
sudo nmap -n -Pn -sS --reason -p 8080 \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-8080-syn"
```

Expected:

```text
8080/tcp filtered
Reason: no-response
```

## Approved SYN+URG comparison

```bash
sudo nmap -n -Pn -sS --scanflags SYNURG --reason -p 8080 \
  10.10.7.20 \
  -oA "$M03_ROOT/scans/linuxservices-8080-synurg"
```

Expected:

```text
8080/tcp open
Reason: syn-ack
```

## Interpretation

```text
Normal SYN result:
The selected normal SYN probe did not receive a decisive response.

Approved comparison:
The SYN+URG probe received a SYN-ACK, showing that a service is listening
and that the firewall rule handles the packet patterns differently.
```

> [!danger] Narrow authorization
> This demonstration is a specific approved analysis of packet construction and firewall state in LAB-02. It does not authorize arbitrary custom flags, firewall bypass attempts, stealth, or concealment.

> [!question]- What was wrong with the first scan?
> Nothing was necessarily wrong with the command. It accurately reported the result of the selected probe. The error would be claiming that `filtered` proved no service existed.

# 16. LAB-02 Target 3 — Kioptrix

Target:

```text
10.10.7.30
```

Kioptrix is the independent M03 readiness target and the evidence source for M04.

## Complete TCP coverage

```bash
sudo nmap -n -Pn -sS -p- --reason --stats-every 10s \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-full-tcp"
```

Validated open ports:

```text
22, 80, 111, 139, 443, 32768
```

## Focused enumeration

```bash
sudo nmap -n -Pn -sV -O --reason \
  -p 22,80,111,139,443,32768 \
  --script 'banner,http-title,http-headers,http-server-header,ssl-cert,ssl-enum-ciphers,smb-os-discovery,smb-protocols,rpcinfo' \
  10.10.7.30 \
  -oA "$M03_ROOT/scans/kioptrix-focused"
```

Validated service evidence:

```text
22/tcp    OpenSSH 2.9p2
80/tcp    Apache 1.3.20
111/tcp   rpcbind v2
139/tcp   Samba smbd; exact version not established by validated Nmap output
443/tcp   Apache 1.3.20, mod_ssl 2.8.4, OpenSSL 0.9.6b
32768/tcp RPC status service
```

## HTTPS/TLS supporting checks

```bash
curl -I http://10.10.7.30/
curl -kI https://10.10.7.30/
openssl s_client -connect 10.10.7.30:443 -servername 10.10.7.30 </dev/null
```

Record certificate, protocol, cipher, server-header, and connection observations. The target is intentionally legacy; do not generalize `-k` or weak-protocol acceptance to other environments.

> [!warning] Samba version limitation
> The validated Nmap output identified `Samba smbd` but did not establish the exact Samba version. Record that limitation exactly. Do not copy an expected vulnerable version from a walkthrough, exploit module, or prior knowledge and present it as a scan result.

# 17. Candidate-Vulnerability Research

Candidate research asks: “Which records may apply to the observed fingerprint?” It does not ask you to execute them.

## SearchSploit workflow

```text
Observed fingerprint
→ normalize exact search terms
→ run Searchsploit query
→ inspect candidate title and local source
→ identify platform/version assumptions
→ compare with observations
→ record match, mismatch, and unknowns
→ prioritize for M04 revalidation
```

## Kioptrix Samba path

```bash
searchsploit --title "Samba 2.2"
searchsploit --title "trans2open"
```

## Kioptrix Apache/mod_ssl path

```bash
searchsploit --title "Apache mod_ssl 2.8.4"
searchsploit --title "OpenSSL 0.9.6b"
```

## Inspect a local candidate without execution

```bash
searchsploit -x '<SEARCHSPLOIT_PATH>'
```

`<SEARCHSPLOIT_PATH>` is replaced with the exact local path printed by your Searchsploit result. Record the path before opening it.

Review for:

- exploit title and identifier;
- affected product/version;
- target operating system or architecture;
- protocol/port assumptions;
- required configuration;
- compilation or dependency assumptions;
- warnings and high-risk behavior;
- source/provenance;
- mismatches with your target evidence.

> [!example] Candidate record language
> ```text
> Candidate: trans2open-related Samba record
> Matching evidence: TCP/139 exposes Samba smbd on the Kioptrix target.
> Missing evidence: the validated Nmap output did not establish the exact Samba version.
> Decision: prioritize for M04 revalidation; do not claim applicability as proven.
> M03 action: source review only; not executed.
> ```

## Supplementary research

Google or GitHub PoC research may supplement Searchsploit only through an instructor-approved separate research system or pre-staged records. LAB-02 targets remain isolated.

Record:

- exact search query;
- URL/repository and owner;
- commit/tag/date where available;
- observed target assumptions;
- why the source is relevant;
- what remains unverified.

# 18. Evidence and Reporting

Use copied text and raw output as the primary evidence. Screenshots are optional when visual context is necessary.

## Minimum evidence fields

- student or team;
- source system, interface, and address;
- date and source-side time;
- approved scope and target;
- scan objective;
- exact command;
- Nmap/tool version;
- scan type and protocol/port coverage;
- raw output filename;
- host and port state;
- service/product/version;
- significant script/banner output;
- observation;
- interpretation;
- limitation or uncertainty;
- failed attempt and corrective action where material;
- material assistance;
- candidate source and rationale;
- M04 handoff decision;
- final state.

## Evidence table example

| Field | Example |
|---|---|
| Source | Kali, approved host-only interface, `10.10.7.1/24` |
| Scope | `10.10.7.30`; TCP `1–65535` |
| Objective | Identify complete TCP exposure before focused enumeration |
| Command | exact copied command |
| Raw output | `scans/kioptrix-full-tcp.nmap/.gnmap/.xml` |
| Observation | TCP/22, 80, 111, 139, 443, 32768 open |
| Interpretation | SSH, web/TLS, RPC, and Samba service families justify focused enumeration |
| Limitation | open ports do not prove versions or vulnerabilities |
| Assistance | none / exact instructor assistance |
| Final state | scan complete; no target change; no exploit execution |

> [!tip] Preserve source-side time
> Target clocks and service timestamps may be inaccurate or use another timezone. Record the source workstation time and note target-clock differences when material.

# 19. Troubleshooting

Use one sequence and change one variable at a time:

```text
Authorization
→ Scope expression
→ Source interface/address
→ Route/local network
→ Target identity
→ Target availability
→ Discovery assumption
→ Scan type
→ Privilege
→ Syntax
→ Protocol and port
→ Filter or service state
→ Timing and retries
→ Output interpretation
→ Evidence path
→ Final state
```

## Failure: no targets discovered

Check:

```bash
ip -brief address
ip route
ip neigh
```

Then verify:

- correct host-only interface;
- target VMs are powered on;
- adapters are attached to the correct host-only network;
- target IPs match the assignment;
- no unexpected gateway;
- one justified focused `-Pn` test against an assigned IP.

## Failure: SYN/OS/UDP scan reports privilege error

The scan needs raw-packet privileges. Use the approved `sudo` command. For basic TCP port checks, a connect scan may be used as the demonstrated fallback:

```bash
nmap -n -Pn -sT --reason -p PORT TARGET
```

Do not weaken system security controls.

## Failure: expected service absent

1. Verify the target IP.
2. Review complete TCP output.
3. Confirm TCP versus UDP.
4. Confirm the selected port list.
5. Compare state and `--reason`.
6. Notify cadre to check target service/snapshot state.
7. Preserve the mismatch.

## Failure: scan results disagree

Record both:

- exact commands;
- scan types;
- timing;
- privilege;
- target state;
- reasons;
- likely explanations;
- which follow-up would reduce uncertainty.

Do not delete the result that does not match your expectation.

## Failure: Searchsploit result is broad or empty

- search the product and version family separately;
- search the candidate name separately;
- remove unnecessary words;
- record the database/date;
- inspect candidate assumptions;
- use approved supplementary sources;
- record “no reliable candidate identified” when that is the honest result.

# 20. Common Errors

| Error | Better practice |
|---|---|
| Scanning before route verification | Prove source path and scope first |
| Treating the source workstation as a target | Reconcile discovery with the assigned target list |
| Treating `-Pn` as host discovery | State that discovery was skipped |
| Running only default ports | Use selected, common, and complete coverage for different questions |
| Claiming every no-response result is a firewall | Record the state reason and uncertainty |
| Treating a port-associated label as a verified service | Use focused probes and banners |
| Treating an OS guess as fact | Record Nmap’s estimate and confidence limits |
| Running broad NSE categories | Review exact scripts and target ports |
| Using credentials in M03 | Stop at the authentication boundary |
| Treating Searchsploit as proof | Compare candidate assumptions with exact evidence |
| Capturing screenshots only | Save `-oA` output and copied text |
| Hiding failed attempts | Record material failure and corrective action |
| Experimenting with arbitrary flags | Use only the approved instructor-led TCP/8080 demonstration |

# 21. Optional Expansion

Optional work does not contribute to normal readiness. Complete required evidence first.

## Packet trace

```bash
sudo nmap -n -Pn -sS --packet-trace --reason \
  -p OPEN_PORT,CLOSED_PORT TARGET
```

Use only instructor-assigned ports and targets. Identify sent flags, received flags, ICMP errors, and timing.

## Student-side packet capture

The instructor resolves the host-only interface name:

```bash
sudo tcpdump -ni INTERFACE host TARGET and tcp
```

Placeholder control:

| Placeholder | Replacement | Authority | Owner | Resolution point |
|---|---|---|---|---|
| `INTERFACE` | Actual approved host-only interface | `ip -brief address` and `ip route` | Student with instructor confirmation | Before capture |
| `TARGET` | Assigned LAB-02 target | Instructor scope brief | Student | Before capture |

## Output comparison

Compare normal output from two approved scans:

```bash
diff -u scans/scan-one.nmap scans/scan-two.nmap
```

Record whether differences result from coverage, scan type, timing, service state, or ambiguity.

## XML-assisted Searchsploit awareness

Searchsploit installations may support Nmap XML workflows. Validate the local version and syntax before use. The required core remains direct exact-term research because it makes the search reasoning visible.

## Additional manual TLS review

```bash
openssl s_client -connect TARGET:443 -servername TARGET </dev/null
```

Record certificate subject/issuer, dates, protocol, cipher, and verification limitations. Do not change target TLS settings.

# 22. M04 Handoff

The M04 handoff is not a list of “likely exploits.” It is a traceable record of target evidence, candidate research, uncertainty, and priorities.

## Required Kioptrix summary

```text
Target: 10.10.7.30
Complete TCP evidence: attached/referenced
Samba exposure: exact port and output
Samba exact-version status: not established by validated Nmap output
Apache/mod_ssl/OpenSSL evidence: exact output
Candidate research: query, title/path/source, assumptions
Applicability: matching evidence, mismatch, unknowns
Priority: approved M04 Samba path and manual mod_ssl path
Boundary: no exploit executed in M03
Final state: target responsive and unchanged
```

> [!success] Ready for M04 when you can
> - operate only within the approved source and scope;
> - discover assigned systems;
> - run selected and complete TCP scans;
> - explain open, closed, filtered, and `open|filtered` results;
> - perform focused unauthenticated enumeration;
> - preserve exact output and uncertainty;
> - research both approved Kioptrix candidates;
> - troubleshoot one routine failure;
> - produce an accepted handoff; and
> - stop before exploitation.

# Summary

```text
A scan answers only the question its method and scope asked.
An enumeration result is an observation with confidence and limits.
A candidate is a research lead, not proof.
Evidence must preserve exact commands, output, reasoning, and uncertainty.
M03 ends at the M04 handoff—not at access.
```

# Self-Check

1. What must be confirmed before the first scan?
2. How do host discovery, port discovery, service detection, and enumeration differ?
3. What does `-Pn` change?
4. Why can the source system appear in local discovery?
5. What does `-p-` mean for a TCP scan?
6. Why are selected and complete scans both useful?
7. What is the difference between `-sS` and `-sT`?
8. What does `filtered` establish, and what does it not establish?
9. Why is `open|filtered` common in UDP results?
10. Why can service/version and OS output be wrong or incomplete?
11. What must be checked before running an NSE script?
12. Where is the M03 authentication boundary?
13. What did the TCP/8080 comparison demonstrate?
14. Why must the Kioptrix Samba version limitation be retained?
15. What does a Searchsploit result establish?
16. Which fields make an evidence record traceable?
17. What is the correct troubleshooting order?
18. What must the M04 handoff contain?
19. Which activities are explicitly excluded from M03?
20. What final-state checks are required?
