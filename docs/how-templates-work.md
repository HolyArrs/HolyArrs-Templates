# How templates work

A template tells a platform how to run the HolyArrs container: which image to pull, which port to open, which folders to map and which settings to show.

## What's in this repo

```
templates/<platform>/   one folder per platform, with its template and icon
ca_profile.xml          the maintainer profile Unraid Community Apps shows
docs/assets/            README pictures and the screenshots the store shows
```

## The Unraid template

`templates/unraid/holyarrs.xml` is read by Unraid Community Apps. It points at:

- the image `holyarrs/holyarrs:latest` on Docker Hub
- the web page on port `6262`
- `/config` for the database, keys and settings, and `/data` for downloads and media
- its own address in `<TemplateURL>`, so Unraid can fetch newer copies of it
- the icon and screenshots in this repo

Community Apps reads `main` on its own schedule. A merged change reaches people the next time it refreshes its list. Running containers keep their settings.

## The checks

Every pull request runs two checks:

- `python .github/scripts/check.py` makes sure each template is valid XML, has a name, image, web address and icon, and that its `<TemplateURL>`, icon and screenshot addresses point at real files in this repo.
- `python .github/scripts/readme_list.py --check` makes sure the list in the README matches the folders in `templates/`.
