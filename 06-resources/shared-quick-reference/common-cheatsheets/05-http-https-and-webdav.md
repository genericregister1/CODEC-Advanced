---
id: CHEAT-05
title: HTTP, HTTPS and WebDAV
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

# HTTP, HTTPS and WebDAV

## Basic Requests

Headers:

```bash
curl -i http://<TARGET>/
curl -k -i https://<TARGET>/
```

Download:

```bash
curl --fail -o <OUTPUT> http://<TARGET>/<FILE>
wget -O <OUTPUT> http://<TARGET>/<FILE>
```

Follow redirects:

```bash
curl --fail --location http://<TARGET>/<PATH>
```

Verbose troubleshooting:

```bash
curl -v http://<TARGET>/<PATH>
curl -vk https://<TARGET>/<PATH>
```

## Start a Temporary HTTP Server

Python:

```bash
cd <DIRECTORY>
python3 -m http.server 8000 --bind <LOCAL_IP>
```

PHP:

```bash
cd <DIRECTORY>
php -S <LOCAL_IP>:8000
```

Do not bind two servers to the same address and port.

## Windows Download Methods

PowerShell:

```powershell
Invoke-WebRequest \
  -Uri 'http://<SERVER>:<PORT>/<FILE>' \
  -OutFile 'C:\Path\<FILE>'
```

WebClient:

```powershell
(New-Object Net.WebClient).DownloadFile(
  'http://<SERVER>:<PORT>/<FILE>',
  'C:\Path\<FILE>'
)
```

BITS:

```powershell
Start-BitsTransfer \
  -Source 'http://<SERVER>:<PORT>/<FILE>' \
  -Destination 'C:\Path\<FILE>'
```

Certutil:

```cmd
certutil -urlcache -split -f http://<SERVER>:<PORT>/<FILE> C:\Path\<FILE>
```

Native curl:

```powershell
curl.exe --fail -o 'C:\Path\<FILE>' \
  http://<SERVER>:<PORT>/<FILE>
```

## TLS Inspection

```bash
openssl s_client \
  -connect <TARGET>:443 \
  -servername <HOSTNAME> \
  -showcerts
```

Nmap:

```bash
nmap -n -Pn -p 443,8443 \
  --script 'ssl-cert,ssl-enum-ciphers,http-title' \
  <TARGET>
```

Use `-k`/`--insecure` only for the intended self-signed lab certificate.

## HTTP Enumeration

```bash
nmap -n -Pn -p 80,443,8080,8443 \
  --script 'http-title,http-headers,http-methods,http-enum,ssl-cert' \
  <TARGET>
```

Methods:

```bash
curl -i -X OPTIONS http://<TARGET>/<PATH>
```

Content discovery:

```bash
ffuf -u http://<TARGET>/FUZZ \
  -w /usr/share/seclists/Discovery/Web-Content/common.txt \
  -fc 404
```

```bash
feroxbuster -u http://<TARGET>/
```

## WebDAV

Common methods:

```text
OPTIONS
PROPFIND
GET
PUT
DELETE
MKCOL
MOVE
COPY
```

List with PROPFIND:

```bash
curl --fail -X PROPFIND \
  -H 'Depth: 1' \
  -u '<USER>:<PASSWORD>' \
  http://<TARGET>/<WEBDAV_PATH>/
```

Download:

```bash
curl --fail --location \
  -u '<USER>:<PASSWORD>' \
  -o <OUTPUT> \
  http://<TARGET>/<WEBDAV_PATH>/<FILE>
```

Upload:

```bash
curl --fail \
  -u '<USER>:<PASSWORD>' \
  --upload-file <LOCAL_FILE> \
  http://<TARGET>/<WEBDAV_PATH>/<REMOTE_FILE>
```

Delete:

```bash
curl --fail -X DELETE \
  -u '<USER>:<PASSWORD>' \
  http://<TARGET>/<WEBDAV_PATH>/<REMOTE_FILE>
```

## WsgiDAV Temporary Server

```bash
wsgidav \
  --host <LOCAL_IP> \
  --port 8080 \
  --root <LOCAL_DIRECTORY> \
  --auth anonymous
```

Windows WebClient UNC syntax for a nonstandard port:

```text
\\<SERVER>@8080\DavWWWRoot
```

Start WebClient:

```powershell
Start-Service WebClient
```

## Basic Authentication Header

PowerShell:

```powershell
$pair = '<USER>:<PASSWORD>'
$basic = [Convert]::ToBase64String(
  [Text.Encoding]::ASCII.GetBytes($pair)
)

Invoke-WebRequest \
  -Uri 'http://<TARGET>/<PATH>' \
  -Headers @{ Authorization = "Basic $basic" } \
  -OutFile 'C:\Path\file'
```

Basic authentication protects neither credentials nor content unless transported over TLS.

## Common Errors

```text
301/302        redirect; use --location where appropriate
401            authentication required/failed
403            authenticated or reachable but forbidden
404            incorrect path, alias, or virtual host
405            method not allowed
500            server-side application/configuration error
Saved HTML     use curl --fail to avoid saving error pages as files
```

Trailing slash matters for many WebDAV aliases:

```text
/webdav/    collection root
/webdav     may redirect
/file       may reference the ordinary web root instead of the WebDAV alias
```
