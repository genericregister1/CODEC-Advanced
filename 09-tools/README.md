---
id: DOC-110
title: Repository Tools
type: tools-home
status: draft
version: "0.1.0"
owner: course-owner
audience: [cadre]
export: exclude
last_reviewed: 2026-07-29
tags: []
---
# Repository Tools

## Setup

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux: source .venv/bin/activate
pip install -e .
```

## Commands

```bash
python 09-tools/validate_vault.py
python 09-tools/export_student_package.py --profile standard
python 09-tools/scaffold_course.py --target ../new-course-vault
```

Presentation tools are documented in [[presentations/README]].
