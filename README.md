# Nature + Scientific Skills Gemini Plus

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Validator](https://img.shields.io/badge/self--test-python%20scripts%2Fvalidate.py-blue)](#verify)
[![Directory](https://img.shields.io/badge/Directory-freegeminiskills.top-2563eb)](https://www.freegeminiskills.top)

**Nature + Scientific Skills Gemini Plus** is an independent, MIT-licensed **Gemini CLI extension** combining Nature-grade manuscript prose/figure critique, reproducible scientific statistics auditing, and a zero-dependency Python manuscript integrity checker tailored for Gemini's long-context & multimodal workflows.

> **Independent Companion Notice**: This repository is **not** affiliated with or endorsed by `Yuan1z0825/nature-skills`, `K-Dense-AI/scientific-agent-skills`, or `google-gemini/gemini-cli`. It provides original `GEMINI.md` rules, multimodal QA skills, and an offline manuscript checker CLI.

## Why Combine Them?

| Dimension | Nature prose skills | Scientific stats skills | **Nature + Scientific Skills Gemini Plus** |
|---|---|---|---|
| Prose & figure clarity | Strong journal phrasing | Minimal | Multimodal figure + prose review in `nature-figure-and-prose` |
| Statistical rigor | Manual check | Domain playbooks | `scientific-stats-audit` + automated `p`-value / `n=` checker |
| Cross-reference QA | Easy to miss in edits | Not automated | `scripts/manuscript_integrity_check.py` catches broken refs |
| Gemini CLI native | Generic prompt | Generic skill | Installable `gemini-extension.json` + `GEMINI.md` |

## Quick Install (Gemini CLI)

```bash
gemini extensions install https://github.com/c1a1o1/nature-scientific-skills-gemini-plus
```

Or run locally:

```bash
git clone https://github.com/c1a1o1/nature-scientific-skills-gemini-plus.git
cd nature-scientific-skills-gemini-plus
python3 scripts/validate.py
python3 scripts/manuscript_integrity_check.py tests/sample_manuscript.md
```

> **More in this category:** Browse **113+ free Research & Data Gemini skills** (860+ total in the directory) on [Free Gemini Skills](https://www.freegeminiskills.top/category/research-data).

## Included Files

- `gemini-extension.json` — Official Gemini CLI extension manifest.
- `GEMINI.md` — Long-context academic integrity, citation grounding, and multimodal figure rules.
- `.gemini/skills/nature-figure-and-prose/SKILL.md` — Nature/Science-style caption, claim-to-evidence, and figure readability checklist.
- `.gemini/skills/scientific-stats-audit/SKILL.md` — Reproducibility audit for sample sizes, effect sizes, multiple testing, and confidence intervals.
- `scripts/manuscript_integrity_check.py` — Zero-dependency Python CLI flagging broken `Figure X` / `Table Y` cross-references, invalid `p`-values (`p = 0.000`, `p > 1`), inconsistent `n=` mentions, and leaked local paths.
- `scripts/validate.py` — Offline self-test verifying issue detection and clean pass fixtures.

## Verify

```bash
python3 scripts/validate.py
```

## Live Setup Guide, Interactive Tools & More

- **Setup Guide & Overview**: [Free Gemini Skills — nature-scientific-skills-gemini-plus](https://www.freegeminiskills.top/tool/nature-scientific-skills-gemini-plus)
- **CLI Tool Entry**: [Manuscript Integrity Checker CLI](https://www.freegeminiskills.top/tool/manuscript-integrity-checker-cli)
- **Browse Category**: [Research & Data on Free Gemini Skills](https://www.freegeminiskills.top/category/research-data)
- **Free Interactive Tools**: [Token Calculator, Config Generator & Quota Reset Estimator](https://www.freegeminiskills.top/tools)
- **Guides & Playbooks**: [Practical setup guides on Free Gemini Skills](https://www.freegeminiskills.top/guides)
- **Submit or Request Custom Work**: [Submit a skill](https://www.freegeminiskills.top/submit) · [Custom engineering & integrations](https://www.freegeminiskills.top/custom-dev)
