---
id: CHEAT-06
title: FTP, SSH, SCP and Raw Transfers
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

# FTP, SSH, SCP and Raw Transfers

## FTP Client

```bash
ftp <TARGET> [PORT]
```

Interactive commands:

```text
status
binary
ascii
passive
ls
cd <REMOTE_DIR>
lcd <LOCAL_DIR>
get <REMOTE_FILE>
put <LOCAL_FILE>
mget <PATTERN>
mput <PATTERN>
bye
```

Use binary mode for archives, executables, images, and arbitrary data.

## FTP with `curl`

List:

```bash
curl --fail \
  --user '<USER>:<PASSWORD>' \
  ftp://<TARGET>:<PORT>/
```

Download:

```bash
curl --fail \
  --user '<USER>:<PASSWORD>' \
  ftp://<TARGET>:<PORT>/<FILE> \
  -o <OUTPUT>
```

Upload:

```bash
curl --fail \
  --user '<USER>:<PASSWORD>' \
  --upload-file <LOCAL_FILE> \
  ftp://<TARGET>:<PORT>/<REMOTE_FILE>
```

## Temporary FTP Server

```bash
cd <DIRECTORY>
python3 -m pyftpdlib \
  --interface <LOCAL_IP> \
  --port 2121 \
  --username '<USER>' \
  --password '<PASSWORD>' \
  --write
```

FTP uses separate control and data connections. Passive ports must be permitted by the firewall.

## SSH

Connect:

```bash
ssh <USER>@<TARGET>
ssh -p <PORT> <USER>@<TARGET>
```

Verbose:

```bash
ssh -vvv <USER>@<TARGET>
```

Execute one command:

```bash
ssh <USER>@<TARGET> '<COMMAND>'
```

Host keys:

```bash
ssh-keyscan -p <PORT> <TARGET>
```

Algorithms and authentication:

```bash
nmap -n -Pn -p 22 \
  --script 'ssh-hostkey,ssh2-enum-algos,ssh-auth-methods' \
  <TARGET>
```

## SCP

Upload:

```bash
scp <LOCAL_FILE> <USER>@<TARGET>:<REMOTE_PATH>
```

Download:

```bash
scp <USER>@<TARGET>:<REMOTE_FILE> <LOCAL_PATH>
```

Recursive directory:

```bash
scp -r <LOCAL_DIR> <USER>@<TARGET>:<REMOTE_DIR>
```

Nonstandard port:

```bash
scp -P <PORT> <LOCAL_FILE> <USER>@<TARGET>:<REMOTE_PATH>
```

Windows OpenSSH path examples:

```text
C:/Users/<USER>/Desktop/file.txt
C:/Windows/win.ini
```

## SFTP

```bash
sftp <USER>@<TARGET>
```

Interactive:

```text
pwd
lpwd
ls
lls
get <REMOTE_FILE>
put <LOCAL_FILE>
mkdir <REMOTE_DIR>
exit
```

## Netcat Raw Transfer

Receiver:

```bash
nc -lvnp <PORT> > received.bin
```

Sender:

```bash
nc <RECEIVER_IP> <PORT> < source.bin
```

Verify integrity:

```bash
sha256sum source.bin received.bin
```

Netcat provides no encryption, authentication, framing, or integrity verification.

## OpenSSL TLS Stream

Receiver:

```bash
openssl s_server \
  -quiet \
  -accept <PORT> \
  -cert <CERTIFICATE> \
  -key <PRIVATE_KEY> \
  > received.bin
```

Sender:

```bash
openssl s_client \
  -quiet \
  -connect <RECEIVER_IP>:<PORT> \
  < source.bin
```

Verify SHA-256 after transfer.

## Bash `/dev/tcp`

Open a TCP connection:

```bash
exec 3<>/dev/tcp/<TARGET>/<PORT>
```

Send:

```bash
printf '<DATA>' >&3
```

Receive:

```bash
cat <&3
```

Close:

```bash
exec 3>&-
```

HTTP example includes headers and is not a replacement for `curl` when a clean file is required.

## Integrity

Linux:

```bash
sha256sum <FILE>
```

Windows:

```powershell
Get-FileHash <FILE> -Algorithm SHA256
```

## Security Comparison

| Method | Encryption | Authentication | Typical visibility |
|---|---:|---:|---|
| FTP | No | Username/password | Credentials and content visible |
| SSH/SCP/SFTP | Yes | Password/key | Metadata visible, payload encrypted |
| Netcat | No | No | Entire payload visible |
| OpenSSL stream | Yes | Certificate-dependent | Payload encrypted |

## Troubleshooting

```text
Connection refused → listener absent or port closed
Timeout → routing/firewall/filtering
FTP login works but data fails → passive port/firewall issue
SSH host-key error → stale known_hosts entry or changed snapshot
Windows SCP path error → use OpenSSH-compatible path syntax
Transferred hash differs → mode, truncation, header, or line-ending issue
```
