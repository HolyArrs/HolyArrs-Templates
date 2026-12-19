"""Checks every template before merge.

python .github/scripts/check.py

- every .xml in templates/ and ca_profile.xml is valid XML
- each Unraid template has a name, an image, a web address and a TemplateURL
  that points at its own file on main
- every docs/assets path in README.md exists
"""
import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[2]
RAW = "https://raw.githubusercontent.com/HolyArrs/HolyArrs-Templates/main/"
errors = []

for path in [ROOT / "ca_profile.xml", *sorted((ROOT / "templates").rglob("*.xml"))]:
    rel = path.relative_to(ROOT).as_posix()
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as e:
        errors.append(f"{rel}: not valid XML ({e})")
        continue
    if root.tag != "Container":
        continue
    for tag in ("Name", "Repository", "WebUI", "TemplateURL", "Icon"):
        if not (root.findtext(tag) or "").strip():
            errors.append(f"{rel}: <{tag}> is missing")
    url = (root.findtext("TemplateURL") or "").strip()
    if url and url != RAW + rel:
        errors.append(f"{rel}: <TemplateURL> should be {RAW + rel}")
    for tag in ("Icon", "Screenshot"):
        for el in root.iter(tag):
            u = (el.text or "").strip()
            if u.startswith(RAW) and not (ROOT / u[len(RAW):]).is_file():
                errors.append(f"{rel}: <{tag}> points at a file that is not in this repo: {u}")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for p in sorted(set(re.findall(r"docs/assets/[\w./-]+\.\w+", readme))):
    if not (ROOT / p).is_file():
        errors.append(f"README.md: {p} does not exist")

for e in errors:
    print(e)
if errors:
    sys.exit(1)
print("all templates look fine")
