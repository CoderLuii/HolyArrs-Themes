<p align="center">
  <picture>
    <source media="(prefers-color-scheme: light)" srcset="docs/assets/banner-themes-light.gif">
    <img src="docs/assets/banner-themes-dark.gif" alt="HolyArrs Themes: new looks you install from inside HolyArrs" width="100%">
  </picture>
</p>

<p align="center"><a href="https://holyarrs.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-site-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-site-light.png" height="34" alt="HolyArrs.com" /></picture></a>&nbsp;<a href="https://holyarrs.com/roadmap/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-roadmap-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-roadmap-light.png" height="34" alt="Roadmap" /></picture></a>&nbsp;<a href="https://holyarrs.com/whats-new/"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-news-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-news-light.png" height="34" alt="What's new" /></picture></a>&nbsp;<a href="https://community.holyarrs.com"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-community-dark.png"><img src="https://raw.githubusercontent.com/HolyArrs/.github/main/profile/btn-community-light.png" height="34" alt="Community" /></picture></a></p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-AGPL--3.0-3b82f6?style=flat-square" alt="Licence: AGPL-3.0"></a>
</p>

<h3 align="center">New looks for HolyArrs. A theme is colours and pictures, with no code in it.</h3>

<p align="center"><a href="https://github.com/HolyArrs/HolyArrs">HolyArrs</a> is one self-hosted app for finding, downloading and organising films, shows and music. Themes change how it looks.</p>

<p align="center">
  <a href="#use">Use themes</a> ·
  <a href="#themes">The list</a> ·
  <a href="#what">What a theme is</a> ·
  <a href="#make">Make one</a> ·
  <a href="#help">Help</a>
</p>

> [!NOTE]
> Themes arrive with HolyArrs 1.4.0.

<a id="use"></a>
<a id="install"></a>
## 📦 Using themes

You don't need a theme. HolyArrs Default is built in and stays there.

1. Run HolyArrs 1.4.0 or newer. Themes work on every install, Windows and macOS included.
2. Open **Add-ons › Themes › Browse**.
3. Pick one and press **Install**. Every theme has a light and a dark look, and you can switch between them like you always could.

No internet on your server? Download the theme's `.theme` file from [list/themes](list/themes) and use **Import a file** on the same page.

<details>
<summary><b>Questions people ask</b></summary>

