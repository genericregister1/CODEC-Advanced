---
id: S01-DOC-206
title: Representative Archive Artifacts
type: scenario-artifact-samples
status: in-review
version: "1.0.1"
owner: course-owner
audience:
- cadre
- range-reference
export: exclude
last_reviewed: 2026-11-29
tags:
- S01
- artifacts
- archive
- samples
scenario: S01
---

# Representative Archive Artifacts

These are representative in-world artifacts for the archive corpus. They are suitable as templates or seed guidance for the external content-generation package. They are not meant to replace the full generated corpus.

> [!note] Language model
> In-world artifact excerpts use Slovak-style municipal language. Course-control summaries remain in English for international cadre review.

## Artifact naming convention

Recommended pattern:

```text
YYYY_TYP_AGENDA_SHORT-DESCRIPTION_SEQ.ext
```

Examples:

```text
2025_OBJ_ROZHLAS_servis-i-oto_014.pdf
2025_DFA_UTRADIO_udrzba-rozhlasu_031.pdf
2025_ZAZ_STAROSTA_poznamka-logistika_006.pdf
2025_DOD_LOG_prepravne-polozky_012.pdf
2025_INV_ELEKTRO_komponenty-sklad_044.pdf
```

## Sample artifact set

| Sample ID | Tier | Type | Suggested title | Purpose |
|---|---|---|---|---|
| S01-ARCH-S01 | 1 | Council agenda | Program zasadnutia OZ — bežná agenda | Noise and municipal realism. |
| S01-ARCH-S02 | 1 | Attendance report | Mesačná dochádzka zamestnancov | Background staff realism. |
| S01-ARCH-S03 | 1 | Public-address announcement | Hlásenie obecného rozhlasu — kultúrna akcia | Supports radio/culture context. |
| S01-ARCH-S04 | 2 | Maintenance record | Servis systému i-OTO — UTRadio s.r.o. | Links radio system, vendor, and maintenance trail. |
| S01-ARCH-S05 | 2 | Purchase order | Neštandardná objednávka drobnej elektroniky | Starts FPV/electronics pattern. |
| S01-ARCH-S06 | 2 | Payment memo | Úhrada mimo bežný schvaľovací cyklus | Suggests mayor-driven pressure. |
| S01-ARCH-S07 | 2 | Logistics note | Prevzatie zásielky bez riadneho skladu | Shows unusual delivery handling. |
| S01-ARCH-S08 | 2 | Forwarded email | Poznámka: kontakt „nina.d“ | Introduces ambiguous `nina.d`. |
| S01-ARCH-S09 | 3 | Mayor office note | Dohoda o technickej podpore mimo evidencie | Stronger mayor involvement. |
| S01-ARCH-S10 | 3 | Procurement bundle | Súhrn komponentov pre FPV dielňu | Supports drone-factory conclusion. |
| S01-ARCH-S11 | 3 | Location hint | Preberací protokol — sklad mimo obce | Supports final-objective location/access context. |
| S01-ARCH-S12 | 3 | Credential/access note | Údržbový prístup pre bezpečnostné systémy | Supports final-objective cyber-access context. |

## Example in-world excerpts

### S01-ARCH-S04 — Servis systému i-OTO

**Slovak-style excerpt:**

Predmet: Plánovaná údržba systému i-OTO — obecný rozhlas  
Dodávateľ: UTRadio s.r.o.

Dňa 14.05.2025 bola vykonaná kontrola dostupnosti ovládacieho prvku rozhlasu, overenie prehrávania zvukových súborov a kontrola lokálneho ovládania zariadenia. Zariadenie zostáva v správe obce, vzdialený zásah je možný len po schválení zodpovednou osobou.

> [!summary] English control summary
> Benign maintenance record that links UTRadio s.r.o., the i-OTO system, and municipal radio operations.

### S01-ARCH-S06 — Úhrada mimo bežný cyklus

**Slovak-style excerpt:**

Poznámka k úhrade: Starosta požiadal o spracovanie mimo štandardného poradia z dôvodu „operatívnej potreby“. Položky sú vedené ako technický materiál pre údržbu, ale popis v prílohe nie je dostatočne konkrétny.

> [!summary] English control summary
> Suspicious payment memo. It should not prove the mayor's guilt alone, but contributes to a pattern.

### S01-ARCH-S08 — Kontakt „nina.d“

**Slovak-style excerpt:**

Prosím neposielajte zoznam priamo. N.D. chce iba potvrdenie, že materiál prejde cez dohodnutý kontakt. V názvoch dokumentov nepoužívajte celé meno.

> [!summary] English control summary
> Ambiguous reference that suggests `nina.d` is important, without fully identifying role or final objective.

### S01-ARCH-S10 — FPV komponenty

**Slovak-style excerpt:**

Súhrnný prehľad obsahuje položky označené ako náhradné diely, malé regulátory, batériové moduly, optické prvky a dielenské príslušenstvo. Evidencia uvádza verejné odôvodnenie „servis a drobná technika“, ale objem a časovanie nezodpovedajú bežnej obecnej spotrebe.

> [!summary] English control summary
> Mission-critical clue supporting a controlled conclusion that electronics procurement may support FPV drone production.

## Evidence discipline requirement

No single artifact should fully solve the scenario. Students should correlate repeated weak signals and separate confirmed facts from hypotheses.

## 27 November 2026 implementation reconciliation

These are *authored example artifacts*, not proof of the deployed v3 archive contents. Branding follows the actual i-OTO v2.0.4 / UTRadio s.r.o. package; do not infer vendor locality or automatic replacement of a deployed 2025 historical PDF. The accepted archive is a subset of 1,461 files/forest; actual Tier 2/3 mayor, nina.d, camera and drone-storage clue coverage requires a separate content audit.
