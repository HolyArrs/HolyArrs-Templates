# Adding a template

A pull request adds or changes one platform's template in `templates/<platform>/`. The guide is [docs/making-templates.md](../docs/making-templates.md).

Before you open it, run both checks:

```sh
python .github/scripts/check.py
python .github/scripts/readme_list.py
```

The first checks every template. The second updates the list in the README; commit the change it makes.
