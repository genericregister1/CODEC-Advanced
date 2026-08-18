---
id: LAB-03-M11-PIVOT-SCRIPTS-README
title: LAB-03 M11 Pivot Scripts
type: lab-script-readme
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-12
tags: [lab-03, m11, pivot, scripts]
lab: LAB-03
modules: [M11]
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-17
---

# LAB-03 M11 Pivot Scripts

This folder is reserved for the M11 pivot target setup helper.

The script package is represented by:

```text
install.sh
uninstall.sh
app
	health.txt
	index.html
	server.py
systemd
	codec-m11-pivot-web.service.template
```

Current baseline expectation:

| Item | Value |
|---|---|
| Target OS | Debian Linux VM with desktop environment |
| Network | Internal network `lab03` |
| Target address | `172.16.0.1/24` |
| DC internal address | `172.16.0.13/24` on `hermanos-dc` |
| Health endpoint | `http://172.16.0.1/health.txt` |
| Expected response | `CODEC-M11-PIVOT-TARGET:OK` |

# CODEC Advanced M11 Pivot Target Full Setup

This package prepares the `M11-Pivoting-Only` Debian VM for `LAB-03-play-ground`.

It performs the full target-side setup:

- assigns the approved static internal-only IP address;
- writes persistent Debian network configuration;
- deploys a tiny threaded static web page;
- stops and disables common conflicting web services on this dedicated lab VM;
- installs and starts a hardened systemd service;
- provides local validation and rollback commands.

Intended topology:

```text
Student source system
    |
    | existing LAB-03 reachable path
    v
hermanos-dc
    |
    | M11 internal-only VirtualBox network
    v
M11-Pivoting-Only Debian target
```

Default target address:

```text
172.16.0.1/24
```

Default web listener:

```text
http://172.16.0.1:80/
```

The page is meant to be visible from the student source system only after the approved M11 pivot path is established through `hermanos-dc`.

## VirtualBox preparation

Before running the installer, attach the Debian VM to the M11 internal-only VirtualBox network.

Recommended VirtualBox internal network name:

```text
LAB03-M11-PIVOT-NET
```

Recommended addressing:

| VM | Interface purpose | Address |
|---|---|---|
| `hermanos-dc` | M11 internal-only NIC | `172.16.0.13/24` |
| `M11-Pivoting-Only` Debian | M11 internal-only NIC | `172.16.0.1/24` |

The Debian VM should not be attached to NAT, bridged, host-only, or the main LAB-03 student network after setup is complete, unless you temporarily need another adapter for package installation or administration.

## Install

Run on the Debian VM:

```bash
sudo bash install.sh
```

The installer auto-detects the internal-only interface when there is a single clear non-default interface.

If detection is ambiguous, specify the interface explicitly:

```bash
sudo CODEC_M11_INTERFACE=enp0s8 bash install.sh
```

Common overrides:

```bash
sudo CODEC_M11_STATIC_IP=172.16.0.50 CODEC_M11_PREFIX=24 bash install.sh
sudo CODEC_M11_PORT=8080 bash install.sh
sudo CODEC_M11_NETWORK_BACKEND=systemd-networkd bash install.sh
```

Supported network backends:

```text
auto
networkmanager
ifupdown
systemd-networkd
runtime-only
```

Default backend selection is automatic:

1. active NetworkManager, if present;
2. ifupdown, if present;
3. systemd-networkd fallback.

The installer intentionally configures no default gateway and no DNS for the M11 internal-only interface.

By default, the installer stops any existing `codec-m11-pivot-web.service`, then stops and disables common web servers that conflict with TCP port 80 on this dedicated pivot target VM, including `apache2`, `nginx`, `lighttpd`, and `caddy`. Override this only for a deliberate lab variant:

```bash
sudo CODEC_M11_DISABLE_CONFLICTING_WEB_SERVICES=0 bash install.sh
```

## Local validation on Debian

```bash
ip -4 addr
systemctl status codec-m11-pivot-web.service --no-pager
sudo ss -ltnp | grep ':80'
curl -v http://172.16.0.1/health.txt
```

Expected health output includes:

```text
HTTP/1.0 200 OK
Server: CODEC-M11-PivotTarget/1.1 Python/3.11.2
CODEC-M11-PIVOT-TARGET:OK
```

The web service intentionally uses a threaded HTTP/1.0 server and sends `Connection: close`. This avoids classroom hangs where a browser or half-open pivoted connection can block later `curl` validation through Ligolo-ng.

## Lab validation intent

Before pivoting, the student source system should not directly reach the M11 internal-only target.

After the approved pivot is established, the student should be able to request the page through the approved pivoted route and record evidence.

## Service management

```bash
sudo systemctl restart codec-m11-pivot-web.service
sudo systemctl stop codec-m11-pivot-web.service
sudo journalctl -u codec-m11-pivot-web.service -n 80 --no-pager
```

## Uninstall

```bash
sudo bash uninstall.sh
```

By default, uninstall removes the web service and the CODEC M11 network configuration artifacts created by this package.

To remove only the web service and preserve the network configuration:

```bash
sudo CODEC_M11_REMOVE_NETWORK=0 bash uninstall.sh
```

## Boundary

This package is for authorized CODEC Advanced isolated lab delivery only. It creates a benign web target for pivoting validation. It does not install exploitation tooling, credentials, payloads, stealth tooling, credential collection, persistence mechanisms, or post-exploitation automation.
