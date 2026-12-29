# Academic Manuscript & Scientific QA Rules (Gemini CLI)

1. **Zero hallucinated citations or numbers**: Every metric, `p`-value, sample size (`n`), and citation must trace to provided source files or tables.
2. **Claim-to-evidence match**: Flag any prose claim stronger than the underlying figure, error bars, or statistical test.
3. **Run automated checks**: Execute `python3 scripts/manuscript_integrity_check.py <file>` before submission edits.
4. **Multimodal figure audit**: Inspect axes labels, units, colorblind-safe palettes, legible font sizes, and error-bar definitions (`SD` vs `SEM` vs `95% CI`).
5. **Anonymize local paths**: Remove `/Users/...`, `C:\Users\...`, or internal server paths prior to journal upload.

*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/nature-scientific-skills-gemini-plus)*
