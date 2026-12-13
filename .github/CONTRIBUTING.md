# Adding a theme

A pull request adds one theme: `themes/<id>.json`, its two preview cards and, if it has them, its pictures or video in `themes/<id>/`.

The quickest way to make the file is the editor in HolyArrs (**Add-ons › Themes › New theme**, then **Export**). If you write it by hand, start from one of the files in `themes/` and keep to [themes/schema.json](../themes/schema.json).

Before you open it, check:

- The file is 8 KB or less and its `id` matches the file name.
- `name` and `author` are 40 characters or less, `version` 16 or less.
- It imports cleanly with **Import a file** in HolyArrs 1.4.0 or newer, in light and in dark.
- Pictures are WebP, up to 256 KB each. A video is MP4 without sound, up to 2 MB each.
- The cards are `docs/assets/cards/<id>-light.webp` and `<id>-dark.webp`, up to 32 KB each.
- Everything in it is yours to share, pictures and video included.
- `python .github/scripts/check.py` passes. It needs only Python 3, and the same check runs on your pull request.
- `python .github/scripts/build.py` was run and `list/` is committed (the check fails if it is out of date).

A new version is a new pull request that raises `version`.

## Languages

Write the name the way you want people to see it. HolyArrs shows it as it is in every language.
