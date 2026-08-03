---
id: M03-REFS
title: M03 References
type: references
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-03
tags: [references, nmap, searchsploit, validation]
module: M03
---

# M03 References

## Repository Authorities

| Source | Use in M03 |
|---|---|
| [[../../00-course/course-objectives#CO-04 — Network Discovery, Scanning, and Enumeration\|CO-04]] | Objective, condition, standard, and proficiency |
| [[../../00-course/course-policies\|Course Policies]] | Authorization, restricted techniques, stop-work, evidence, and external-network boundaries |
| [[../../00-course/assessment-strategy\|Assessment Strategy]] | Formative observation and evidence handling |
| [[../../01-program/program-of-instruction\|Program of Instruction]] | `P1-M03-01` and `P1-M03-LAB` allocation |
| [[../../01-program/course-traceability-matrix\|Course Traceability Matrix]] | CO-04 implementation and evidence relationship |
| [[../M02-file-transfers/00-module-overview\|M02 — File Transfers]] | Source-system, path, output, integrity, evidence, and cleanup practices |
| [[../M04-exploitation-basics/00-module-overview\|M04 — Exploitation Basics]] | Required Kioptrix evidence handoff and ownership boundary |
| [[../../03-labs/LAB-02-scanning-enumeration-exploitation/01-lab-guide\|LAB-02 Guide]] | Topology, target build, services, snapshots, reset, and validation |
| [[../../03-labs/LAB-02-scanning-enumeration-exploitation/03-validation-checklist\|LAB-02 Validation]] | Delivery acceptance baseline |

## Primary Technical Sources

| Source | Version or date | Use in module | Validation note |
|---|---|---|---|
| Nmap Reference Guide — `https://nmap.org/book/man.html` | Current online reference, reviewed 2026-08-03 | Syntax, target specification, discovery, scan types, ports, service detection, NSE, timing, output | Delivered validation used Nmap 7.99; recheck before delivery |
| Nmap Host Discovery — `https://nmap.org/book/man-host-discovery.html` | Current online reference, reviewed 2026-08-03 | `-sn`, `-Pn`, local ARP behavior, probe selection | Confirms local Ethernet ARP discovery behavior |
| Nmap Port Scanning Overview — `https://nmap.org/book/port-scanning.html` | Current online reference, reviewed 2026-08-03 | Port states and default common-port behavior | Use scan-specific state language |
| Nmap Port Scanning Techniques — `https://nmap.org/book/man-port-scanning-techniques.html` | Current online reference, reviewed 2026-08-03 | SYN, connect, UDP, privilege behavior | Evasion-associated techniques remain excluded |
| Nmap Service and Version Detection — `https://nmap.org/book/man-version-detection.html` | Current online reference, reviewed 2026-08-03 | `-sV`, probe matching, encrypted services, ambiguity | Version detection is a fingerprinting result, not proof |
| Nmap NSE Usage — `https://nmap.org/book/nse-usage.html` | Current online reference, reviewed 2026-08-03 | Script selection and script/port relationship | Validate exact local scripts and categories |
| Nmap Output — `https://nmap.org/book/man-output.html` | Current online reference, reviewed 2026-08-03 | `-oA`, `--reason`, `--stats-every` | Preserve raw outputs before parsing |
| Nmap Timing and Performance — `https://nmap.org/book/man-performance.html` | Current online reference, reviewed 2026-08-03 | Accuracy/time trade-offs | Detailed tuning remains reference-only |
| Nmap Custom Scan Flags — `https://nmap.org/book/scan-methods-custom-scanflags.html` | Current online reference, reviewed 2026-08-03 | Instructor-only TCP/8080 demonstration | Exact LAB-02 behavior validated; not general student authority |
| SearchSploit documentation — `https://www.exploit-db.com/searchsploit/` and official PDF | Reviewed 2026-08-03 | Exact-term offline candidate research and XML awareness | Local database results vary by update state; record query and result date |
| curl command-line documentation — `https://curl.se/docs/manpage.html` | Current online reference, reviewed 2026-08-03 | HTTP response and header review | Use unauthenticated requests only in M03 |
| OpenSSL command documentation — `https://docs.openssl.org/` | Current online reference, reviewed 2026-08-03 | Optional TLS certificate/session inspection | Delivered target is intentionally legacy; do not modernize it |

## Validation Record

Technical validation performed on 2026-08-03 used:

```text
Nmap 7.99
Temporary validation source: 10.10.7.40/24
Target network: 10.10.7.0/24
Windows: 10.10.7.10
LinuxServices: 10.10.7.20
Kioptrix: 10.10.7.30
```

The temporary source validates target behavior but does not replace the bare-metal Kali classroom design.

Validated results include:

- discovery of the three targets;
- complete TCP scans completing in approximately 18–31 seconds on the validation system;
- Windows TCP and selected UDP baselines;
- LinuxServices service versions and HTTP behavior;
- normal SYN `filtered` and SYN+URG `open` results on TCP/8080; and
- Kioptrix Apache/mod_ssl/OpenSSL, RPC, SSH, and Samba exposure.

## Version-Sensitive Controls

Before each delivery, cadre must validate:

- Kali and Nmap version;
- exact NSE script availability and categories;
- Searchsploit database date and candidate titles;
- VirtualBox host-only interface behavior;
- Windows dynamic RPC ports and optional listeners;
- LinuxServices OpenSSH, vsftpd, Postfix, Gunicorn, and AuthLab state;
- Kioptrix ports and service fingerprints;
- TCP/8080 firewall behavior;
- complete-scan duration on student hardware; and
- prepared-output alignment with the final snapshots.

## Candidate-Research Control

M03 uses exact observed fingerprints to identify candidates. A candidate record must preserve:

- observed product/version or fingerprint;
- exact search terms;
- tool/database/date;
- candidate title and source path or identifier;
- target/platform/version assumptions;
- matching evidence;
- mismatches or unknowns;
- confidence and limitation; and
- explicit `not executed in M03` status.

Google or GitHub supplementation is allowed only through an instructor-approved research system or pre-staged sources. Do not connect LAB-02 targets to the Internet.

## NSE Allowlist Control

The normal M03 allowlist is limited to reviewed service-information scripts such as:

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

The instructor may remove a script when the delivered version behaves differently, requires credentials, creates excessive load, uses external services, or exceeds M03 scope. Category-wide `vuln`, `brute`, `dos`, `exploit`, `intrusive`, `fuzzer`, and `malware` execution is not approved for student use.

## Known Limitations

- The validated Nmap output identified `Samba smbd` but did not establish an exact Samba version.
- Searchsploit candidate output was not captured in the 2026-08-03 validation archive and must be validated before first delivery.
- Target clocks may differ from the source workstation; use source-side timestamps and record target time differences.
- Nmap OS detection is condition-dependent and may return broad or inaccurate guesses.
- UDP results may remain ambiguous.
- Windows dynamic RPC ports can change.
- Prepared output supports interpretation but does not prove independent execution.
