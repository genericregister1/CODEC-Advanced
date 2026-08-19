---
id: EXT-004-STUDENT
title: EXT-004 Building Custom Wordlists Student Quickstart
type: course-extension-student-quickstart
status: validated
version: "1.0.0"
owner: TCOD
audience: [student]
export: include
last_reviewed: 2026-08-18
tags: [course-extension, wordlists, osint, enumeration, authorized-assessment, student]
extension: EXT-004-building-custom-wordlists
delivery_required: false
student_self_study: true
student_export_depth: standalone
presentation_required: false
sensitivity: standard
student_execution_boundary: approved-course-scope
cadre_controlled_components: 
  - breach-data-processing
  - authentication-attack-workflows
reviewers:
  - technical-reviewer
  - instructional-reviewer
approved_by: TCOD
release_date: 2026-08-18
---

# EXT-004 — Building Custom Wordlists

## How to Use This Extension

This extension may or may not be delivered live. It is still included in the student package as a standalone self-study guide for approved lab, cyber-range, or explicitly authorized environments.

Do not treat optional extension material as authorization to test public systems, production services, third-party infrastructure, personal accounts, real credentials, customer data, or unassigned networks. Replace placeholders only with instructor-approved or rules-of-engagement-approved values, and stop if scope, identity, routing, data handling, or monitoring expectations are unclear.

> [!important] Student package standard
> Course extensions are optional for live delivery but intentionally detailed for student export. Use this guide as post-course reference material only inside approved environments and with the same evidence, cleanup, and authorization discipline used during the course.

**Tools covered:** shell text processing, Python wordlist builders, CeWL, SecLists, rule-based transformation concepts, and manual seed curation  
**Manual focus:** theory, safe data gathering, target-aware wordlist construction, normalization, mutation, deduplication, validation, evidence handling, and benign lab examples  
**Expected operator platform:** Kali/Linux, WSL, macOS, or Windows with PowerShell/Python where approved  
**Related course extensions:** 

> [!warning] Authorized-use boundary
> Custom wordlists are dual-use assessment artifacts. Use them only inside an authorized lab, approved engagement, or defensive validation exercise. This course extension explains how to build, normalize, and maintain wordlists, but it does not provide live credential-attack workflows, login attack commands, credential stuffing procedures, evasion guidance, or instructions for acquiring stolen data.

> [!important] Benign example dataset
> Practical examples in this course extension use a football-themed demonstration dataset. Replace example terms only with lab-approved, synthetic, or explicitly authorized data. Do not collect personal information, employee details, breach data, or customer data unless the rules of engagement explicitly permit it and the data-handling plan is approved.

---

## Where this course extension fits

Wordlists appear throughout penetration testing and defensive assessment work. They support web content discovery, username format testing, password-audit preparation, naming-convention analysis, internal application testing, and lab exercises. Generic lists are useful, but they often miss organization-specific terms such as product names, acronyms, office locations, project names, internal brands, seasonal references, department names, or local language variants.

A custom wordlist should answer a defined assessment question. For example, a web assessment may need a content-discovery list based on the target's technology and naming patterns, while an internal Active Directory review may need a controlled list of expected username formats or lab-specific seed terms. The goal is not to create the largest possible list. The goal is to create a relevant, explainable, deduplicated, and scoped list that improves coverage without creating unnecessary noise.

This course extension is intentionally focused on **building and managing wordlists**, not using them against real authentication systems. Any authentication testing must be governed by a separate lab guide or written rules of engagement.

---

## Core concepts

### What is a wordlist?

A wordlist is a structured set of candidate strings. Depending on the assessment, candidate strings may represent:

- directory or file names;
- API route words;
- usernames;
- subdomain labels;
- application-specific keywords;
- company/project terminology;
- lab password-audit candidates;
- fuzzing tokens;
- test data values.

The same construction principles apply across these categories: collect seed terms, normalize them, transform them carefully, deduplicate them, remove unsafe or irrelevant entries, and document the source and purpose of the final list.

### Generic vs. custom wordlists

| Wordlist type | Strength | Weakness |
|---|---|---|
| Generic public list | Quick start, broad coverage, well-known structure | May be noisy, irrelevant, stale, or too large |
| Target-aware custom list | More relevant to the environment and scenario | Requires manual curation and data handling |
| Hybrid list | Combines baseline coverage with local context | Can grow too quickly if transformations are uncontrolled |
| Lab-generated list | Safe for teaching and repeatability | May not reflect real-world naming behavior |

