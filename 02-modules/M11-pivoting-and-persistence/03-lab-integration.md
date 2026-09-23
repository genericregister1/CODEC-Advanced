---
id: M11-LABS
title: M11 Lab Integration
type: lab-integration
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-09-22
tags: [lab-integration, lab-03, pivoting, ligolo-ng, proxychains, port-forwarding, persistence-awareness]
module: M11
labs: [LAB-03]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-09-22
---

# M11 Lab Integration

> [!danger] Instructor-only
> This file ties M11 to LAB-03 topology, validation, tooling, and final-state controls. Do not include it in student exports.

## Laboratories Used

| Lab                                                                        | Module objectives           | Student reference                                                               | Cadre reference                                                                                                                                                   |
| -------------------------------------------------------------------------- | --------------------------- | ------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| [[../../03-labs/LAB-03-play-ground/00-lab-overview\|LAB-03 — Play Ground]] | M11-LO-01 through M11-LO-06 | [[../../03-labs/LAB-03-play-ground/02-quick-reference\|LAB-03 Quick Reference]] | [[../../03-labs/LAB-03-play-ground/01-lab-guide\|LAB-03 Lab Guide]] and [[../../03-labs/LAB-03-play-ground/03-validation-checklist\|LAB-03 Validation Checklist]] |
|                                                                            |                             |                                                                                 |                                                                                                                                                                   |

## Required LAB-03 M11 State

M11 extends LAB-03 with an internal-only pivot target. The validated working topology is:

| System | Interface / role | Address |
|---|---|---:|
| Kali source system | LAB-03 network | `10.10.10.1/24` |
| `hermanos-dc` | LAB-03 network | `10.10.10.10/24` |
| `hermanos-dc` | M11 internal-only network | `172.16.0.13/24` |
| M11 Debian pivot target | M11 internal-only network | `172.16.0.1/24` |

Expected baseline before M11 pivoting:

```text
Kali can reach hermanos-dc.
hermanos-dc can reach the Debian target.
Kali cannot directly reach the Debian target.
```

Approved validation endpoint:

```text
http://172.16.0.1/health.txt
```

Expected success indicator:

```text
CODEC-M11-PIVOT-TARGET:OK
```

## Debian Web Target Requirement

The Debian M11 target must use:

```text
codec-m11-pivot-web-full-setup-v1.1.zip or later
```

The fixed web package is required because the earlier single-threaded target can hang or provide unreliable classroom behavior. The v1.1 package uses threaded HTTP handling, HTTP/1.0 / connection-close behavior, and avoids port 80 conflicts such as Apache.

Validate from `hermanos-dc` before class:

```powershell
curl.exe -v http://172.16.0.1/health.txt
```

Expected result includes:

```text
CODEC-M11-PIVOT-TARGET:OK
```

Validate from Kali before pivoting:

```bash
curl -m 5 -v http://172.16.0.1/health.txt
```

Expected result:

```text
Kali does not return the health page before the pivot.
```

## Tooling Requirements

### Kali

Required for core M11:

```text
ligolo-ng
ligolo-ng-common-binaries
evil-winrm
curl
```

Required for instructor quick demonstrations:

```text
proxychains4
chisel
approved Windows Chisel binary
```

### `hermanos-dc`

Required connectivity:

```text
10.10.10.10 can reach 10.10.10.1 on Ligolo and Chisel listener ports.
10.10.10.10 can reach 172.16.0.1:80.
```

Required for portproxy demonstration:

```text
IP Helper service supports netsh interface portproxy behavior.
Inbound Windows firewall rule can be created and removed for TCP/8081.
```

## Instructor Setup

### Ligolo-ng rehearsal

Rehearse the full Ligolo workflow from [[02-modules/M11-pivoting-and-persistence/01-instructor-guide|M11 Instructor Guide]] before delivery.

Minimum rehearsal evidence:

```text
ip route get 172.16.0.1 shows dev ligolo.
tunnel_list shows INTERFACE = ligolo and STATUS = Online.
curl http://172.16.0.1/health.txt returns CODEC-M11-PIVOT-TARGET:OK.
```

### Proxychains demonstration rehearsal

Rehearse or prepare captured output for:

```text
Chisel reverse SOCKS listener on 127.0.0.1:1080.
proxychains4 curl reaches http://172.16.0.1/health.txt.
```

Do not use Nmap through proxychains as proof. Curl is authoritative.

### Portproxy demonstration rehearsal

Rehearse or prepare captured output for:

```text
10.10.10.10:8081 forwards to 172.16.0.1:80.
curl http://10.10.10.10:8081/health.txt returns CODEC-M11-PIVOT-TARGET:OK.
```

Confirm cleanup removes both the portproxy rule and firewall rule.

### Persistence demonstration decision

Before delivery, choose one of these options:

| Option | Use when | Student handling |
|---|---|---|
| Theory only | Time is short or lab final-state uncertainty exists | Students explain persistence risk and stop |
| Instructor live demo | Lab is closing and instructor has the approved artifact | Students observe, validate indicators, record evidence |
| Student follow-along | Time permits and the approved artifact is hosted on shared Gitea | Students follow only the instructor-approved workflow; no script authoring or modification |
| Captured output | Live demo risk is too high | Students interpret provided sanitized evidence |

