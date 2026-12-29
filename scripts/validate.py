#!/usr/bin/env python3
import json
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN = ["freeclaudeskills.top", "freecodexskills.top", "agentusecases.top", "airichhuman.com", "freetrialaitools.top"]


def main():
    for rel in [
        "README.md", "GEMINI.md", "gemini-extension.json",
        ".gemini/skills/nature-figure-and-prose/SKILL.md",
        ".gemini/skills/scientific-stats-audit/SKILL.md",
        "scripts/manuscript_integrity_check.py",
    ]:
        fp = os.path.join(ROOT, rel)
        assert os.path.isfile(fp), f"Missing {rel}"
        txt = open(fp, encoding="utf-8").read()
        for bad in FORBIDDEN:
            assert bad not in txt, f"Cross-site leak {bad} in {rel}"
        if rel.endswith(".md"):
            assert "freegeminiskills.top" in txt, f"Missing companion link in {rel}"

    json.load(open(os.path.join(ROOT, "gemini-extension.json"), encoding="utf-8"))

    r_bad = subprocess.run([sys.executable, "scripts/manuscript_integrity_check.py", "tests/sample_manuscript.md"], cwd=ROOT, text=True, capture_output=True)
    assert r_bad.returncode == 1
    codes = {i["code"] for i in json.loads(r_bad.stdout)["issues"]}
    assert {"MISSING_FIGURE_CAPTION", "MISSING_TABLE_CAPTION", "P_VALUE_ZERO", "LEAKED_LOCAL_PATH"}.issubset(codes), codes

    r_ok = subprocess.run([sys.executable, "scripts/manuscript_integrity_check.py", "tests/clean_manuscript.md"], cwd=ROOT, text=True, capture_output=True)
    assert r_ok.returncode == 0, r_ok.stdout
    assert json.loads(r_ok.stdout)["ok"] is True

    print("nature-scientific-skills-gemini-plus: ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