### Why custom wordlists matter

Custom wordlists are useful because real environments are not random. Organizations reuse names, abbreviations, languages, seasons, office codes, product names, mascot names, project labels, legacy application names, and predictable formatting. A controlled custom list can reduce guesswork and improve assessment quality.

Good custom lists also improve reporting. Instead of saying that a tool used an arbitrary generic list, the tester can explain that the list was built from approved sources, normalized consistently, deduplicated, and scoped to the assessment objective.

---

## Safe operating model

Use this model for course and engagement work:

1. Define the assessment objective.
2. Identify permitted data sources.
3. Collect only the minimum seed terms needed.
4. Normalize formatting.
5. Generate controlled variants.
6. Deduplicate and sort.
7. Remove unsafe, irrelevant, or sensitive entries.
8. Validate sample quality manually.
9. Record sources and transformation logic.
10. Store final wordlists as assessment artifacts.

> [!warning] Tool-assisted generation is not a replacement for methodology
> Automated wordlist generation is fast and helpful, but it is not a substitute for manual reasoning. Generated lists can be too broad, too narrow, biased toward noisy patterns, or polluted with sensitive information. Treat automated output as a draft. Review, reduce, and document it before use.

---

## Wordlist planning questions

Before building a list, answer these questions:

| Question | Why it matters |
|---|---|
| What is the list for? | Content discovery, username testing, lab password audit, subdomain discovery, or another objective |
| What sources are approved? | Prevents uncontrolled OSINT or sensitive-data collection |
| What language is expected? | Local language, English, mixed names, abbreviations, internal terms |
| What length is realistic? | Avoids enormous candidate sets that create noise |
| What transformations are allowed? | Keeps mutations controlled and explainable |
| What must be excluded? | Personal data, secrets, restricted terms, customer data, out-of-scope brands |
| How will the list be stored? | Wordlists may become sensitive assessment artifacts |
| How will the list be reviewed? | Prevents accidental inclusion of unsafe data |

---

## Data sources for custom wordlists

### Safe and common seed sources

For professional work, use only sources approved by the rules of engagement. Common safe categories include:

| Source category | Example terms | Notes |
|---|---|---|
| Public website content | product names, departments, technologies | Use only if public collection is in scope |
| Public documentation | service names, product names, acronyms | Good for application and content discovery |
| Approved internal docs | internal app names, OU names, naming standards | Often sensitive; store output as evidence |
| DNS and asset inventory | host naming patterns, subdomain words | Use approved exports where possible |
| Application routes | known page names, API nouns | Useful for content discovery |
| Technology stack | framework terms, common route names | Combine with generic lists carefully |
| Synthetic lab scenario | fictional names, teams, cities, products | Best for training exercises |

### OSINT data

OSINT may help identify company-specific vocabulary, public brands, product families, executive themes, job titles, technology stack, office locations, and naming patterns. In this course extension, OSINT is treated as a **conceptual source category**. Do not scrape, crawl, or collect from a real target unless the rules of engagement explicitly allow it.

Safe OSINT discussion topics:

- what public language the organization uses;
- which product or service names appear repeatedly;
- which acronyms or abbreviations are common;
- whether the organization uses regional spelling or local language;
- whether project names, event names, or campaign names appear in approved materials.

### Breach data

Breach data is high-risk and may include stolen credentials, personal information, private email addresses, or regulated data. This course extension does not provide procedures for finding, downloading, purchasing, processing, or using breach data.

```text
Breach-derived intelligence may be discussed as a legal, ethical, and defensive concept. Do not use real leaked credentials or personal data in student exercises. Use synthetic datasets when teaching patterns.
```

---

## Wordlist categories

### Content-discovery wordlists

Used to discover web paths, files, endpoints, API nouns, static resources, backup names, and application-specific routes. These lists usually benefit from:

- lowercase variants;
- technology-specific terms;
- plural and singular forms;
- common extensions where applicable;
- product and project names;
- environment terms such as `dev`, `test`, `stage`, and `prod`.

### Username-format wordlists

