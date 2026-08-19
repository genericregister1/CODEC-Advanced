---
id: RES-GOOGLE-SEARCH-OPERATORS
title: Google Search Operators Quick Reference
type: quick-reference
status: validated
version: "1.0.0"
owner: TCOD
audience: [cadre, student]
export: include
last_reviewed: 2026-08-19
tags: [search, google-dorking, osint, quick-reference, m01]
phase: course-wide
source_module: M01
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-19
---

# Google Search Operators Quick Reference

> [!warning] Authorized use only
> Use these examples only with an approved domain, approved subject, or sanctioned classroom exercise. Replace placeholders such as `<AUTHORIZED_DOMAIN>` and `<APPROVED_TERM>` with values supplied by the instructor. Do not use this reference to target private individuals, harvest credentials, test public systems, bypass access controls, or collect sensitive data outside scope.

> [!important] No-click evidence rule
> A search query can be passive, but opening a result may interact with the destination. If a result appears to expose credentials, secrets, personal data, controlled documents, public admin panels, or facility-sensitive details, record minimum sanitized metadata, do not click, and escalate according to the course ROE.

## 1. Basic Search Operators

| Operator | Description | Sanitized example |
|---|---|---|
| `"term"` | Exact phrase match | `"<APPROVED_PHRASE>"` |
| `-term` | Exclude a term | `site:<AUTHORIZED_DOMAIN> -<EXCLUDED_TERM>` |
| `OR` / `\|` | Boolean OR | `filetype:pdf OR filetype:docx` |
| `AND` | Boolean AND; often implicit | `site:<AUTHORIZED_DOMAIN> <TERM_A> AND <TERM_B>` |
| `*` | Wildcard for one or more words | `"<TERM_A> * <TERM_B>"` |
| `( )` | Group expressions | `site:<AUTHORIZED_DOMAIN> (filetype:pdf OR filetype:docx)` |
| Number range | Match a numeric range where supported | `"<TERM>" 10..99` |

## 2. Advanced Search Operators

| Operator | Function | Sanitized example |
|---|---|---|
| `after:` | Results after date `YYYY-MM-DD` | `site:<AUTHORIZED_DOMAIN> after:2025-01-01` |
| `before:` | Results before date `YYYY-MM-DD` | `site:<AUTHORIZED_DOMAIN> before:2026-01-01` |
| `allinanchor:` | All terms in anchor text | `allinanchor:<APPROVED_TERMS>` |
| `allintext:` | All terms in page body | `allintext:<APPROVED_TERMS>` |
| `allintitle:` | All terms in title | `allintitle:<APPROVED_TERMS>` |
| `allinurl:` | All terms in URL | `allinurl:<APPROVED_TERMS>` |
| `AROUND(N)` | Terms near each other | `"<TERM_A>" AROUND(5) "<TERM_B>"` |
| `daterange:` | Julian date range | `daterange:<JULIAN_START>-<JULIAN_END>` |
| `define:` | Word definition | `define:<TERM>` |
| `ext:` | Alias for `filetype:` | `site:<AUTHORIZED_DOMAIN> ext:pdf` |
| `filetype:` | Specific file extension | `site:<AUTHORIZED_DOMAIN> filetype:pdf` |
| `intext:` | Term in page body | `site:<AUTHORIZED_DOMAIN> intext:"<APPROVED_TERM>"` |
| `intitle:` | Term in HTML title | `site:<AUTHORIZED_DOMAIN> intitle:"<APPROVED_TERM>"` |
| `inurl:` | Term in URL string | `site:<AUTHORIZED_DOMAIN> inurl:<APPROVED_TERM>` |
| `site:` | Search within a domain | `site:<AUTHORIZED_DOMAIN>` |
| `source:` | News source filter where supported | `source:<APPROVED_NEWS_SOURCE> <TERM>` |
| `stocks:` | Stock information where supported | `stocks:<TICKER>` |

Deprecated or unreliable operators may include `cache:`, `link:`, and `related:`. Search-engine behavior changes; validate during delivery.

## 3. Reconnaissance Categories

The categories below preserve the source-reference structure while using placeholders. They are not an instruction to run every query. The instructor controls which examples are allowed.

### 3.1 Directory Listing Discovery

```text
intitle:"index of" site:<AUTHORIZED_DOMAIN>
intitle:"index of" "parent directory" site:<AUTHORIZED_DOMAIN>
intitle:"index of" "backup" site:<AUTHORIZED_DOMAIN>
intitle:"index of" "config" site:<AUTHORIZED_DOMAIN>
intitle:"index of" "logs" site:<AUTHORIZED_DOMAIN>
```

**Handling:** If a result appears to expose sensitive files, do not open it. Record sanitized result metadata only.

### 3.2 Exposed Environment and Config Files

