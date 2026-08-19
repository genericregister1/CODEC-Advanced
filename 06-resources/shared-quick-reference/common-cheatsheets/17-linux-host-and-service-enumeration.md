---
id: CHEAT-17
title: Linux Host and Service Enumeration
type: shared-quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-12
tags: []
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# Linux Host and Service Enumeration

## Identity and OS

```bash
whoami
id
hostname
hostnamectl
uname -a
cat /etc/os-release
```

## Network

```bash
ip -brief link
ip -brief address
ip route
ip neigh
ss -lntup
cat /etc/resolv.conf
```

NetworkManager where present:

```bash
nmcli device status
nmcli connection show
```

## Users and Groups

```bash
cat /etc/passwd
getent passwd
getent group
id <USER>
last
w
who
```

## Sudo

```bash
sudo -l
```

Do not execute privileged commands merely because they are listed; analyze the exact allowed command, arguments, environment, and path controls.

## Processes and Services

```bash
ps auxf
systemctl --type=service --state=running
systemctl list-unit-files --type=service
```

Inspect service:

```bash
systemctl status <SERVICE> --no-pager
systemctl cat <SERVICE>
journalctl -u <SERVICE> --no-pager
```

## Listening Services

```bash
sudo ss -lntup
sudo lsof -i -P -n
```

Map PID to process:

```bash
ps -fp <PID>
readlink -f /proc/<PID>/exe
tr '\0' ' ' < /proc/<PID>/cmdline
```

## Scheduled Jobs

```bash
crontab -l
sudo crontab -l
ls -la /etc/cron.*
cat /etc/crontab
systemctl list-timers --all
```

## Filesystem and Permissions

```bash
mount
findmnt
df -h
lsblk
```

Writable directories:

```bash
find / -type d -writable 2>/dev/null
```

SUID/SGID:

```bash
find / -perm -4000 -type f 2>/dev/null
find / -perm -2000 -type f 2>/dev/null
```

Capabilities:

```bash
getcap -r / 2>/dev/null
```

Recent/config files:

```bash
find /etc /opt /srv /var/www -type f \
  \( -name '*.conf' -o -name '*.ini' -o -name '*.yaml' -o -name '*.yml' -o -name '*.env' \) \
  2>/dev/null
```

## Firewall

```bash
sudo nft list ruleset
sudo iptables -S
sudo iptables -L -n -v
sudo ufw status numbered
```

## Service-Specific Checks

SSH:

```bash
systemctl status ssh --no-pager
ss -lntp | grep ':22'
sshd -T 2>/dev/null
```

FTP/vsftpd:

```bash
systemctl status vsftpd --no-pager
ss -lntp | grep ':21'
grep -vE '^\s*(#|$)' /etc/vsftpd.conf
```

Apache:

```bash
systemctl status apache2 --no-pager
apache2ctl configtest
apache2ctl -S
```

Postfix:

```bash
systemctl status postfix --no-pager
postconf -n
ss -lntp | grep ':25'
```

Samba:

```bash
systemctl status smbd --no-pager
testparm -s
smbstatus
```

## Logs

```bash
journalctl -p warning --since today
journalctl -u <SERVICE>
tail -f /var/log/auth.log
tail -f /var/log/syslog
```

Paths vary by distribution.

## Package Inventory

Debian/Ubuntu:

```bash
dpkg -l
apt-cache policy <PACKAGE>
```

RPM-based:

```bash
rpm -qa
```

## Integrity

```bash
sha256sum <FILE>
stat <FILE>
```

## Methodology

```text
1. Identity and OS.
2. Interfaces/routes/DNS.
3. Listening ports.
4. Running services and execution identities.
5. Users/groups/sudo.
6. Scheduled jobs.
7. Writable files and special permissions.
8. Application configuration and logs.
9. Firewall behavior.
10. Evidence and cleanup.
```
