---
id: CHEAT-02
title: Nmap Scanning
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

# Nmap Scanning

## Workspace

```bash
mkdir -p scans
```

Prefer `-oA` to save normal, grepable, and XML output:

```bash
-oA scans/<DESCRIPTIVE_NAME>
```

## Host Discovery

Local Ethernet/ARP:

```bash
sudo nmap -n -PR -sn <SUBNET> -oA scans/arp-discovery
```

General discovery:

```bash
sudo nmap -n -sn <SUBNET> -oA scans/host-discovery
```

Skip discovery and assume up:

```bash
sudo nmap -n -Pn --top-ports 20 <SUBNET> \
  -oA scans/top20-assume-up
```

## TCP Scanning

Top ports:

```bash
sudo nmap -n -Pn -sS -sV -O \
  --top-ports 1000 \
  <TARGET> \
  -oA scans/<TARGET>-top1000
```

Full TCP:

```bash
sudo nmap -n -Pn -sS -p- \
  --min-rate 1000 \
  <TARGET> \
  -oA scans/<TARGET>-full-tcp
```

Detailed follow-up:

```bash
sudo nmap -n -Pn -sC -sV -O \
  -p <OPEN_PORTS> \
  <TARGET> \
  -oA scans/<TARGET>-detailed
```

TCP connect scan without raw-socket privileges:

```bash
nmap -n -Pn -sT -p <PORTS> <TARGET>
```

## UDP Scanning

Top UDP ports:

```bash
sudo nmap -n -Pn -sU --top-ports 50 \
  <TARGET> \
  -oA scans/<TARGET>-udp-top50
```

Selected ports:

```bash
sudo nmap -n -Pn -sU -sV \
  -p 53,67,68,69,123,137,138,161,500,1900,5353,5355 \
  <TARGET> \
  -oA scans/<TARGET>-udp-selected
```

Combined TCP/UDP:

```bash
sudo nmap -n -Pn -sS -sU -sV \
  -p T:<TCP_PORTS>,U:<UDP_PORTS> \
  <TARGET>
```

## Common Service Sets

Windows/AD:

```bash
sudo nmap -n -Pn -sV \
  -p 53,88,135,139,389,445,464,593,636,3268,3269,3389,5985,5986 \
  <TARGET>
```

Linux services:

```bash
sudo nmap -n -Pn -sV \
  -p 21,22,25,53,80,110,111,143,443,445,993,995,2049,3306,5432,8080,8443 \
  <TARGET>
```

## NSE Script Groups

SMB:

```bash
sudo nmap -n -Pn -p 139,445 \
  --script 'smb-os-discovery,smb-protocols,smb2-time,smb-enum-shares,smb-enum-users' \
  <TARGET>
```

RDP:

```bash
sudo nmap -n -Pn -p 3389 \
  --script 'rdp-enum-encryption,rdp-ntlm-info' \
  <TARGET>
```

HTTP:

```bash
sudo nmap -n -Pn -p 80,443,8080,8443 \
  --script 'http-title,http-headers,http-methods,http-enum,ssl-cert' \
  <TARGET>
```

FTP:

```bash
sudo nmap -n -Pn -p 21 \
  --script 'ftp-anon,ftp-syst,ftp-bounce' \
  <TARGET>
```

SSH:

```bash
sudo nmap -n -Pn -p 22 \
  --script 'ssh-hostkey,ssh2-enum-algos,ssh-auth-methods' \
  <TARGET>
```

SMTP:

```bash
sudo nmap -n -Pn -p 25,465,587 \
  --script 'smtp-commands,smtp-enum-users,smtp-open-relay' \
  <TARGET>
```

LDAP:

```bash
sudo nmap -n -Pn -p 389,636,3268,3269 \
  --script 'ldap-rootdse,ldap-search,ssl-cert' \
  <TARGET>
```

## TCP Flags and Firewall Behavior

Custom flags:

```bash
sudo nmap -n -Pn -sS --scanflags SYNURG \
  -p <PORT> <TARGET>
```

Other scan types:

```bash
sudo nmap -n -Pn -sA -p <PORTS> <TARGET>
sudo nmap -n -Pn -sF -p <PORTS> <TARGET>
sudo nmap -n -Pn -sN -p <PORTS> <TARGET>
sudo nmap -n -Pn -sX -p <PORTS> <TARGET>
```

Interpretation depends on the target OS and filtering behavior. Save packet captures when comparing results.

## Performance Controls

```text
-T3        conservative default
-T4        faster on reliable lab networks
--min-rate fixed minimum packet rate; can reduce accuracy
--max-retries limits retransmissions
--host-timeout caps per-host time
```

Example:

```bash
sudo nmap -n -Pn -sS -p- \
  --min-rate 1000 \
  --max-retries 2 \
  <TARGET>
```

## Port States

| State | Meaning |
|---|---|
| `open` | Application accepted the probe |
| `closed` | Host replied but no application accepted it |
| `filtered` | Filtering prevented reliable classification |
| `open|filtered` | Common UDP ambiguity |
| `unfiltered` | Reachable but open/closed not established |

## Parse Saved Results

Open-port lines:

```bash
grep '/open/' scans/<NAME>.nmap
```

Extract open TCP ports from grepable output:

```bash
grep 'Ports:' scans/<NAME>.gnmap |
  grep -oP '\d+/open/tcp' |
  cut -d/ -f1 |
  sort -n |
  paste -sd,
```

Searchsploit XML import:

```bash
searchsploit --nmap scans/<NAME>.xml
```

## Methodology

```text
1. Discover hosts.
2. Run a fast baseline.
3. Run a complete TCP scan.
4. Run selected UDP scans.
5. Re-scan open ports with versions and scripts.
6. Enumerate each protocol with native clients.
7. Compare unexpected or filtered behavior.
8. Save and hash evidence.
```

## Common Mistakes

- Omitting `-n` when no DNS is available.
- Declaring a host down because ICMP failed.
- Running only the top 1,000 ports.
- Treating `filtered` as `closed`.
- Using aggressive rates on fragile legacy targets.
- Reporting NSE output without manual verification.
- Failing to save XML and normal output.