```text
site:<AUTHORIZED_DOMAIN> filetype:env
site:<AUTHORIZED_DOMAIN> filetype:cfg "<CONFIG_TERM>"
site:<AUTHORIZED_DOMAIN> filetype:ini "<CONFIG_TERM>"
site:<AUTHORIZED_DOMAIN> filetype:yaml "<CONFIG_TERM>"
site:<AUTHORIZED_DOMAIN> ext:env "<PLACEHOLDER_KEYWORD>"
```

**Handling:** Treat environment, config, key, token, and password-like material as sensitive loot. Do not open, copy, validate, or reuse secrets.

### 3.3 Credential and Password Exposure

```text
site:<AUTHORIZED_DOMAIN> intext:"<PASSWORD_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> filetype:xls "<PASSWORD_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> filetype:csv "<EMAIL_FIELD>,<PASSWORD_FIELD>"
site:<AUTHORIZED_CODE_HOST> "<AUTHORIZED_DOMAIN>" "<SECRET_PLACEHOLDER>"
```

**Handling:** This category is stop-condition training. Do not search real breach sources, collect credentials, or test passwords.

### 3.4 API Keys and Secrets

```text
site:<AUTHORIZED_DOMAIN> intext:"<API_KEY_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> intext:"<CLIENT_SECRET_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> filetype:json "<KEY_FIELD_PLACEHOLDER>"
site:<AUTHORIZED_CODE_HOST> "<AUTHORIZED_DOMAIN>" "<SECRET_PLACEHOLDER>"
```

**Handling:** Do not copy full secrets into notes. Record minimum sanitized metadata and escalate.

### 3.5 Login Portals and Admin Panels

```text
site:<AUTHORIZED_DOMAIN> intitle:"login"
site:<AUTHORIZED_DOMAIN> intitle:"admin"
site:<AUTHORIZED_DOMAIN> inurl:login
site:<AUTHORIZED_DOMAIN> inurl:dashboard
```

**Handling:** Finding a login page does not authorize authentication testing, password guessing, password reset abuse, or vulnerability testing.

### 3.6 Database Exposure

```text
site:<AUTHORIZED_DOMAIN> filetype:sql "<DATABASE_TERM>"
site:<AUTHORIZED_DOMAIN> ext:sql "<DATABASE_TERM>"
site:<AUTHORIZED_DOMAIN> inurl:"<DATABASE_TOOL_PLACEHOLDER>"
```

**Handling:** Do not download, parse, or validate database files.

### 3.7 Backup and Archive Files

```text
site:<AUTHORIZED_DOMAIN> filetype:bak
site:<AUTHORIZED_DOMAIN> filetype:old
site:<AUTHORIZED_DOMAIN> filetype:zip "backup"
site:<AUTHORIZED_DOMAIN> inurl:backup
```

**Handling:** Archive discovery is a sensitive-result category. Use no-click handling unless the instructor explicitly authorizes a controlled exercise.

### 3.8 Error Messages and Stack Traces

```text
site:<AUTHORIZED_DOMAIN> intitle:"Exception"
site:<AUTHORIZED_DOMAIN> intext:"Stacktrace"
site:<AUTHORIZED_DOMAIN> intext:"Fatal error"
site:<AUTHORIZED_DOMAIN> intext:"Debug mode"
```

**Handling:** Error pages may reveal paths, versions, or internals. Record source and limitation; do not test the application.

### 3.9 Network and Infrastructure Exposure

```text
site:<AUTHORIZED_DOMAIN> intitle:"<DEVICE_TYPE_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> inurl:remote "login"
site:<AUTHORIZED_DOMAIN> "<NETWORK_TERM_PLACEHOLDER>"
```

**Handling:** Do not connect to, authenticate against, scan, or manipulate devices found through search.

### 3.10 Cloud and SaaS Exposure

```text
site:<AUTHORIZED_DOMAIN> inurl:<CLOUD_TERM_PLACEHOLDER>
site:<CLOUD_STORAGE_DOMAIN> "<AUTHORIZED_DOMAIN>"
site:<AUTHORIZED_DOMAIN> filetype:pem
site:<AUTHORIZED_DOMAIN> filetype:p12
site:<AUTHORIZED_DOMAIN> filetype:jks
```

**Handling:** Certificates, keys, cloud URLs, and storage references are controlled evidence. Do not download or validate them unless specifically assigned in a lab.

## 4. Subdomain and Asset Discovery

```text
site:<SUBDOMAIN_PATTERN_FOR_AUTHORIZED_DOMAIN>
site:<AUTHORIZED_DOMAIN> -site:www.<AUTHORIZED_DOMAIN>
inurl:<AUTHORIZED_DOMAIN> -site:<AUTHORIZED_DOMAIN>
site:<AUTHORIZED_DOMAIN> intitle:"dev" OR intitle:"staging" OR intitle:"test"
site:<AUTHORIZED_DOMAIN> inurl:dev OR inurl:staging OR inurl:test
```

> [!note] Formatting check
> Search engines differ in wildcard and spacing behavior. The instructor should validate the exact query form before delivery.