Used to model possible account naming conventions in lab or approved defensive validation. These lists usually contain patterns rather than passwords:

- `first.last`;
- `flast`;
- `firstl`;
- `firstname.lastname`;
- department or service-account formats;
- lab-only sample identities.

> [!warning] Username data sensitivity
> Usernames can be sensitive. Even without passwords, lists of users can reveal staffing, departments, privileged roles, and internal naming conventions.

### Password-audit candidate lists

Used only in approved password-audit contexts, usually against offline authorized test material or synthetic lab hashes. These lists may combine general words with controlled transformations.

This course extension uses benign football-themed examples to demonstrate construction logic. It does not include commands for online password attacks, credential stuffing, or authentication spraying.

### Subdomain and host-naming lists

Used to model hostnames or DNS labels:

- environment names: `dev`, `test`, `stage`, `prod`;
- service names: `mail`, `vpn`, `sso`, `portal`;
- location codes;
- application names;
- team or department abbreviations.

### Fuzzing and payload lists

Fuzzing lists are specialized and can create operational noise. Use existing curated lists where possible and keep custom additions tied to the application being tested.

---

## Recommended folders

```text
C:\Engagements\<Client>\Tools\05-wordlists\
  scripts\
  seeds\
  rules\
  generated\
  review\
  README-wordlist-sources.md

C:\Engagements\<Client>\Evidence\05-wordlists\
  00-sources\
  01-normalized\
  02-generated\
  03-reviewed\
  04-final\
  wordlist-build-log.md
```

Linux-style equivalent:

```text
engagements/<client>/tools/05-wordlists/
  scripts/
  seeds/
  rules/
  generated/
  review/
  README-wordlist-sources.md

engagements/<client>/evidence/05-wordlists/
  00-sources/
  01-normalized/
  02-generated/
  03-reviewed/
  04-final/
  wordlist-build-log.md
```

Recommended build log fields:

```text
Wordlist name:
Purpose:
Assessment scope:
Approved sources:
Source collection date:
Normalization steps:
Transformation steps:
Exclusion rules:
Line count before review:
Line count after review:
Reviewer:
Final SHA256:
Storage location:
```

---

## Benign lab dataset

The following examples use a football-themed seed list. This is a safe teaching substitute for real target-specific terms.

Create a seed file:

```bash
cat > football-seeds.txt <<'EOF'
Arsenal
Aston Villa
Bournemouth
Brentford
Brighton
Chelsea
Crystal Palace
Everton
Fulham
Liverpool
Manchester City
Manchester United
Newcastle United
Nottingham Forest
Tottenham Hotspur
West Ham United
Wolverhampton Wanderers
Premier League
Football Club
Stadium
Manager
Captain
Season
Fixture
Derby
EOF
```

Powershell version:
```powershell
@'
Arsenal
Aston Villa
Bournemouth
Brentford
Brighton
Chelsea
Crystal Palace
Everton
Fulham
Liverpool
Manchester City
Manchester United
Newcastle United
Nottingham Forest
Tottenham Hotspur
West Ham United
Wolverhampton Wanderers
Premier League
Football Club
Stadium
Manager
Captain
Season
Fixture
Derby
'@ | Set-Content football-seeds.txt
```

> [!note] Demo data
> This list is a training seed dataset, not a claim about the current league table or season composition. The goal is to demonstrate transformation logic with benign words.

---

## Normalization workflow

Normalization turns inconsistent input into predictable candidate terms. Common normalization steps include:

- remove leading and trailing spaces;
- convert curly quotes or unusual characters where needed;
- convert to lowercase for content-discovery lists;
- remove duplicates;
- remove blank lines;
- remove entries outside length limits;
- review for sensitive or irrelevant content.

### Bash normalization example

```bash
cat football-seeds.txt \
  | tr '[:upper:]' '[:lower:]' \
  | sed 's/[[:space:]]\+/ /g' \
  | sed 's/^ //; s/ $//' \
  | sed '/^$/d' \
  | sort -u \
  > football-normalized.txt
```

Check counts:

```bash
wc -l football-seeds.txt football-normalized.txt
```

Review sample output:

```bash
head football-normalized.txt
```

### PowerShell normalization example

