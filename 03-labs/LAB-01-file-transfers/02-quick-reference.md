---
id: LAB-01-QUICK
title: LAB-01 Quick Reference
type: lab-quick-reference
status: in-review
version: "0.9.0"
owner: course-owner
audience:
- student
export: include
last_reviewed: '2026-07-31'
tags: []
lab: LAB-01
modules:
- M02
---

# File Transfers — Quick Reference

> [!info] Purpose
> Environment details and common transfer syntax. Use the full guide for service construction and troubleshooting.

**Cadre guide:** Available to instructors in the master repository.

## Environment

| System | Hostname | Address | Credentials |
|---|---|---:|---|
| Kali | Existing hostname | `10.10.8.30/24` | Existing Kali account |
| Ubuntu | `ubu-ws` | `10.10.8.10/24` | `ubuntu` / `ubuntu` |
| Windows | `WINDOWS-TRANSFER` | `10.10.8.20/24` | `windows` / `windows` |
| Temporary Kali SMB/FTP | N/A | `10.10.8.30` | `ubuntu` / `ubuntu` |

```text
Network: 10.10.8.0/24
Gateway: none
DNS:     none
DHCP:    disabled
```

## 1. Initial Checks

Kali:

```bash
ip -brief address show vboxnet0
ip route | grep 10.10.8.0
ping -c 2 10.10.8.10
ping -c 2 10.10.8.20
```

Ubuntu:

```bash
hostname
ip -brief address
ip route
getent hosts WINDOWS-TRANSFER
```

Windows:

```powershell
hostname
Get-NetIPConfiguration
Test-Connection 10.10.8.10 -Count 2
Test-Connection 10.10.8.30 -Count 2
```

Baseline:

```bash
sudo nmap -n -Pn -sV \
  -p 21,22,80,139,443,445,8080 \
  10.10.8.10 10.10.8.20 \
  -oA file-transfer-baseline
```

## 2. Kali Workspace

```bash
mkdir -p ~/transfer-lab/{http,smb,ftp,webdav,uploads,certs,received}
```

```bash
echo "HTTP file from Kali" > ~/transfer-lab/http/kali-http.txt
echo "SMB file from Kali" > ~/transfer-lab/smb/kali-smb.txt
echo "FTP file from Kali" > ~/transfer-lab/ftp/kali-ftp.txt
echo "WebDAV file from Kali" > ~/transfer-lab/webdav/kali-webdav.txt
```

Check occupied ports:

```bash
sudo ss -lntp
sudo lsof -iTCP -sTCP:LISTEN -P -n
```

## 3. HTTP

Start Python server:

```bash
cd ~/transfer-lab/http
python3 -m http.server 8000 --bind 10.10.8.30
```

Linux download:

```bash
wget http://10.10.8.30:8000/kali-http.txt
curl --fail -o kali-http.txt \
  http://10.10.8.30:8000/kali-http.txt
```

PowerShell:

```powershell
Invoke-WebRequest `
  -Uri 'http://10.10.8.30:8000/kali-http.txt' `
  -OutFile "$env:TEMP\kali-http.txt"
```

```powershell
(New-Object Net.WebClient).DownloadFile(
  'http://10.10.8.30:8000/kali-http.txt',
  "$env:TEMP\kali-http-webclient.txt"
)
```

Windows `curl.exe`:

```powershell
curl.exe --fail `
  -o "$env:TEMP\kali-http-curl.txt" `
  http://10.10.8.30:8000/kali-http.txt
```

## 4. HTTPS

Linux:

```bash
curl --fail --insecure \
  https://10.10.8.10/files/ubuntu-http.txt
```

Windows:

```powershell
curl.exe --fail --insecure `
  -o "$env:TEMP\ubuntu-https.txt" `
  https://10.10.8.10/files/ubuntu-http.txt
```

> [!note]
> `--insecure` is for the isolated self-signed lab certificate only.

## 5. SMB

Stop Kali Samba if it owns TCP/445:

```bash
sudo systemctl stop smbd nmbd 2>/dev/null || true
```

Start Impacket SMB:

