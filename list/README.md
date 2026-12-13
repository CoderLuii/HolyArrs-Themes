# list/: what HolyArrs downloads

Everything in this folder is built by `python .github/scripts/build.py` from `themes/`. Don't edit it by hand: after each merge publish.yml rebuilds it, commits it and signs it.

HolyArrs reads these files from its theme list address (`HOLYARRS_THEME_LIST_URL`, a https folder that serves this one):

| File | What it is |
|---|---|
| `themes.json` | The signed list. **Not here yet**, see below. |
| `themes.payload.json` | The list before signing: `kind` `"themes"`, a `counter`, and one entry per theme with `id`, `version`, `sha256`, `size`, `name` and `min_app_version`. |
| `themes/<id>-<version>.theme` | One pack per theme: a zip with `theme.json` and `assets/<file>` for every file in `themes/<id>/`. Stored, not compressed, with fixed dates, so a rebuild gives the same bytes. |
| `stats.json` | The public numbers, as the plugin list has them: per id `downloads`, `week` (downloads this week) and `listed` (when it was first listed). They start at 0 and the date a theme was added. |

## Signing (not done yet)

> [!IMPORTANT]
> `themes.json` goes here once the list is signed. Until then HolyArrs refuses the list, and themes come only by **Import a file**.

`themes.json` is `{"payload": <themes.payload.json bytes, base64>, "signature": <ed25519 signature of those bytes, base64>}`, signed with the theme key HolyArrs pins (separate from the plugin keys). The `sign.yml` workflow signs it with the `THEME_SIGNING_KEY` secret of the `theme-signing` environment (main only), checks it and shreds the key; uploading stays off until themes.holyarrs.com exists. No key, signature or signing secret is ever committed here. Every new list raises `counter`; HolyArrs refuses a list older than the last one it took.