```powershell
Get-Content .\football-seeds.txt |
  ForEach-Object { $_.Trim().ToLower() } |
  Where-Object { $_ -ne "" } |
  Sort-Object -Unique |
  Set-Content .\football-normalized.txt
```

---

## Controlled transformations

Transformations create useful variants from seed terms. Keep transformations small and explainable. Large uncontrolled mutations create noise and can make a list harder to defend in a report.

Common safe transformations for lab examples:

| Transformation | Example |
|---|---|
| lowercase | `Manchester City` → `manchester city` |
| remove spaces | `manchester city` → `manchestercity` |
| hyphenate | `manchester city` → `manchester-city` |
| underscore | `manchester city` → `manchester_city` |
| title case | `manchester city` → `Manchester City` |
| abbreviate words | `manchester city` → `mc` |
| append benign season marker | `arsenal` → `arsenal2026` |
| prepend benign prefix | `club` + `arsenal` → `clubarsenal` |

Avoid uncontrolled transformations such as every possible symbol, every number range, or huge combinatorial patterns unless a lab specifically requires it.

---

## Python wordlist builder

This Python script takes a seed list and produces controlled variants. It is intentionally generic and uses the football-themed dataset.

Save as `build_wordlist.py`:

```python
#!/usr/bin/env python3
"""
Course-safe custom wordlist builder.

Purpose:
- Demonstrate normalization and controlled transformations.
- Use benign football-themed seed terms.
- Avoid live credential testing or target-specific sensitive data.
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path


def normalize(value: str) -> str:
    value = value.strip()
    value = re.sub(r"\s+", " ", value)
    return value


def compact(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", value)


def acronym(value: str) -> str:
    words = re.findall(r"[A-Za-z0-9]+", value)
    return "".join(word[0] for word in words if word).lower()


def variants(seed: str, years: list[str]) -> set[str]:
    base = normalize(seed)
    if not base:
        return set()

    lower = base.lower()
    no_space = compact(lower)
    hyphen = re.sub(r"\s+", "-", lower)
    underscore = re.sub(r"\s+", "_", lower)
    title = base.title()
    acro = acronym(base)

    generated = {
        base,
        lower,
        title,
        no_space,
        hyphen,
        underscore,
    }

    if acro and len(acro) >= 2:
        generated.add(acro)

    for year in years:
        generated.add(f"{no_space}{year}")
        generated.add(f"{hyphen}-{year}")
        generated.add(f"{underscore}_{year}")

    return {item for item in generated if 3 <= len(item) <= 40}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(8192), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a small custom wordlist from benign seed terms.")
    parser.add_argument("--input", required=True, help="Seed word file")
    parser.add_argument("--output", required=True, help="Output wordlist file")
    parser.add_argument("--years", default="2024,2025,2026", help="Comma-separated benign year markers")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    years = [item.strip() for item in args.years.split(",") if item.strip()]

    all_words: set[str] = set()
    for line in input_path.read_text(encoding="utf-8", errors="ignore").splitlines():
        all_words.update(variants(line, years))

    output_path.write_text("\n".join(sorted(all_words)) + "\n", encoding="utf-8")

    print(f"Input: {input_path}")
    print(f"Output: {output_path}")
    print(f"Entries: {len(all_words)}")
    print(f"SHA256: {sha256_file(output_path)}")


if __name__ == "__main__":
    main()
```

Run it against the benign seed file:

```bash
python3 build_wordlist.py --input football-seeds.txt --output football-custom.txt --years 2024,2025,2026
```

Review the output:

```bash
wc -l football-custom.txt
tail football-custom.txt
sha256sum football-custom.txt
```

Expected evidence note:

```text
Generated a benign football-themed custom wordlist from instructor-provided seed terms. The list was normalized, deduplicated, reviewed, and hashed. No real target, employee, personal, breach-derived, or customer data was used.
```

---

## Bash mini-builder

For smaller lists, shell pipelines are enough.

```bash
cat football-seeds.txt \
  | awk '{print; gsub(/ /, ""); print;}' \
  | tr '[:upper:]' '[:lower:]' \
  | sed '/^$/d' \
  | sort -u \
  > football-mini.txt
```

Add a small set of benign year variants:

```bash
while read -r word; do
  echo "$word"
  echo "${word}2024"
  echo "${word}2025"
  echo "${word}2026"
done < football-mini.txt | sort -u > football-mini-years.txt
```