## Student Prerequisites

Students should arrive with:

- M10 evidence and stop condition complete;
- no active AD CS workflow continuing from M10;
- no stale tunnels or forwards from instructor testing;
- Kali on the LAB-03 network;
- note-taking structure ready for M11 evidence;
- understanding that LAB-03 closes after M11; and
- acceptance that persistence is observation-only unless explicitly authorized.

## Expected Evidence

### Ligolo-ng required evidence

| Evidence item | Required content |
|---|---|
| Date/time | Current classroom time |
| Source system | Kali source system |
| Pivot host | `hermanos-dc` |
| Internal target | M11 Debian target |
| Tunnel state | `tunnel_list` shows `INTERFACE = ligolo` and `STATUS = Online`, or instructor observation if console capture is unavailable |
| Route state | `ip route get 172.16.0.1` shows `dev ligolo` |
| Validation | Health page returns `CODEC-M11-PIVOT-TARGET:OK` |
| Interpretation | Route-based pivoted reachability only |
| Cleanup | Tunnel stopped and route/interface removed or lab-retirement note recorded |
| Stop note | No broad scanning, lateral movement, AD CS reuse, credential dumping, relay, or persistence expansion |

### Proxychains demonstration evidence

| Evidence item | Required content |
|---|---|
| SOCKS listener | `127.0.0.1:1080` listener observed |
| Proxychains config | Local lab config points to `127.0.0.1:1080` |
| Validation | `proxychains4 curl` returns `CODEC-M11-PIVOT-TARGET:OK` |
| Interpretation | Per-tool TCP proxying, not route-based pivoting |
| Cleanup | Chisel client/server stopped and artifact removed |

### Portproxy demonstration evidence

| Evidence item | Required content |
|---|---|
| Forward rule | `10.10.10.10:8081` forwards to `172.16.0.1:80` |
| Validation | `curl http://10.10.10.10:8081/health.txt` returns `CODEC-M11-PIVOT-TARGET:OK` |
| Interpretation | Single-service forward only |
| Cleanup | Portproxy and firewall rule removed |

### Persistence-awareness evidence

| Evidence item | Required content                                        |
|---|---|
| Demonstration type | Persistence awareness demonstration                     |
| Host | `hermanos-dc`                                           |
| Mechanism category | Script driven demo workflow                             |
| Indicator | User/group/task/registry marker observed as directed    |
| Interruption | Instructor removes the selected visible indicator       |
| Behavior | Indicator returns or scheduled behavior observed        |
| Boundary | No student script authoring, modification, or expansion |
| Final state | Artifact removed or LAB-03 retired                      |

## Reset and Troubleshooting

### Required cleanup after Ligolo-ng

On Kali:

```bash
sudo ip route del 172.16.0.1/32 dev ligolo 2>/dev/null || true
sudo ip link delete ligolo 2>/dev/null || true
```

On `hermanos-dc`:

```powershell
Remove-Item -Force C:\ProgramData\CODEC-M11\ligolo-agent.exe -ErrorAction SilentlyContinue
```

### Required cleanup after Chisel/proxychains

On `hermanos-dc`:

```powershell
Stop-Process -Name chisel -Force -ErrorAction SilentlyContinue
Remove-Item -Force C:\ProgramData\CODEC-M11\chisel.exe -ErrorAction SilentlyContinue
```

On Kali:

```bash
sudo pkill -f 'chisel server.*9001' 2>/dev/null || true
ss -ltnp | grep ':1080' || true
```

### Required cleanup after portproxy

On `hermanos-dc`:

```powershell
netsh interface portproxy delete v4tov4 listenaddress=10.10.10.10 listenport=8081
netsh advfirewall firewall delete rule name="CODEC-M11-Portproxy-8081"
netsh interface portproxy show all
netstat -ano | findstr :8081
```

### Required cleanup or retirement after persistence demonstration

Cleanup script:

```powershell
$scriptPath = "C:\programdata\CODEC-M11\creator.ps1"

try {
    # Remove existing registry entry
    Remove-ItemProperty -Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Run" -Name "CodecPersistence" -ErrorAction SilentlyContinue
    Write-Host "[+] Removed existing registry entry"
} catch {
    Write-Host "[-] No existing registry entry to remove or error occurred"
}

try {
    # Remove existing scheduled task
    Unregister-ScheduledTask -TaskName "CodecUserPersistence" -Confirm:$false -ErrorAction SilentlyContinue
    Write-Host "[+] Removed existing scheduled task"
} catch {
    Write-Host "[-] No existing scheduled task to remove or error occurred"
}
```

If cleanup is intentionally skipped because LAB-03 is retired immediately after M11, record that retirement decision in the cohort log.

## Alternative Activity

If live pivoting fails, use [[02-modules/M11-pivoting-and-persistence/assets/demonstrations/m11-fallback-output-map|M11 Fallback Output Map]]. The fallback must still make students interpret:

```text
approved source;
approved pivot host;
approved target;
route/proxy/forward evidence;
health page proof;
cleanup/final-state evidence;
stop condition.
```

Do not replace the pivot with broad scanning, unrelated enumeration, or additional post-exploitation activity.
