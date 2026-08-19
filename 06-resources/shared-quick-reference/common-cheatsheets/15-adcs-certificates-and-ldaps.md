---
id: CHEAT-15
title: AD CS, Certificates and LDAPS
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

# AD CS, Certificates and LDAPS

## Core Components

```text
AD CS                 Active Directory Certificate Services
Enterprise CA         CA integrated with Active Directory
Root CA               trust anchor
Certificate template  policy defining enrollment and usage
EKU                    Enhanced Key Usage
LDAPS                  LDAP over TLS, typically TCP/636
```

## Required DC Certificate Properties for LDAPS

A suitable domain-controller certificate normally includes:

```text
Private key present
Server Authentication EKU
Subject/SAN matching the DC identity
Valid time period
Trusted issuer chain
```

Common templates:

```text
Domain Controller Authentication
Kerberos Authentication
```

## Windows Certificate Stores

Local computer certificate console:

```text
certlm.msc
```

MMC path:

```text
Certificates (Local Computer)
├── Personal
└── Trusted Root Certification Authorities
```

List personal certificates:

```cmd
certutil -store my
```

List trusted roots:

```cmd
certutil -store root
```

Force enrollment processing:

```cmd
gpupdate /force
certutil -pulse
```

## Validate LDAPS on the DC

```powershell
netstat -ano | findstr ":636"
Test-NetConnection <DC_FQDN> -Port 636
```

From Linux:

```bash
nmap -n -Pn -p 389,636 <DC_FQDN>
```

Inspect TLS:

```bash
openssl s_client \
  -connect <DC_FQDN>:636 \
  -servername <DC_FQDN> \
  -showcerts
```

LDAP bind:

```bash
ldapsearch -x \
  -H ldaps://<DC_FQDN>:636 \
  -D '<USER>@<DOMAIN_FQDN>' \
  -w '<PASSWORD>' \
  -s base
```

## Trust the Lab CA on Kali

Place the exported CA certificate in the local trust directory using `.crt` extension:

```bash
sudo cp <LAB_CA>.crt /usr/local/share/ca-certificates/
sudo update-ca-certificates
```

Re-test without disabling certificate verification.

## Certipy Enumeration

```bash
certipy find \
  -u '<USER>@<DOMAIN_FQDN>' \
  -p '<PASSWORD>' \
  -dc-ip <DC_IP> \
  -enabled \
  -stdout
```

Record:

```text
CA names
Enabled templates
Enrollment rights
Manager approval/signature requirements
EKUs
Subject/SAN supply behavior
Web Enrollment exposure
Identified ESC conditions
```

AD CS installation alone does not prove exploitation.

## Common LDAPS Failures

```text
TCP/636 closed       no suitable certificate loaded or service/listener issue
Name mismatch        connected by IP while cert expects FQDN
Untrusted issuer     lab CA not in client trust store
Expired/not-yet-valid clock or certificate validity issue
No private key       certificate cannot be used by LDAP service
Wrong EKU            certificate lacks Server Authentication
```

## Certificate Evidence

Record:

```text
Subject
Issuer
Serial number
Validity
Thumbprint
SAN values
EKUs
Template name
Private-key presence
Trust-chain result
```

PowerShell:

```powershell
Get-ChildItem Cert:\LocalMachine\My |
  Select-Object Subject,Issuer,Thumbprint,NotBefore,NotAfter,HasPrivateKey
```

## Safe Lab Reset

- Remove only temporary test certificates.
- Do not delete the CA or DC certificate required by the lab.
- Revoke test certificates if the exercise models revocation.
- Remove exported private keys from shared locations.
- Keep CA trust limited to the intended lab systems.
