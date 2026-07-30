# Presentation

`slides.md` is the authoritative student-safe reveal.js source. `speaker-notes.md` is cadre-only.

## Preview Locally

```bash
cd ../../../09-tools/presentations
npm install
python build_presentations.py --module {{module-id}} --profile standalone-cadre
python -m http.server 8000 --directory ../../../dist/presentations
```

## Import Package

```bash
python build_presentations.py --module {{module-id}} --profile app-import
```

The ZIP is written under `dist/presentations/app-import`.