- **Does a theme change it for everyone?** Each person picks their own in My account. The owner can set the one new people start with.
- **How do I go back?** Pick HolyArrs Default. Remove deletes the theme and its pictures.
- **Can a theme see my library or my settings?** No. A theme is a list of colours and choices. HolyArrs reads it, checks it and ignores anything it doesn't know.
- **Text is hard to read in a theme?** HolyArrs nudges text colours until they pass a 4.5:1 contrast check, so this should not happen. If it does, [open a report](https://github.com/HolyArrs/HolyArrs-Themes/issues/new?template=report-a-theme.yml).
- **The video background is too busy?** Turn motion down in the theme's options. HolyArrs also stops it when your system asks for reduced motion.

</details>

<a id="themes"></a>
## 🗂️ Themes you can install

<table>
<tr>
<td width="50%" align="center"><a href="themes/christmas.json"><picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/cards/christmas-light.webp"><img src="docs/assets/cards/christmas-dark.webp" width="100%" alt="Christmas theme"></picture></a><br><b>Christmas</b><br><sub>Snow, a Santa hat on the logo and a winter picture.</sub></td>
<td width="50%" align="center"><a href="themes/glass.json"><picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/cards/glass-light.webp"><img src="docs/assets/cards/glass-dark.webp" width="100%" alt="Glass theme"></picture></a><br><b>Glass</b><br><sub>Frosted panels over a soft picture.</sub></td>
</tr>
<tr>
<td width="50%" align="center"><a href="themes/matrix.json"><picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/cards/matrix-light.webp"><img src="docs/assets/cards/matrix-dark.webp" width="100%" alt="Matrix theme"></picture></a><br><b>Matrix</b><br><sub>Green code rain on black.</sub></td>
<td width="50%" align="center"><a href="themes/ocean.json"><picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/cards/ocean-light.webp"><img src="docs/assets/cards/ocean-dark.webp" width="100%" alt="Ocean theme"></picture></a><br><b>Ocean</b><br><sub>An aquarium with fish drifting past, and a calm video.</sub></td>
</tr>
<tr>
<td width="50%" align="center"><a href="themes/retro.json"><picture><source media="(prefers-color-scheme: light)" srcset="docs/assets/cards/retro-light.webp"><img src="docs/assets/cards/retro-dark.webp" width="100%" alt="Retro theme"></picture></a><br><b>Retro</b><br><sub>Square corners, hard shadows and classic controls.</sub></td>
</tr>
</table>

More themes show up here as they're finished.

<sub>The picture follows your GitHub light or dark setting. Every theme has both.</sub>

<a id="what"></a>
## 🎨 What a theme is

A theme is one small `.json` file, up to 8 KB, with an optional folder of pictures and a short video. There is no code in it, so nothing from a theme can run on your server or in your browser.

The file holds:

- a name, an author and a version
- a palette of colours for light and one for dark (background, panels, lines, text, accent, status colours and the logo)
- type: the heading font from a fixed list, weight, capitals and letter spacing
- shape: corner radius, border width, shadow and control style
- effects: glass, glow, a background pattern, motion level, a particle effect from a fixed list, how many, and an optional logo extra

HolyArrs checks every file the same way: unknown keys are dropped, numbers are kept in range, and text colours are nudged until they're easy to read. The full list of keys and allowed values is in [themes/schema.json](themes/schema.json).

Pictures and video are optional:

| | Format | Up to |
|---|---|---|
| Background picture | WebP, AVIF or PNG | 512 KB each, for light and dark, plus an optional phone picture |
| Background video | MP4 or WebM, no sound | 2 MB each, for light and dark |
| Particle pictures | WebP, in one folder (the fish tank uses this) | 512 KB each |

A theme and its files together stay under 4 MB and 40 files.

<a id="make"></a>
## 🛠️ Make your own theme

The easiest way is the editor in HolyArrs: **Add-ons › Themes › New theme**. Change the colours and options and see the result live, then press **Export** to save the `.json` file. **Share** gives a short code others can paste in.

With a coding assistant? Press **Build with AI** in the editor, or paste this prompt into it:

```text
Read https://holyarrs.com/ai/theme.md and make me a HolyArrs theme. My idea: ...
```

To list your theme here:

1. Fork this repo.
2. Add `themes/<id>.json`. The id is lowercase letters, numbers and dashes, up to 40 characters. `version` is three numbers, like `1.0.0`.
3. Add your pictures or video, if any, in `themes/<id>/`, named the way your theme file names them.
4. Run `python .github/scripts/check.py`. It checks the file against the schema, the 8 KB cap and the picture sizes. The same check runs on every pull request.
5. Open one pull request. HolyArrs is started with sample content and your theme, and the light and dark previews show up as a comment on the pull request. We try it in light and dark before we merge.

You don't make preview pictures or touch `list/`: after the merge the previews are made again, the list is rebuilt and signed, and your theme goes live on its own.

A new version of your theme is a new pull request that raises `version`.

<p align="center"><a href=".github/CONTRIBUTING.md"><img src="https://img.shields.io/badge/step%20by%20step-adding%20a%20theme-3b82f6?style=for-the-badge" alt="Adding a theme, step by step"></a>&nbsp;<a href="themes/schema.json"><img src="https://img.shields.io/badge/reference-the%20file%20format-3b82f6?style=for-the-badge" alt="The theme file format"></a></p>

> [!TIP]
> **Questions about themes?** Ask us here.
>
> | | |
> |:---:|---|
> | <a href="https://community.holyarrs.com/c/help/6"><img src="https://img.shields.io/badge/community-ask-3b82f6?style=flat-square&logo=discourse&logoColor=white" alt="HolyArrs Community"></a> | Ask and share theme ideas on the [HolyArrs Community](https://community.holyarrs.com/c/help/6) |
> | <a href="https://discord.com/invite/mthsvesKpC"><img src="https://img.shields.io/badge/discord-join-5865F2?style=flat-square&logo=discord&logoColor=white" alt="Discord"></a> | Quick chat on [Discord](https://discord.com/invite/mthsvesKpC) |
> | <a href="https://reddit.com/r/HolyArrs"><img src="https://img.shields.io/badge/r%2FHolyArrs-join-ff4500?style=flat-square&logo=reddit&logoColor=white" alt="r/HolyArrs"></a> | Follow along on [r/HolyArrs](https://reddit.com/r/HolyArrs) |

## Languages

A theme's name stays as you write it. Everything else HolyArrs shows around it is already translated.

<a id="help"></a>
## 🆘 Help

- Questions: [Community Help](https://community.holyarrs.com/c/help/6). Ideas: [Feature ideas](https://community.holyarrs.com/c/feature-ideas/10).
- Theme problems: [open a report](https://github.com/HolyArrs/HolyArrs-Themes/issues/new?template=report-a-theme.yml).
- HolyArrs itself: [the main repo](https://github.com/HolyArrs/HolyArrs/issues).

<details>
<summary><b>What's in here</b></summary>

```
themes/             one <id>.json per theme, an optional <id>/ folder for its
                    pictures and video, and schema.json (the file format)
list/               what HolyArrs downloads, built from themes/: one .theme
                    pack per theme, the list and stats.json
docs/assets/        the cover, and the cards and previews made after each merge
.github/            the guide for adding a theme, the report form, the check
                    and preview on every pull request, and the publish step
```

</details>

## Licence

[AGPL-3.0](LICENSE), same as HolyArrs. Each theme keeps its author's name.
