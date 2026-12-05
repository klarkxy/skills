#!/usr/bin/env python3
"""Validate all skill directories, SKILL.md frontmatter, Python syntax, and JSON files."""

from pathlib import Path
import json
import py_compile
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"


def main() -> int:
    errors: list[str] = []
    readme_text = (ROOT / "README.md").read_text(encoding="utf-8")

    skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())
    if not skill_dirs:
        errors.append("No skill directories found under skills/")

    for sdir in skill_dirs:
        skill_md = sdir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"Missing SKILL.md in skills/{sdir.name}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not m:
            errors.append(f"Missing YAML frontmatter in skills/{sdir.name}/SKILL.md")
        else:
            fm = m.group(1)
            if not re.search(rf"^name:\s*{re.escape(sdir.name)}\s*$", fm, re.M):
                errors.append(f"skills/{sdir.name}/SKILL.md frontmatter name must match {sdir.name}")
            if not re.search(r"^description:\s*.+", fm, re.M):
                errors.append(f"skills/{sdir.name}/SKILL.md frontmatter missing description")
        if sdir.name not in readme_text:
            errors.append(f"skills/{sdir.name} is not indexed in README.md")

    for py_file in sorted(ROOT.rglob("*.py")):
        if ".git" in py_file.parts:
            continue
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Python syntax error in {py_file.relative_to(ROOT)}: {exc}")

    for json_file in sorted(ROOT.rglob("*.json")):
        if ".git" in json_file.parts:
            continue
        try:
            json.loads(json_file.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {json_file.relative_to(ROOT)}: {exc}")

    self_check = SKILLS_DIR / "chinese-calendar" / "scripts" / "self_check.py"
    if self_check.is_file():
        res = subprocess.run([sys.executable, str(self_check)], capture_output=True, text=True)
        if res.returncode != 0:
            errors.append(f"chinese-calendar self_check.py failed:\n{res.stdout}\n{res.stderr}")

    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1

    print(f"OK: validated {len(skill_dirs)} skills, Python syntax, and JSON files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
