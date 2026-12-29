#!/usr/bin/env python3
"""Zero-dependency Markdown/LaTeX manuscript integrity auditor."""
import argparse
import json
import re

FIG_REF = re.compile(r"\b(?:Figure|Fig\.)\s*(\d+)\b")
FIG_DEF = re.compile(r"(?:^|\n)\s*(?:\*\*|#+|\s)*(?:Figure|Fig\.)\s*(\d+)\s*[:.\-]", re.I)
TBL_REF = re.compile(r"\bTable\s*(\d+)\b")
TBL_DEF = re.compile(r"(?:^|\n)\s*(?:\*\*|#+|\s)*Table\s*(\d+)\s*[:.\-]", re.I)
P_VAL = re.compile(r"\bp\s*=\s*(0?\.\d+|\d+(?:\.\d+)?)", re.I)
N_VAL = re.compile(r"\bn\s*=\s*(\d+)\b", re.I)
LOCAL_PATH = re.compile(r"(?:/Users/[A-Za-z0-9._-]+|C:\\Users\\[A-Za-z0-9._-]+|/home/[A-Za-z0-9._-]+)")


def audit(path):
    txt = open(path, encoding="utf-8", errors="replace").read()
    issues = []

    fig_refs = set(FIG_REF.findall(txt))
    fig_defs = set(FIG_DEF.findall(txt))
    for num in sorted(fig_refs - fig_defs, key=int):
        issues.append({"code": "MISSING_FIGURE_CAPTION", "detail": f"Figure {num} referenced without caption definition"})

    tbl_refs = set(TBL_REF.findall(txt))
    tbl_defs = set(TBL_DEF.findall(txt))
    for num in sorted(tbl_refs - tbl_defs, key=int):
        issues.append({"code": "MISSING_TABLE_CAPTION", "detail": f"Table {num} referenced without caption definition"})

    for raw in P_VAL.findall(txt):
        val = float(raw)
        if val == 0.0:
            issues.append({"code": "P_VALUE_ZERO", "detail": f"Found p = {raw}; report exact value or p < 0.001"})
        elif val > 1.0 or val < 0.0:
            issues.append({"code": "P_VALUE_OUT_OF_RANGE", "detail": f"Invalid p = {raw} (must be in [0, 1])"})

    n_vals = sorted(set(N_VAL.findall(txt)), key=int)
    if len(n_vals) > 1:
        issues.append({"code": "SAMPLE_SIZE_VARIATION", "detail": f"Multiple n= values found: {n_vals} (verify intended)"})

    paths = sorted(set(LOCAL_PATH.findall(txt)))
    for lp in paths:
        issues.append({"code": "LEAKED_LOCAL_PATH", "detail": f"Local path present: {lp}"})

    return {
        "file": path,
        "ok": len(issues) == 0,
        "issue_count": len(issues),
        "figures_defined": sorted(fig_defs, key=int),
        "tables_defined": sorted(tbl_defs, key=int),
        "issues": issues,
    }


def main():
    ap = argparse.ArgumentParser(description="Audit manuscript cross-refs, p-values, n=, and leaked paths")
    ap.add_argument("path")
    args = ap.parse_args()
    res = audit(args.path)
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