Hash the output:

```bash
sha256sum football-mini-years.txt
```

---

## Python wordlist quality checker

Before using a generated list, check basic quality: duplicates, length distribution, suspicious long lines, blanks, and total size.

Save as `wordlist_quality.py`:

```python
#!/usr/bin/env python3
"""Simple course-safe wordlist quality checker."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Review basic wordlist quality metrics.")
    parser.add_argument("wordlist", help="Wordlist file to review")
    args = parser.parse_args()

    path = Path(args.wordlist)
    lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    stripped = [line.strip() for line in lines]
    non_empty = [line for line in stripped if line]
    unique = set(non_empty)

    lengths = Counter(len(line) for line in non_empty)
    duplicates = len(non_empty) - len(unique)

    print(f"File: {path}")
    print(f"Raw lines: {len(lines)}")
    print(f"Non-empty lines: {len(non_empty)}")
    print(f"Unique entries: {len(unique)}")
    print(f"Duplicate entries: {duplicates}")
    print("Length distribution:")
    for length, count in sorted(lengths.items()):
        print(f"  {length:>2}: {count}")

    print("\nVery long entries for review:")
    for item in sorted(unique, key=len, reverse=True)[:10]:
        if len(item) > 30:
            print(f"  {item}")


if __name__ == "__main__":
    main()
```

Run:

```bash
python3 wordlist_quality.py football-custom.txt
```

---

## Manual review checklist

Use this checklist before finalizing a custom wordlist:

- [ ] The assessment objective is defined.
- [ ] All data sources are approved.
- [ ] No real leaked credentials are included.
- [ ] No unnecessary personal data is included.
- [ ] Blank lines are removed.
- [ ] Duplicates are removed.
- [ ] Terms are within reasonable length limits.
- [ ] Transformations are documented.
- [ ] Final line count is recorded.
- [ ] Final file hash is recorded.
- [ ] Final list is stored in the approved evidence location.

---

## Tooling overview

### SecLists

SecLists is a widely used collection of lists for security assessments, including usernames, passwords, URLs, fuzzing payloads, and other categories. Use it as a reference and baseline, but avoid blindly using large lists without scoping and review.

Course-safe use:

- compare your custom list against known generic categories;
- use small, relevant subsets;
- avoid copying irrelevant payload categories into a targeted list;
- document which list was used and why.

### CeWL

CeWL is a custom wordlist generator that spiders a given URL to extract words. It can be useful when website crawling is explicitly authorized, but it should not be run against real targets without permission. The Debian manpage describes CeWL as a Ruby app that spiders a URL to a specified depth and returns words that can be used in wordlists.

CeWL is shipped with Kali Linux distribution, check the installed version `which cewl`; if not installed run:

```
sudo apt install cewl
```

Course-safe example target:

```bash
cewl https://example.org --depth 1 --min_word_length 5 --write example-cewl.txt
```

View the result:

```
cat example-cewl.txt
```

> [!warning] Crawling requires authorization
> Do not point crawlers at a real organization unless crawling is explicitly approved. Even read-only crawling can create logs, traffic, alerts, or policy violations.

### John the Ripper rules

John the Ripper supports word mangling rules that transform input words into candidate variations. 

Word mangling (also called **wordlist rules**) in **John the Ripper (JtR)** lets you transform words from a dictionary into many likely password variations automatically. Instead of manually creating entries like `password1`, `Password!`, `P@ssword`, etc., John generates them on the fly.

#### Basic usage

If your `john.conf` (or `john.ini` on Windows) defines rules, enable them with:

```bash
john --wordlist=rockyou.txt --rules hashes.txt
```

Or specify a particular rule set:

```bash
john --wordlist=rockyou.txt --rules=Wordlist hashes.txt
```

Common built-in rule names include:

- `Wordlist`
- `Single`
- `Extra`
- `Jumbo` (available in Jumbo builds)

To see which rule sections exist:

```bash
john --list=rules
```

---

#### Preview what the rules generate

You can inspect the mangled words without cracking anything:

```bash
john --wordlist=rockyou.txt --rules --stdout
```

Limit the output:

```bash
john --wordlist=rockyou.txt --rules --stdout=20
```

Example output:

```text
password
Password
password1
password123
Password1
PASSWORD
password!
...
```



---

#### Creating your own rules

Rules are stored in `john.conf`.

Example:

```text
[List.Rules:MyRules]
c
$1
$!
```

Then run:

```bash
john --wordlist=words.txt --rules=MyRules hashes.txt
```

Here:

- `c` → capitalize first letter
- `$1` → append `1`
- `$!` → append `!`

---

### Common rule commands

Some useful transformations include:

|Rule|Effect|Example|
|---|---|---|
|`l`|lowercase|`Password` → `password`|
|`u`|uppercase|`password` → `PASSWORD`|
|`c`|capitalize|`password` → `Password`|
|`r`|reverse|`password` → `drowssap`|
|`$x`|append character|`password` → `password1`|
|`^x`|prepend character|`password` → `1password`|
|`d`|duplicate word|`pass` → `passpass`|

Rules can be chained together. For example:

```text
[List.Rules:Example]
c$1$!
```
Transforms:

```
password
```

into

```
Password1!
```

### hashcat rules

hashcat also supports rule-based transformations over wordlists. The hashcat wiki documents rule-based transformations as a major attack mode. 

Hashcat uses **rule files** (`.rule`) to mangle words from a dictionary, similar to John the Ripper, but the syntax is different. Rule files contain one transformation per line, and Hashcat applies each rule to every word in the wordlist.

#### Basic usage

Run a wordlist attack with a rule:

```bash
hashcat -m <hash-mode> -a 0 hashes.txt rockyou.txt -r rules/best64.rule
```

For example, for NTLM hashes:

```bash
hashcat -m 1000 -a 0 hashes.txt rockyou.txt -r rules/best64.rule
```

You can apply multiple rule files:

```bash
hashcat -m 1000 -a 0 hashes.txt rockyou.txt \
-r rules/best64.rule \
-r rules/d3ad0ne.rule
```

---

## Common rule files

Hashcat ships with several well-known rule sets:

|Rule|Description|
|---|---|
|`best64.rule`|Small, fast, high-success rule set|
|`rockyou-30000.rule`|Large rule set tuned for RockYou|
|`dive.rule`|Aggressive mutations|
|`T0XlC.rule`|Large collection of realistic transformations|
|`OneRuleToRuleThemAll.rule`|Very large, community-developed rule set|
|`Incisive-leetspeak.rule`|Leetspeak substitutions|

---

#### Testing rules

Preview the generated candidates without cracking:

```bash
hashcat --stdout rockyou.txt -r rules/best64.rule
```

Show only the first few:

```bash
hashcat --stdout rockyou.txt -r rules/best64.rule | head
```

Example:

Input:

```
password
```

Output:

```
password
Password
password1
Password1
password!
PASSWORD
...
```

---

#### Writing your own rules

Each line is one rule.

Example (`my.rule`):

```
c
$1
$!
```

Run it:

```bash
hashcat --stdout words.txt -r my.rule
```
For input:

```
password
```
Output:

```
Password
password1
password!
```

---

## Common rule commands

|Rule|Meaning|Example|
|---|---|---|
|`l`|lowercase|`PASSWORD` → `password`|
|`u`|uppercase|`password` → `PASSWORD`|
|`c`|capitalize|`password` → `Password`|
|`C`|lowercase first, uppercase rest|`password` → `pASSWORD`|
|`r`|reverse|`password` → `drowssap`|
|`d`|duplicate|`pass` → `passpass`|
|`f`|reflect|`pass` → `passssap`|
|`$1`|append `1`|`password1`|
|`^1`|prepend `1`|`1password`|
|`T0`|toggle case of first character|`Password` ↔ `password`|

Rules can be chained:

```
c$1$!
```
produces:

```
Password1!
```

---

## Finding available rules

On most Linux installations:

```bash
ls rules/
```

or

```bash
find /usr/share/hashcat/rules -name "*.rule"
```

---

### Hashcat vs. John the Ripper

|Feature|John|Hashcat|
|---|---|---|
|Rule syntax|More expressive and complex|Simpler and optimized for GPU use|
|Built-in rules|`Wordlist`, `Single`, `Extra`, etc.|External `.rule` files|
|Preview|`john --stdout --rules`|`hashcat --stdout -r`|
|Performance|Good on CPU|Optimized for GPU acceleration|

