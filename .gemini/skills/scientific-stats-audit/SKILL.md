---
name: scientific-stats-audit
description: Check experimental manuscripts for statistical reporting gaps, sample-size drift, and reproducibility risks.
---

# Scientific Stats Audit

## Checks
- Flag `p = 0.000` (replace with `p < 0.001` or exact value) and impossible `p > 1`.
- Compare `n=` counts across Methods, Results, and Figure captions.
- Verify multiple-comparison correction (e.g., Bonferroni/FDR) when running many tests.
- Confirm random seeds, software versions, and train/val/test splits are reported.

*Reference & setup guide: [Free Gemini Skills](https://www.freegeminiskills.top/tool/nature-scientific-skills-gemini-plus)*
