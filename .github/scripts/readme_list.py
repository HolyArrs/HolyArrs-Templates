"""Writes the list of templates into README.md, between the gallery markers.

python .github/scripts/readme_list.py          rewrite README.md
python .github/scripts/readme_list.py --check  fail if README.md is out of date

Each folder in templates/ is one platform and holds one .xml template.
The gallery pictures in docs/assets/ are drawn separately and committed.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
START, END = "<!-- gallery:start -->", "<!-- gallery:end -->"

# Platform folder -> (name shown, where people get it). Unknown folders use their own name.
PLATFORMS = {"unraid": ("Unraid", "Community Apps")}


def templates():
    rows = []
    for d in sorted(p for p in (ROOT / "templates").iterdir() if p.is_dir()):
        for xml in sorted(d.glob("*.xml")):
            name, where = PLATFORMS.get(d.name, (d.name.replace("-", " ").title(), "By hand"))
            rows.append((name, where, xml.relative_to(ROOT).as_posix()))
    return rows


def picture(stem, alt):
    a = "docs/assets/" + stem
    return (f'<a href="templates/"><picture>'
            f'<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="{a}-light-narrow.svg">'
            f'<source media="(max-width: 600px)" srcset="{a}-dark-narrow.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="{a}-light.svg">'
            f'<img src="{a}-dark.svg" width="100%" alt="{alt}"></picture></a>')


def block(rows):
    n = len(rows)
    out = [START, picture("templates", "Templates you can install")]
    if n > 3:
        out += ["", f"<details><summary><b>See all {n} templates</b></summary>", "",
                picture("templates-more", "More templates"), "", "</details>"]
    out += ["", "<details>", "<summary><sub>As a table</sub></summary>", "",
            "| Platform | Where to get it | File |", "|:--|:--|:--|"]
    out += [f"| {name} | {where} | [{f}]({f}) |" for name, where, f in rows]
    out += ["", "</details>", END]
    return "\n".join(out)


def render(text):
    rows = templates()
    a, b = text.index(START), text.index(END) + len(END)
    text = text[:a] + block(rows) + text[b:]
    n = len(rows)
    return re.sub(r"badge/templates-\d+-(\w+)\?style=flat-square\" alt=\"templates: \d+\"",
                  rf'badge/templates-{n}-\1?style=flat-square" alt="templates: {n}"', text)


def main():
    old = README.read_text(encoding="utf-8")
    new = render(old)
    if "--check" in sys.argv:
        if new != old:
            sys.exit("README.md is out of date: run python .github/scripts/readme_list.py")
        print("README.md is up to date")
        return
    README.write_text(new, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