```bash
sudo impacket-smbserver \
  share \
  "$HOME/transfer-lab/smb" \
  -smb2support \
  -user ubuntu \
  -password ubuntu
```

Share:

```text
\\10.10.8.30\share
```

Linux client:

```bash
smbclient //10.10.8.30/share -U ubuntu
```

Inside:

```text
ls
get kali-smb.txt
put local-file.txt uploaded-file.txt
exit
```

Windows client:

```cmd
net use Z: \\10.10.8.30\share /user:ubuntu ubuntu
dir Z:\
copy Z:\kali-smb.txt C:\Users\Public\
copy C:\Windows\win.ini Z:\win.ini
net use Z: /delete
```

Clear conflicting SMB sessions:

```cmd
net use * /delete /y
```

Permanent shares:

```bash
smbclient //10.10.8.10/transfer -U ubuntu
smbclient //10.10.8.20/transfer -U windows
```

## 6. FTP

Start authenticated FTP on Kali:

```bash
cd ~/transfer-lab/ftp

python3 -m pyftpdlib \
  --interface 10.10.8.30 \
  --port 2121 \
  --username ubuntu \
  --password ubuntu \
  --write
```

Interactive client:

```bash
ftp 10.10.8.30 2121
```

Inside:

```text
binary
ls
get kali-ftp.txt
put local-file.txt
bye
```

`curl` download:

```bash
curl --fail --user ubuntu:ubuntu \
  ftp://10.10.8.30:2121/kali-ftp.txt \
  -o kali-ftp.txt
```

Upload:

```bash
curl --fail --user ubuntu:ubuntu \
  --upload-file local-file.txt \
  ftp://10.10.8.30:2121/local-file.txt
```

Permanent Ubuntu and Windows FTP services use TCP/21.

## 7. WebDAV

Start WsgiDAV:

```bash
wsgidav \
  --host 10.10.8.30 \
  --port 8080 \
  --root "$HOME/transfer-lab/webdav" \
  --auth anonymous
```

Linux download:

```bash
curl --fail \
  http://10.10.8.30:8080/kali-webdav.txt \
  -o kali-webdav.txt
```

Linux upload:

```bash
curl --fail \
  --upload-file local-file.txt \
  http://10.10.8.30:8080/local-file.txt
```

Windows WebClient:

```powershell
Start-Service WebClient
```

UNC path:

```text
\\10.10.8.30@8080\DavWWWRoot
```

Ubuntu Apache WebDAV:

```text
http://10.10.8.10/webdav/
http://10.10.8.10/webdav/webdav-test.txt
```

Download:

```bash
curl --fail --location --user ubuntu:ubuntu \
  http://10.10.8.10/webdav/webdav-test.txt \
  -o webdav-test.txt
```

Upload:

```bash
curl --fail --user ubuntu:ubuntu \
  --upload-file local-file.txt \
  http://10.10.8.10/webdav/local-file.txt
```

> [!warning]
> Use `/webdav/` with the trailing slash. `/webdav-test.txt` is not the WebDAV alias.

## 8. SSH and SCP

Kali to Ubuntu:

```bash
ssh ubuntu@10.10.8.10
scp local-file.txt ubuntu@10.10.8.10:/home/ubuntu/
scp ubuntu@10.10.8.10:/etc/hostname .
```

Kali to Windows:

```bash
ssh windows@10.10.8.20
scp local-file.txt windows@10.10.8.20:C:/Users/windows/
scp windows@10.10.8.20:C:/Windows/win.ini .
```

Ubuntu or Windows to Kali:

```bash
scp local-file.txt <KALI_USER>@10.10.8.30:/tmp/
```

## 9. Raven Upload Receiver

Check installed syntax:

```bash
raven --help
```

Use:

```text
~/transfer-lab/uploads/
```

Linux upload pattern:

```bash
curl --fail \
  -F 'file=@local-file.txt' \
  http://10.10.8.30:<RAVEN_PORT>/
```

Windows:

```powershell
curl.exe --fail `
  -F "file=@C:\Path\local-file.txt" `
  http://10.10.8.30:<RAVEN_PORT>/
```

