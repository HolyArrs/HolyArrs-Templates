<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-light.gif">
    <img src="docs/assets/banner-dark.gif" alt="HolyArrs Templates: one install away" width="100%">
  </picture>
</p>

<p align="center"><a href="https://holyarrs.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-site-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-site-light.png" height="34" alt="HolyArrs.com" /></picture></a>&nbsp;<a href="https://holyarrs.com/roadmap/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-roadmap-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-roadmap-light.png" height="34" alt="Roadmap" /></picture></a>&nbsp;<a href="https://holyarrs.com/whats-new/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-news-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-news-light.png" height="34" alt="What's new" /></picture></a>&nbsp;<a href="https://community.holyarrs.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-community-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-community-light.png" height="34" alt="Community" /></picture></a></p>

<p align="center">
  <a href="https://hub.docker.com/r/holyarrs/holyarrs"><img src="https://img.shields.io/docker/pulls/holyarrs/holyarrs?style=flat-square&label=downloads&color=e5484d" alt="Docker pulls"></a>
  <a href="#list"><img src="https://img.shields.io/badge/templates-1-24292f?style=flat-square" alt="templates: 1"></a>
  <a href="https://hub.docker.com/r/holyarrs/holyarrs/tags"><img src="https://img.shields.io/docker/v/holyarrs/holyarrs?sort=semver&style=flat-square&label=HolyArrs&color=555" alt="Latest HolyArrs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-AGPL--3.0-3b82f6?style=flat-square" alt="Licence: AGPL-3.0"></a>
</p>

<h3 align="center">Install HolyArrs on the platform you already run.</h3>

<p align="center"><a href="https://github.com/HolyArrs/HolyArrs">HolyArrs</a> is one self-hosted app for finding, downloading and organising films, shows and music. Templates install it in a few clicks on the platform you already run.</p>

<p align="center">
  <a href="#use">Install</a> ·
  <a href="#list">Available templates</a> ·
  <a href="#what">How it works</a> ·
  <a href="#reach">Updates</a> ·
  <a href="#make">Contributing</a> ·
  <a href="#help">Help</a>
</p>

