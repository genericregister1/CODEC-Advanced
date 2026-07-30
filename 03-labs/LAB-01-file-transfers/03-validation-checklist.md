---
id: LAB-01-VALIDATE
title: LAB-01 Validation Checklist
type: lab-validation
status: in-review
version: 0.9.0
owner: course-owner
audience:
  - cadre
export: exclude
last_reviewed: 2026-07-29
tags: []
lab: LAB-01
modules:
  - M02
---

# File Transfers — Validation Checklist

> [!danger] Instructor-only
> This document explicitly identifies intended attack-path objects and reset requirements. Do not distribute it as a student handout.

**Authoritative guide:** [[03-labs/LAB-01-file-transfers/01-lab-guide|File Transfers Lab Guide]]

## Validation Record

| Item | Value |
|---|---|
| Validator |  |
| Date |  |
| Package version |  |
| VirtualBox version |  |
| SHA-256 verified | Yes / No |
| Final result | Pass / Conditional pass / Fail |

## 1. VirtualBox and Isolation

- [ ] Ubuntu and Windows appliances are present.
- [ ] Both VMs use the same Host-only Adapter.
- [ ] The network is `10.10.8.0/24`.
- [ ] Kali uses `10.10.8.30/24` on `vboxnet0`.
- [ ] VirtualBox DHCP is disabled.
- [ ] No bridged adapter is attached.
- [ ] Temporary NAT adapters are disabled or removed.
- [ ] No default gateway is configured on a lab interface.
- [ ] No external DNS server is configured.
- [ ] Shared folders and clipboard are disabled unless required.

Kali verification:

```bash
ip -brief address show vboxnet0
ip route | grep 10.10.8.0
ip route | grep '^default'
```

Expected route:

```text
10.10.8.0/24 dev vboxnet0 ... src 10.10.8.30
```

## 2. Topology and Reachability

| System | Hostname | Expected address |
|---|---|---:|
| Kali | Existing hostname | `10.10.8.30/24` |
| Ubuntu | `ubu-ws` | `10.10.8.10/24` |
| Windows | `WINDOWS-TRANSFER` | `10.10.8.20/24` |

From Kali:

```bash
ping -c 2 10.10.8.10
ping -c 2 10.10.8.20
sudo nmap -n -Pn -sV \
  -p 21,22,80,139,443,445,8080 \
  10.10.8.10 10.10.8.20 \
  -oA file-transfer-validation
```

- [ ] Ubuntu responds at `10.10.8.10`.
- [ ] Windows responds at `10.10.8.20`.
- [ ] No duplicate address exists.

Ubuntu:

```bash
hostname
ip -brief address
ip route
getent hosts ubu-ws
getent hosts WINDOWS-TRANSFER
```

- [ ] Hostname is `ubu-ws`.
- [ ] Address is `10.10.8.10/24`.
- [ ] No default route exists on the lab interface.
- [ ] `/etc/hosts` contains mappings for both VMs.
- [ ] No conflicting Netplan file configures the same interface.

Windows:

```powershell
hostname
Get-NetIPConfiguration
Get-NetIPAddress -AddressFamily IPv4
Get-NetRoute -AddressFamily IPv4
Get-NetConnectionProfile
```

- [ ] Hostname is `WINDOWS-TRANSFER`.
- [ ] Address is `10.10.8.20/24`.
- [ ] No gateway is configured.
- [ ] The network profile is Private.
- [ ] The Windows hosts file contains both VM mappings.
- [ ] Windows answers ICMP from `10.10.8.0/24`.

## 3. Ubuntu Service Baseline

```bash
sudo systemctl --no-pager --full status ssh smbd vsftpd apache2
sudo ss -lntp
sudo ufw status numbered
```

- [ ] SSH is enabled and TCP/22 is listening.
- [ ] Samba is enabled and TCP/445 is listening.
- [ ] `vsftpd` is enabled and TCP/21 is listening.
- [ ] Apache HTTP is available on TCP/80.
- [ ] Apache HTTPS is available on TCP/443.
- [ ] UFW is enabled.
- [ ] UFW rules are restricted to `10.10.8.0/24`.
- [ ] FTP passive ports `40000-40100/tcp` are allowed.

SMB:

```bash
testparm -s
smbclient -L //10.10.8.10 -U ubuntu
```

- [ ] The `transfer` share exists.
- [ ] Authentication succeeds.
- [ ] Read succeeds.
- [ ] Write succeeds.

FTP:

```bash
curl --fail --user ubuntu:ubuntu ftp://10.10.8.10/
```

- [ ] Listing succeeds.
- [ ] Download succeeds.
- [ ] Upload succeeds.
- [ ] Passive transfer succeeds.

HTTP and HTTPS:

```bash
curl --fail http://10.10.8.10/files/ubuntu-http.txt
curl --fail --insecure https://10.10.8.10/files/ubuntu-http.txt
```

- [ ] HTTP download succeeds.
- [ ] HTTPS download succeeds with the expected self-signed warning.

WebDAV:

```bash
curl --fail --location --user ubuntu:ubuntu \
  http://10.10.8.10/webdav/

curl --fail --user ubuntu:ubuntu \
  http://10.10.8.10/webdav/webdav-test.txt
```

Upload test:

```bash
printf 'validation upload\n' > /tmp/validation-webdav.txt
curl --fail --user ubuntu:ubuntu \
  --upload-file /tmp/validation-webdav.txt \
  http://10.10.8.10/webdav/validation-webdav.txt
```

- [ ] `/webdav/` is reachable with the trailing slash.
- [ ] Authentication succeeds.
- [ ] Read succeeds.
- [ ] Write succeeds.
- [ ] HTTP errors are not silently saved as files.

## 4. Windows Service Baseline

```powershell
Get-Service sshd,W3SVC,FTPSVC,WebClient,LanmanServer -ErrorAction SilentlyContinue
Get-NetTCPConnection -State Listen |
  Sort-Object LocalPort |
  Format-Table LocalAddress,LocalPort,OwningProcess -AutoSize
```

- [ ] OpenSSH Server is installed and running.
- [ ] TCP/22 is listening.
- [ ] `sshd.exe -t` reports no error.
- [ ] Windows file sharing is enabled.
- [ ] TCP/445 is listening.
- [ ] IIS HTTP is available on TCP/80.
- [ ] IIS HTTPS is available on TCP/443.
- [ ] IIS FTP is available on TCP/21.
- [ ] WebClient is available for WebDAV UNC testing.
- [ ] Required firewall rules are scoped to `10.10.8.0/24`.
- [ ] SMB1 remains disabled.

SMB:

```powershell
Get-SmbShare -Name transfer -ErrorAction SilentlyContinue
```

From Kali:

```bash
smbclient //10.10.8.20/transfer -U windows
```

- [ ] The `transfer` share exists.
- [ ] The `windows` account can read and write.
- [ ] Share and NTFS permissions are both correct.

OpenSSH:

```powershell
Get-Service sshd
Get-NetTCPConnection -LocalPort 22 -State Listen
& "$env:WINDIR\System32\OpenSSH\sshd.exe" -t
```

From Kali:

```bash
ssh windows@10.10.8.20
```

- [ ] SSH authentication succeeds.
- [ ] SCP upload succeeds.
- [ ] SCP download succeeds.
- [ ] Host key ownership and ACLs are valid.

IIS:

```bash
curl --fail http://10.10.8.20/
curl --fail --insecure https://10.10.8.20/
curl --fail --user windows:windows ftp://10.10.8.20/
```

- [ ] HTTP responds.
- [ ] HTTPS responds.
- [ ] FTP login and listing succeed.
- [ ] IIS WebDAV read and write work where intended.

## 5. Kali Tooling

```bash
command -v impacket-smbserver
command -v wsgidav
command -v raven
python3 -m pyftpdlib --help >/dev/null
command -v stunnel
command -v openssl
command -v nc
sudo ss -lntp
```

- [ ] Required commands are installed.
- [ ] `~/transfer-lab/` exists.
- [ ] Standard subdirectories and test files exist.
- [ ] No stale listener owns a required port.
- [ ] Kali Samba is stopped before Impacket binds TCP/445.

## 6. Cross-System Smoke Tests

| Category | Required test | Result |
|---|---|---|
| HTTP | Kali → Ubuntu download | Pass / Fail |
| HTTP | Kali → Windows download | Pass / Fail |
| HTTPS | Self-signed HTTPS download | Pass / Fail |
| SMB | Kali server → Ubuntu | Pass / Fail |
| SMB | Kali server → Windows | Pass / Fail |
| SMB | Ubuntu server → Kali | Pass / Fail |
| SMB | Windows server → Kali | Pass / Fail |
| FTP | Kali server → Ubuntu | Pass / Fail |
| FTP | Kali server → Windows | Pass / Fail |
| WebDAV | Kali server → Windows WebClient | Pass / Fail |
| WebDAV | Ubuntu Apache read/write | Pass / Fail |
| SSH/SCP | Kali ↔ Ubuntu | Pass / Fail |
| SSH/SCP | Kali ↔ Windows | Pass / Fail |
| Raven | Ubuntu upload | Pass / Fail |
| Raven | Windows upload | Pass / Fail |
| Windows native | PowerShell, BITS, or Certutil | Pass / Fail |
| Linux native | `curl`, `wget`, or `/dev/tcp` | Pass / Fail |
| Raw transfer | Netcat or OpenSSL | Pass / Fail |

## 7. Reset and Snapshot

- [ ] Foreground Kali listeners are stopped.
- [ ] No temporary service remains bound.
- [ ] `~/transfer-lab/uploads/` is cleared.
- [ ] `~/transfer-lab/received/` is cleared.
- [ ] Temporary files are removed from Ubuntu and Windows.
- [ ] No NAT adapter was re-enabled.
- [ ] The final clean snapshot is restored or recreated.

Suggested snapshots:

```text
UBU-WS_TRANSFER_READY
WINDOWS-TRANSFER_SERVICES_READY
FILE-TRANSFER-LAB_READY
```

## 8. Acceptance

- [ ] Isolation passes.
- [ ] Addressing and naming pass.
- [ ] Required services pass.
- [ ] Required read/write smoke tests pass.
- [ ] No unexplained listener conflict remains.
- [ ] The clean starting state is restored.
- [ ] Lab approved for delivery.

### Notes

```text

```