For HTTPS, place Raven behind the lab Stunnel configuration and use the configured TLS port.

## 10. Windows Native Methods

BITS:

```powershell
Start-BitsTransfer `
  -Source 'http://10.10.8.30:8000/kali-http.txt' `
  -Destination "$env:TEMP\bits-download.txt"
```

Certutil:

```cmd
certutil -urlcache -split -f ^
  http://10.10.8.30:8000/kali-http.txt ^
  %TEMP%\certutil-download.txt
```

WebClient:

```powershell
$wc = New-Object System.Net.WebClient
$wc.DownloadFile(
  'http://10.10.8.30:8000/kali-http.txt',
  "$env:TEMP\webclient-download.txt"
)
```

WinHTTP:

```powershell
$http = New-Object -ComObject WinHttp.WinHttpRequest.5.1
$http.Open('GET','http://10.10.8.30:8000/kali-http.txt',$false)
$http.Send()
[IO.File]::WriteAllBytes(
  "$env:TEMP\winhttp-download.txt",
  $http.ResponseBody
)
```

MSXML:

```powershell
$xml = New-Object -ComObject MSXML2.XMLHTTP
$xml.Open('GET','http://10.10.8.30:8000/kali-http.txt',$false)
$xml.Send()

$stream = New-Object -ComObject ADODB.Stream
$stream.Type = 1
$stream.Open()
$stream.Write($xml.ResponseBody)
$stream.SaveToFile("$env:TEMP\msxml-download.txt",2)
$stream.Close()
```

## 11. Bash `/dev/tcp`

```bash
exec 3<>/dev/tcp/10.10.8.30/8000
printf 'GET /kali-http.txt HTTP/1.0\r\nHost: 10.10.8.30\r\n\r\n' >&3
cat <&3
exec 3>&-
```

This includes HTTP headers; use `curl` or `wget` for a clean file.

## 12. Netcat

Receive on Kali:

```bash
nc -lvnp 9001 > ~/transfer-lab/received/received-file.bin
```

Send from Ubuntu:

```bash
nc 10.10.8.30 9001 < local-file.bin
```

Verify:

```bash
sha256sum local-file.bin
sha256sum ~/transfer-lab/received/received-file.bin
```

## 13. OpenSSL Raw Transfer

Receive:

```bash
openssl s_server \
  -quiet \
  -accept 9443 \
  -cert ~/transfer-lab/certs/lab.crt \
  -key ~/transfer-lab/certs/lab.key \
  > ~/transfer-lab/received/openssl-file.bin
```

Send:

```bash
openssl s_client \
  -quiet \
  -connect 10.10.8.30:9443 \
  < local-file.bin
```

## 14. Integrity Verification

Linux:

```bash
sha256sum original-file transferred-file
```

Windows:

```powershell
Get-FileHash C:\Path\original-file
Get-FileHash C:\Path\transferred-file
```

## 15. Packet Capture

```bash
sudo tcpdump -i vboxnet0 -nn -w file-transfer-test.pcap
```

Wireshark filters:

```text
http
tls
ftp
ftp-data
smb2
ssh
tcp.port == 8080
ip.addr == 10.10.8.10
ip.addr == 10.10.8.20
```

## 16. Common Problems

Port conflict:

```bash
sudo ss -lntp
sudo lsof -iTCP -sTCP:LISTEN -P -n
```

Windows SMB conflict:

```cmd
net use * /delete /y
```

WebDAV:

```powershell
Get-Service WebClient
Start-Service WebClient
```

FTP:

```text
Passive ports: 40000-40100
Firewall must permit passive range
Correct passive address must be configured
```

## 17. Completion

- [ ] Addressing verified.
- [ ] HTTP and HTTPS tested.
- [ ] SMB read/write tested.
- [ ] FTP read/write tested.
- [ ] WebDAV read/write tested.
- [ ] SSH/SCP tested.
- [ ] Raven upload tested.
- [ ] At least two Windows-native methods tested.
- [ ] Raw transfer tested.
- [ ] File integrity verified.
- [ ] Temporary listeners stopped.
- [ ] Clean snapshot restored.
