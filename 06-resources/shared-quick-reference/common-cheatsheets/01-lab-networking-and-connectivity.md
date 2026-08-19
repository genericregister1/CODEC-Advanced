---
id: CHEAT-01
title: Lab Networking and Connectivity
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

# Lab Networking and Connectivity

## Core Isolation Model

Use one of these VirtualBox modes:

| Mode | Typical use | Host access | VM-to-VM | Internet |
|---|---|---:|---:|---:|
| Host-only Adapter | Isolated lab with host/Kali access | Yes | Yes | No |
| Internal Network | Fully enclosed VM segment | No, unless host has a VM/router | Yes | No |
| NAT | Temporary package download | Limited | Usually no direct peer access | Yes |
| Bridged Adapter | Production-like LAN exposure | Yes | Yes | Yes |

> [!danger]
> Deliberately vulnerable targets should not use Bridged Adapter. Remove temporary NAT before taking the final lab snapshot.

## Linux Interface and Route Checks

```bash
ip -brief link
ip -brief address
ip route
ip neigh
resolvectl status 2>/dev/null
cat /etc/resolv.conf
```

Show a specific interface:

```bash
ip address show <INTERFACE>
ip route show dev <INTERFACE>
```

Bring an interface up:

```bash
sudo ip link set <INTERFACE> up
```

Temporary address:

```bash
sudo ip address add <IP>/<PREFIX> dev <INTERFACE>
```

Remove a temporary address:

```bash
sudo ip address del <IP>/<PREFIX> dev <INTERFACE>
```

## Windows Interface and Route Checks

```powershell
Get-NetAdapter
Get-NetIPConfiguration
Get-NetIPAddress -AddressFamily IPv4
Get-NetRoute -AddressFamily IPv4
Get-DnsClientServerAddress -AddressFamily IPv4
Get-NetConnectionProfile
```

Command Prompt alternatives:

```cmd
ipconfig /all
route print
arp -a
```

Set a Private profile:

```powershell
Set-NetConnectionProfile \
  -InterfaceAlias '<INTERFACE_ALIAS>' \
  -NetworkCategory Private
```

Test a port:

```powershell
Test-NetConnection <TARGET> -Port <PORT>
```

## Static Addressing Checks

Confirm:

```text
Correct IP and prefix
No duplicate address
No unintended default gateway
Correct DNS for AD labs
No external DNS for no-DNS labs
Correct interface received the address
```

Linux duplicate/neighbor indicators:

```bash
arping -D -I <INTERFACE> <IP>
ip neigh show
```

## Connectivity Ladder

Test in this order:

```text
1. Local interface state
2. Local IP and subnet mask
3. Direct route to target subnet
4. ARP/neighbor resolution
5. ICMP reachability
6. TCP/UDP port reachability
7. Name resolution
8. Application authentication
9. Application-level operation
```

Examples:

```bash
ping -c 2 <TARGET_IP>
arping -c 2 -I <INTERFACE> <TARGET_IP>
nc -nv <TARGET_IP> <PORT>
nmap -n -Pn -p <PORTS> <TARGET_IP>
```

## Name Resolution

### Linux

```bash
getent hosts <NAME>
host <NAME> <DNS_SERVER>
nslookup <NAME> <DNS_SERVER>
dig @<DNS_SERVER> <NAME> A
```

Temporary `/etc/hosts` entry:

```text
<IP> <SHORT_NAME> <FQDN>
```

### Windows

```cmd
nslookup <NAME>
ping <NAME>
ipconfig /displaydns
```

Flush cache:

```cmd
ipconfig /flushdns
```

Hosts file:

```text
C:\Windows\System32\drivers\etc\hosts
```

## Active Directory DNS Requirements

For a domain-joined client:

```text
Preferred DNS must point to the domain DNS/DC
Public DNS should not be configured directly on the client
Time synchronization must support Kerberos
FQDN and NetBIOS names are not interchangeable in every tool
```

Useful SRV queries:

```bash
dig @<DC_IP> _ldap._tcp.dc._msdcs.<DOMAIN> SRV
dig @<DC_IP> _kerberos._tcp.<DOMAIN> SRV
```

Windows secure-channel validation:

```cmd
nltest /sc_verify:<DOMAIN>
```

## Firewall Diagnostics

Linux listeners and firewall:

```bash
sudo ss -lntup
sudo nft list ruleset
sudo iptables -S
sudo ufw status numbered
```

Windows listeners and firewall:

```powershell
Get-NetTCPConnection -State Listen
Get-NetUDPEndpoint
Get-NetFirewallProfile
Get-NetFirewallRule | Where-Object Enabled -eq 'True'
```

Differentiate:

```text
Connection refused → host reachable, port closed or application rejected
Timeout → filtering, routing, or silent drop
Authentication failed → service reachable, credentials/context wrong
Name not resolved → DNS/hosts issue, not necessarily service failure
```

## Packet Capture for Troubleshooting

```bash
sudo tcpdump -i <INTERFACE> -nn host <TARGET>
```

Port-specific:

```bash
sudo tcpdump -i <INTERFACE> -nn \
  host <TARGET> and port <PORT>
```

Save:

```bash
sudo tcpdump -i <INTERFACE> -nn \
  -w connectivity-test.pcap
```

## Quick Checklist

- [ ] Correct VirtualBox network type.
- [ ] Correct interface selected.
- [ ] Correct IP/prefix.
- [ ] No unintended gateway.
- [ ] Correct DNS strategy.
- [ ] Neighbor resolution works.
- [ ] Target port is reachable.
- [ ] Name resolves to the expected IP.
- [ ] Firewall and listener agree.
- [ ] Temporary NAT/bridged adapters are removed.
