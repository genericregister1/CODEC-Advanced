---
id: LAB-05-VALIDATE
title: LAB-05 Validation Checklist
type: lab-validation
status: in-review
version: "0.9.0"
owner: TCOD
audience: [cadre]
export: exclude
last_reviewed: 2026-08-17
tags: [lab-05, web-application, failsafe, validation, cadre-only]
lab: LAB-05
modules: [M13, M14]
---

# LAB-05 — Validation Checklist

## 1. Network Isolation

- [ ] Kali/source has `10.10.9.1/24` on the LAB-05 host-only segment.
- [ ] Debian FailSafe VM has `10.10.9.10/24`.
- [ ] VirtualBox host-only interface label is recorded as deployment-variable.
- [ ] DHCP is disabled in final state.
- [ ] Debian VM has no default gateway in final state.
- [ ] Debian VM has no external DNS dependency in final state.
- [ ] NAT/bridged temporary setup adapter is removed before final snapshot.
- [ ] Route from Kali to `10.10.9.10` uses the LAB-05 host-only interface.

Record:

```text
Kali interface/address:
Debian interface/address:
VirtualBox host-only label:
Route result:
Unexpected gateway/DNS:
```

## 2. Debian and Docker Baseline

On Debian:

```bash
cat /etc/debian_version
ip -brief address
ip route
docker --version
docker compose version
systemctl is-active docker
```

- [ ] Debian 12 baseline confirmed.
- [ ] Docker service is active.
- [ ] Docker Compose plugin is available.
- [ ] `/opt/failsafe` contains the approved English-only package.
- [ ] No Slovak lab files or duplicate non-English source files are present in the integrated package.

## 3. Application Deployment

On Debian:

```bash
cd /opt/failsafe
sudo docker compose ps
sudo docker compose logs --tail=50 backend
sudo docker compose logs --tail=50 frontend
```

- [ ] `failsafe-db` is healthy or running.
- [ ] `failsafe-backend` is running.
- [ ] `failsafe-frontend` is running.
- [ ] Frontend maps host TCP/8080 to container TCP/80.
- [ ] Backend has no required host-level exposure.
- [ ] MySQL has no host-level exposure.

## 4. Kali Reachability

From Kali:

```bash
ip route get 10.10.9.10
curl -i http://10.10.9.10:8080/api/health
nmap -n -Pn -sT --reason -p 8080,4000,3306 10.10.9.10 -oA lab05-port-check
```

- [ ] `/api/health` succeeds.
- [ ] TCP/8080 is reachable.
- [ ] TCP/4000 is not required externally.
- [ ] TCP/3306 is not reachable externally.
- [ ] Port behavior matches the approved exposure model or variance is documented.


## 5. M13 Web Enumeration Validation

- [ ] `http://10.10.9.10:8080/` loads from Kali.
- [ ] `http://10.10.9.10:8080/api/health` returns a valid health response from Kali.
- [ ] External scan shows TCP/8080 reachable and MySQL not exposed to Kali.
- [ ] Burp can capture register, login, vault, share, redeem, and logout flows through the frontend path.
- [ ] `whatweb` and header checks provide interpretable technology evidence.
- [ ] Bounded `ffuf` against `/` and `/api` runs with the approved SecLists wordlist.
- [ ] Student quick reference contains no seed credentials, seed share codes, exact answer keys, or full endpoint solution map.
- [ ] Any public domain/subdomain demonstration target is documented separately by cadre as legal-scope and cohort-specific.

## 6. SQL Injection Validation

From Kali:

```bash
export API="http://10.10.9.10:8080/api"
curl -s -X POST "$API/login" -H 'Content-Type: application/json' \
  -d '{"username":"x'\''","password":"x"}'
```

- [ ] Response contains the expected SQL error indicator.
- [ ] sqlmap detects the approved login injection point with `--ignore-code=401`.
- [ ] Required database/table/column dump works.
- [ ] Hash cracking with the approved wordlist works.
- [ ] No destructive SQL, OS shell, file read/write, or DB shell feature is used during validation.

## 7. XSS and Local Capture Validation

- [ ] A local listener on Kali receives HTTP requests on TCP/8000.
- [ ] Stored event-handler payload executes in a vault item.
- [ ] Payload callback to `http://10.10.9.1:8000/` reaches Kali.
- [ ] Cross-account proof works through item sharing or instructor-controlled two-account flow.
- [ ] No public webhook/OAST/callback service is used during validation.

## 8. Authentication Weakness Validation

- [ ] Login response difference supports username-enumeration discussion.
- [ ] Weak unsalted password hashing is confirmed from source/DB behavior.
- [ ] Session material is accessible to browser-side JavaScript as expected for the XSS lesson.
- [ ] No broad brute force, password spraying, credential stuffing, or lockout testing is performed.

## 9. IDOR Validation

- [ ] A normal redemption request can be captured.
- [ ] Bounded FFUF enumeration finds valid seeded codes in the approved lab range.
- [ ] Successful redemption copies another account's item into the current vault.
- [ ] Reset procedure restores clean state after enumeration.
- [ ] Student quick reference does not disclose seed share codes.

## 10. Concept-Only Topic Boundaries

- [ ] Command injection is not implemented and is not tested against FailSafe.
- [ ] Insecure file upload is not implemented and is not tested against FailSafe.
- [ ] XXE is not implemented and is not tested against FailSafe.
- [ ] Instructor explanation covers vulnerable pattern, impact, and defense for each topic.

## 11. Student Export Review

- [ ] `02-quick-reference.md` contains no seed credentials.
- [ ] `02-quick-reference.md` contains no seed share codes.
- [ ] `02-quick-reference.md` contains no precomputed hashes.
- [ ] `02-quick-reference.md` contains no direct source-code answer key.
- [ ] App source under `scripts/failsafe/` is excluded from student export.
- [ ] Cadre lab guide and validation checklist are excluded from student export.
- [ ] M13 and M14 slides are student-safe.
- [ ] M13 and M14 speaker notes remain cadre-only.

## 12. Snapshot and Reset

- [ ] `LAB05_FAILSAFE_READY` or cohort-equivalent snapshot restores correctly.
- [ ] `docker compose down -v && docker compose up -d --build` reseeds the app.
- [ ] Reset removes student-created accounts, items, tokens, and share state.
- [ ] Reset duration is acceptable for classroom delivery.

## 13. Acceptance

Accept when:

- final network isolation is correct;
- application health and reset behavior are validated;
- SQLi, hash cracking, XSS local capture, optional authentication checks, and IDOR work as documented;
- unsupported vulnerability families remain concept-only;
- MySQL is internal-only;
- no Slovak/non-English files are present in the integrated package; and
- student exports are spoiler-free.

Record final validation:

```text
Validator:
Date/time:
Repository package:
Debian version:
Docker version:
Compose version:
Snapshot name:
Known variances:
Acceptance decision:
```