For both tools, a good workflow is to start with a small, high-quality rule set like `best64.rule` (Hashcat) or `Wordlist` (John), evaluate the results, and only then move to larger rule sets if needed, as larger rule sets can increase the number of candidates by orders of magnitude and significantly extend cracking time. Use these tools only on password hashes you own or are explicitly authorized to audit.


### Crunch and exhaustive generators

Tools that generate every possible combination can produce extremely large lists. They are often noisy, resource-heavy, and hard to justify in a targeted professional assessment.

Use exhaustive generation only in tightly controlled labs where the purpose is to teach search-space growth and complexity.

---

## Example: building a web content-discovery list

Objective:

```text
Build a small list of football-themed web content terms for a lab application.
```

Seed terms:

```text
club
team
fixture
fixtures
match
matches
player
players
manager
stadium
season
league
standings
news
academy
shop
tickets
```

Normalize:

```bash
sort -u web-football-seeds.txt > web-football-normalized.txt
```

Add common lab-safe route variants:

```bash
while read -r word; do
  echo "$word"
  echo "${word}s"
  echo "${word}-old"
  echo "${word}-backup"
  echo "${word}-dev"
done < web-football-normalized.txt | sort -u > web-football-routes.txt
```

Review:

```bash
wc -l web-football-routes.txt
head web-football-routes.txt
```

Evidence note:

```text
Created a small football-themed route list for lab web content discovery. The list contains generic route nouns and benign environment suffixes. No target-specific data or credentials are included.
```

---

## Example: username-format generation with synthetic names

Objective:

```text
Demonstrate username-format logic with synthetic identities.
```

Create `synthetic-people.csv`:

```csv
first,last
Alex,Keeper
Sam,Striker
Robin,Midfield
Taylor,Defender
Jordan,Winger
```

Save as `make_usernames.py`:

```python
#!/usr/bin/env python3
"""Generate lab-only username formats from synthetic names."""

from __future__ import annotations

import csv
from pathlib import Path

INPUT = Path("synthetic-people.csv")
OUTPUT = Path("synthetic-usernames.txt")

formats = set()

with INPUT.open(newline="", encoding="utf-8") as handle:
    reader = csv.DictReader(handle)
    for row in reader:
        first = row["first"].strip().lower()
        last = row["last"].strip().lower()
        if not first or not last:
            continue
        formats.add(f"{first}.{last}")
        formats.add(f"{first[0]}{last}")
        formats.add(f"{first}{last[0]}")
        formats.add(f"{last}.{first}")

OUTPUT.write_text("\n".join(sorted(formats)) + "\n", encoding="utf-8")
print(f"Wrote {len(formats)} synthetic usernames to {OUTPUT}")
```

Run:

```bash
python3 make_usernames.py
```

> [!warning] Use synthetic identity data in training
> Do not use real employee names or personal data in student exercises unless the course environment is explicitly designed and approved for that use.

---

## Example: exclusion filtering

Sometimes the most important step is removing entries. Create an exclusion list:

```text
password
admin
secret
private
confidential
```

Filter entries:

```bash
grep -v -i -f exclusions.txt football-custom.txt > football-custom-reviewed.txt
```

Record why exclusions were applied:

```text
Removed terms that create poor training behavior, are too generic, or could encourage unsafe assumptions in student exercises.
```

---

## Evidence handling

Treat wordlists as assessment artifacts. A wordlist can reveal target vocabulary, internal naming conventions, possible usernames, products, departments, technologies, and test strategy.

Recommended evidence fields:

```text
Wordlist file:
Purpose:
Approved source files:
Generation script:
Transformation logic:
Reviewer:
Line count:
SHA256:
Storage location:
Use restrictions:
```

Hash the final wordlist:

```bash
sha256sum football-custom-reviewed.txt > football-custom-reviewed.sha256
```

PowerShell equivalent:

```powershell
Get-FileHash .\football-custom-reviewed.txt -Algorithm SHA256
```

---

## Reporting guidance

Good report language:

```text
A custom wordlist was generated from approved lab seed terms to support controlled content-discovery testing. The list was normalized, deduplicated, reviewed, and hashed before use. No real personal data, credentials, breach data, or customer data were included.
```