<a id="use"></a>
<a id="install"></a>
> [!NOTE]
> **HolyArrs is young and still in beta.** Run it next to your current setup and tell us what breaks on [Discord](https://discord.com/invite/mthsvesKpC) or in [an issue](https://github.com/HolyArrs/HolyArrs-Templates/issues/new/choose).

## 📦 Install

1. On your Unraid server, open the **Apps** tab.
2. Search for **HolyArrs** and press **Install**.
3. Keep **Config** on a direct pool path such as `/mnt/cache/appdata/holyarrs`, set **Data** to the share that holds your downloads and your library, and press **Apply**.
4. Open `http://<your-server>:6262` and follow the setup wizard.

<details>
<summary><b>Questions people ask</b></summary>

- **Not in your Apps tab yet?** Add the template by hand: in **Docker → Add Container**, paste this into **Template**, then press **Apply**:

  ```text
  https://raw.githubusercontent.com/HolyArrs/HolyArrs-Templates/main/templates/unraid/holyarrs.xml
  ```

- **Why a direct pool path for `/config`?** Use one, such as `/mnt/cache/appdata/holyarrs`, not `/mnt/user/...`. Also keep the appdata share on that pool: **Primary storage: Cache, Secondary storage: None**. If the mover can move appdata to the array, `/config` ends up empty and HolyArrs starts without its key and database.
- **Hardlinks?** put your downloads and your library folders in the one share you give to **Data**, so finished downloads are linked instead of copied. The separate Movies, Shows, Music and Downloads paths under Show more settings are separate mounts, so imports through them copy.
- **What else do I need?** You'll need a downloader such as qBittorrent or SABnzbd, and Plex, Jellyfin or Emby to watch.
- **Backups?** your Appdata Backup plugin picks up `/config` like any other app.

</details>

<a id="list"></a>
## 🗂️ Available templates

<!-- gallery:start -->
<a href="templates/"><picture><source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="docs/assets/templates-light-narrow.svg"><source media="(max-width: 600px)" srcset="docs/assets/templates-dark-narrow.svg"><source media="(prefers-color-scheme: light)" srcset="docs/assets/templates-light.svg"><img src="docs/assets/templates-dark.svg" width="100%" alt="Templates you can install"></picture></a>

<details>
<summary><sub>As a table</sub></summary>

| Platform | Where to get it | File |
|:--|:--|:--|
| Unraid | Community Apps | [templates/unraid/holyarrs.xml](templates/unraid/holyarrs.xml) |

</details>
<!-- gallery:end -->

<a id="what"></a>
<a id="settings"></a>
## 🧩 How it works

| Setting | In the container | Default | What it's for |
|---|---|---|---|
| Web port | `6262` | `6262` | The web interface |
| Config | `/config` | `/mnt/cache/appdata/holyarrs` | Database, keys and settings. Keep it on a pool path, see below |
| Data | `/data` | `/mnt/user/data` | One shared folder with downloads and media inside, so imports hardlink or move instantly |
| Movies | `/movies` | | Optional. Your movie library |
| Shows | `/tv` | | Optional. Your shows library |
| Music | `/music` | | Optional. Your music library |
| Downloads | `/downloads` | | Optional. Your downloader's download folder |
| Completed downloads | `HOLYARRS_SAVE_PATH` | | Optional. Your downloader's save folder as the downloader sees it; sent with every download |
| Allowed host names | `HOLYARRS_ALLOWED_HOSTS` | | Optional. Names you open HolyArrs by besides its IP, for example `tower.local` |
| PUID / PGID | | `99` / `100` | The user and group HolyArrs runs as (advanced) |
| UMASK | | `022` | `002` lets the group write (advanced) |

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="docs/assets/template-runtime-light-narrow.svg">
    <source media="(max-width: 600px)" srcset="docs/assets/template-runtime-dark-narrow.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/template-runtime-light.svg">
    <img src="docs/assets/template-runtime-dark.svg" width="100%" alt="How the template works: Unraid Community Apps reads holyarrs.xml and pulls holyarrs/holyarrs from Docker Hub. The container runs HolyArrs on port 6262 and maps /config for the database and settings and /data for downloads and media.">
  </picture>
</p>

There is no time zone setting: HolyArrs uses the one Unraid gives every container, from **Settings > Date and Time**.

**Installed before 13 December 2026?** Your container still has the old `TZ` entry. Edit the container, open **Show more settings**, remove **TZ** (clearing the box is not enough) and press **Apply**.

<a id="reach"></a>
## 🔏 Updates

Community Apps reads the template from this repo. A change merged here reaches Unraid the next time Community Apps refreshes its list. Your running container keeps its settings.

<p align="center">
  <picture>
    <source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="docs/assets/update-flow-light-narrow.svg">
    <source media="(max-width: 600px)" srcset="docs/assets/update-flow-dark-narrow.svg">
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/update-flow-light.svg">
    <img src="docs/assets/update-flow-dark.svg" width="100%" alt="How an update reaches you, in 6 steps. 1. We ship a release (Us): New image on Docker Hub. 2. Template updated (This repo): One file per platform, here. 3. We review it (This repo): Before anything is merged. 4. The store reads it (Unraid): Unraid Community Apps. 5. Update shows up (Your server): In your Docker tab. 6. You press Update (Your HolyArrs): Same settings, new version.">
  </picture>
</p>

<a id="make"></a>
## 🛠️ Contributing

Want HolyArrs on another platform? Open an issue, or a pull request with the template in `templates/`. Each platform gets its own file and a row in the list above.

With a coding assistant? Paste this prompt into it:

```text
Read https://raw.githubusercontent.com/HolyArrs/HolyArrs-Templates/main/docs/for-ai-assistants.md and help me make a HolyArrs template. My idea: ...
```

<p align="center"><a href="docs/making-templates.md"><img src="https://img.shields.io/badge/step%20by%20step-making%20templates-3b82f6?style=for-the-badge" alt="Making templates, step by step"></a>&nbsp;<a href="docs/how-templates-work.md"><img src="https://img.shields.io/badge/reference-how%20templates%20work-555?style=for-the-badge" alt="How templates work"></a></p>

> [!TIP]
> **Questions about templates?** Ask us here.
>
> | | |
> |:---:|---|
> | <a href="https://community.holyarrs.com/c/help/6"><img src="https://img.shields.io/badge/community-ask-3b82f6?style=flat-square&logo=discourse&logoColor=white" alt="HolyArrs Community"></a> | Ask and suggest better words on the [HolyArrs Community](https://community.holyarrs.com/c/help/6) |
> | <a href="https://discord.com/invite/mthsvesKpC"><img src="https://img.shields.io/badge/discord-join-5865F2?style=flat-square&logo=discord&logoColor=white" alt="Discord"></a> | Quick chat on [Discord](https://discord.com/invite/mthsvesKpC) |
> | <a href="https://reddit.com/r/HolyArrs"><img src="https://img.shields.io/badge/r%2FHolyArrs-join-ff4500?style=flat-square&logo=reddit&logoColor=white" alt="r/HolyArrs"></a> | Follow along on [r/HolyArrs](https://reddit.com/r/HolyArrs) |

<a id="help"></a>
## 🆘 Help

- **Unraid questions:** the [support thread](https://forums.unraid.net/topic/201254-support-holyarrs-netflix-style-app-for-shows-movies-and-music-the-whole-arr-stack-in-one-15-mb-container/) on the Unraid forum
- **Anything else:** the [HolyArrs Community](https://community.holyarrs.com/c/help/6) or [Discord](https://discord.com/invite/mthsvesKpC)
- **Setup guide:** [docs.holyarrs.com/start/install](https://docs.holyarrs.com/start/install/)
- **Bugs in HolyArrs itself:** [the main repo](https://github.com/HolyArrs/HolyArrs/issues)
- **Problems with this template:** [open an issue here](https://github.com/HolyArrs/HolyArrs-Templates/issues)

<details>
<summary><b>What's in here</b></summary>

```
templates/unraid/        the Unraid template and its icon
ca_profile.xml           the maintainer profile Community Apps shows
docs/assets/screenshots/ the screenshots on the app's Community Apps page
```

</details>

## Licence

[AGPL-3.0](LICENSE), same as HolyArrs.
