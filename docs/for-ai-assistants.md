# HolyArrs templates: notes for coding assistants

Read this before helping someone add or change a HolyArrs template.

## The repo

- `templates/<platform>/` holds one platform's template and icon. Today there is `templates/unraid/holyarrs.xml`.
- `ca_profile.xml` stays at the root; Unraid Community Apps looks for it there.
- The README list between `<!-- gallery:start -->` and `<!-- gallery:end -->` is written by `.github/scripts/readme_list.py`. Don't edit it by hand.

## What every template sets

- Image: `holyarrs/holyarrs:latest` from Docker Hub.
- Web page on port `6262`.
- `/config`: database, keys and settings. It must be on fast local storage that is never moved.
- `/data`: one folder with downloads and media inside, so finished downloads are linked instead of copied.
- Optional: `/movies`, `/tv`, `/music`, `/downloads`, `HOLYARRS_SAVE_PATH`, `HOLYARRS_ALLOWED_HOSTS`.
- `PUID`, `PGID` and `UMASK` where the platform uses them. There is no time zone setting.

## Before the pull request

```sh
python .github/scripts/readme_list.py
python .github/scripts/check.py
```

Both must pass. One platform per pull request. Read [making templates](making-templates.md) for the full steps.