For real assessments, prefer language such as:

```text
The assessment used a scoped custom wordlist derived from approved public and client-provided terminology. The wordlist was used only for the approved test objective, and raw source material was retained as sensitive assessment evidence.
```

Avoid:

```text
We made a huge list from everything we could find online.
```

---

## Quality control and list hygiene

A useful wordlist should be:

- relevant to the objective;
- small enough to justify;
- deduplicated;
- reviewed manually;
- documented;
- stored safely;
- reproducible from saved sources and scripts.

A poor wordlist is usually:

- too large;
- full of duplicates;
- unrelated to the target;
- polluted with sensitive personal data;
- generated without a clear objective;
- impossible to reproduce;
- used without review.

---

## Common mistakes

| Mistake | Impact | Better approach |
|---|---|---|
| Generating millions of candidates without purpose | Noise and resource waste | Start small and expand only when justified |
| Using real personal data in training | Privacy and ethics issue | Use synthetic data |
| Failing to deduplicate | Slower testing and messy evidence | Sort and unique the list |
| Mixing categories | Hard to explain results | Keep content, username, and password-audit lists separate |
| Not recording sources | Poor report defensibility | Maintain `README-wordlist-sources.md` |
| Using breach data casually | Legal and ethical risk | Treat as restricted and conceptual unless approved |
| Reporting raw wordlist contents unnecessarily | Sensitive data exposure | Report methodology and summary metrics |

---

## Mini reference: useful text-processing commands

Count lines:

```bash
wc -l list.txt
```

Sort and deduplicate:

```bash
sort -u list.txt > list.unique.txt
```

Lowercase:

```bash
tr '[:upper:]' '[:lower:]' < list.txt > list.lower.txt
```

Remove blank lines:

```bash
sed '/^$/d' list.txt > list.noblanks.txt
```

Keep entries between 4 and 24 characters:

```bash
awk 'length($0) >= 4 && length($0) <= 24' list.txt > list.length-filtered.txt
```

Find duplicates:

```bash
sort list.txt | uniq -d
```

Compare two lists:

```bash
comm -12 <(sort list-a.txt) <(sort list-b.txt)
```

Remove entries found in another file:

```bash
grep -v -x -f remove-these.txt input.txt > output.txt
```

---

## Mermaid overview

```mermaid
flowchart TD
    A[Define assessment objective] --> B[Identify approved sources]
    B --> C[Collect seed terms]
    C --> D[Normalize]
    D --> E[Generate controlled variants]
    E --> F[Deduplicate and filter]
    F --> G[Manual review]
    G --> H[Hash and document]
    H --> I[Store as assessment artifact]

    B --> J{Sensitive source?}
    J -- Yes --> K[Reviewer boundary / legal approval]
    J -- No --> C
    K --> C

    E --> L{Too many candidates?}
    L -- Yes --> M[Reduce transformations]
    L -- No --> F
```

---

## Student exercise: football-themed list

Objective:

```text
Create a small, documented custom wordlist from benign football-themed seed terms.
```

Deliverables:

- `football-seeds.txt`
- `football-normalized.txt`
- `football-custom.txt`
- `football-custom-reviewed.txt`
- `football-custom-reviewed.sha256`
- `wordlist-build-log.md`

Validation questions:

1. What was the purpose of the wordlist?
2. Which seed sources were used?
3. Which transformations were applied?
4. How many entries existed before and after review?
5. What was removed and why?
6. What is the SHA256 hash of the final list?
7. Would this process be appropriate for real target data without ROE approval?

Expected answer to question 7:

```text
No. Real target data requires explicit authorization, source approval, and evidence-handling rules. Training exercises should use synthetic or benign data.
```

---

## Sources

- SecLists official repository: https://github.com/danielmiessler/SecLists
- SecLists documentation: https://seclists.dev/
- CeWL Debian manpage: https://manpages.debian.org/unstable/cewl/cewl.1.en.html
- hashcat rule-based attack documentation: https://hashcat.net/wiki/doku.php?id=rule_based_attack
- John the Ripper word mangling rules documentation: https://www.openwall.com/john/doc/RULES.shtml
- John the Ripper configuration documentation: https://www.openwall.com/john/doc/CONFIG.shtml
- LOLBAS project: https://lolbas-project.github.io/

---