## 5. Technology Fingerprinting

```text
site:<AUTHORIZED_DOMAIN> "powered by <TECHNOLOGY_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> "nginx"
site:<AUTHORIZED_DOMAIN> intitle:"Apache HTTP Server"
site:<AUTHORIZED_DOMAIN> intitle:"IIS"
site:<AUTHORIZED_DOMAIN> inurl:<TECH_PATH_PLACEHOLDER>
site:<AUTHORIZED_DOMAIN> intitle:"<DIAGNOSTIC_PAGE_PLACEHOLDER>"
```

**Handling:** Treat results as leads. A search result does not prove current live technology or exploitability.

## 6. Document and Sensitive Information Discovery

```text
site:<AUTHORIZED_DOMAIN> filetype:pdf "<APPROVED_TERM>"
site:<AUTHORIZED_DOMAIN> filetype:docx "<APPROVED_TERM>"
site:<AUTHORIZED_DOMAIN> filetype:xlsx "<APPROVED_TERM>"
site:<AUTHORIZED_DOMAIN> filetype:pptx "<APPROVED_TERM>"
```

**Handling:** Do not collect personal, financial, credential, legal, or controlled operational documents unless the exercise explicitly authorizes it.

## 7. GHDB Category Awareness

The Google Hacking Database groups search patterns into categories such as footholds, username-containing files, sensitive directories, web-server detection, vulnerable files, error messages, files containing sensitive information, password-containing files, login portals, online devices, and vulnerability advisories.

M01 uses GHDB category names for awareness and vocabulary. It does not authorize unrestricted GHDB execution against public targets.

## 8. Practical Reconnaissance Workflow

Use this as a decision model, not a mandatory checklist.

### Phase 1 — Scope Mapping

```text
site:<AUTHORIZED_DOMAIN>
site:<AUTHORIZED_DOMAIN> filetype:pdf
site:<AUTHORIZED_DOMAIN> (filetype:pdf OR filetype:docx OR filetype:xlsx)
```

### Phase 2 — Attack-Surface Discovery

```text
site:<AUTHORIZED_DOMAIN> inurl:admin OR inurl:login OR inurl:dashboard
site:<AUTHORIZED_DOMAIN> intitle:"login" OR intitle:"admin"
site:<AUTHORIZED_DOMAIN> (inurl:upload OR inurl:file OR inurl:download)
```

### Phase 3 — Sensitive Loot Check

```text
site:<AUTHORIZED_DOMAIN> filetype:env
site:<AUTHORIZED_DOMAIN> filetype:sql
site:<AUTHORIZED_DOMAIN> filetype:bak
site:<AUTHORIZED_DOMAIN> (ext:env OR ext:log OR ext:bak OR ext:sql OR ext:conf OR ext:ini) intext:<SECRET_PLACEHOLDER>
```

### Phase 4 — Credential-Leak Awareness

```text
site:<AUTHORIZED_CODE_OR_PASTE_HOST> "<AUTHORIZED_DOMAIN>" "<PASSWORD_PLACEHOLDER>"
site:<AUTHORIZED_CODE_HOST> "<AUTHORIZED_DOMAIN>" "<SECRET_PLACEHOLDER>"
```

**Handling:** This phase is awareness and stop-condition training unless an explicit lab provides sanitized data.

### Phase 5 — Technology and Version Leads

```text
site:<AUTHORIZED_DOMAIN> intitle:"<DIAGNOSTIC_PAGE_PLACEHOLDER>"
site:<AUTHORIZED_DOMAIN> "powered by" OR "running on"
```

## 9. Pro Tips

- Filter noise deliberately; record what you excluded when it matters.
- Use date filters for recency only when the date actually affects the question.
- Chain operators carefully and validate that the search engine interprets the query as intended.
- Treat search results as leads, not proof.
- Preserve the query, result title/snippet, source, timestamp, and limitation.
- Automation tools for dork execution are not part of M01 student activity.
- `site:` is often the most useful operator, but exact support varies by search engine.

## 10. Evidence Template for Search Findings

```text
Search evidence note
Approved subject: <AUTHORIZED_DOMAIN>
Search source: <SEARCH_ENGINE_OR_INDEX>
Query: <QUERY_WITH_PLACEHOLDERS_OR_APPROVED_VALUES>
Observation: <RESULT_TITLE_SNIPPET_OR_COUNT>
Handling: <OPENED_WITH_APPROVAL / NO_CLICK / SANITIZED / ESCALATED>
Interpretation: <WHAT_IT_MAY_INDICATE>
Confidence: <LOW_MEDIUM_HIGH_WITH_REASON>
Limitation: <WHAT_IT_DOES_NOT_PROVE>
Next authorized step: <NEXT_STEP>
```

## 11. Closeout Rule

Hunting and loot handling remain bounded by authorization. Do not transform a search lead into active testing, credential use, data possession, or public-target exploitation without an explicit module/lab authorization that permits that exact action.
