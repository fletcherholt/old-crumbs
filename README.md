<div align="center">

<img src="assets/logo.png" width="96" alt="old crumbs">

# old crumbs

**Crumbs, slightly burnt.**

A dark theme for [Crumbs](https://crumbs.wtf) that looks like an old frameset site. The menu sits in a frame down the left, the headings have their own pixel typeface, and the home page stops scrolling sideways.

[![install](https://img.shields.io/badge/install-Stylus-e0bd84?style=flat-square)](https://github.com/fletcherholt/old-crumbs/raw/main/old-crumbs.user.css)
[![licence](https://img.shields.io/badge/licence-MIT-a9b27a?style=flat-square)](LICENSE)

<br>

<img src="assets/home.png" alt="The Crumbs home page in Old Crumbs, with the menu in a brown frame on the left and album covers filling the window" width="840">

</div>

## Install

1. Add Stylus to [Firefox](https://addons.mozilla.org/en-GB/firefox/addon/styl-us/) or [Chrome](https://chromewebstore.google.com/detail/stylus/clngdbkpkpeebahjckkjfobafhncgmne).
2. Open [old-crumbs.user.css](https://github.com/fletcherholt/old-crumbs/raw/main/old-crumbs.user.css). Stylus shows an install page for it.
3. Press Install, then reload Crumbs.

If you get a page of plain text in step 2, copy it all. In Stylus, tick "as UserCSS", pick "Write new style", paste over what's there and save.

Leave the site's own theme on Crumbs Dark. Old Crumbs is built on top of it.

<details>
<summary>Without an extension</summary>

Crumbs has an "External stylesheet URL" box under Site Appearance Settings. Paste this in and save your profile.

```
https://cdn.jsdelivr.net/gh/fletcherholt/old-crumbs@main/old-crumbs-hosted.css
```

The box only works while Crumbs Dark is selected. Your browser can hold on to the file for a week, so updates turn up later than they do in Stylus.

</details>

## What it changes

- **It fills the window.** Covers get bigger and more of them fit on a row as the window grows.
- **The home page stays put.** Crumbs sets it to at least 1500px wide, so on a smaller window it slides off to the right. Old Crumbs takes that rule out.
- **The menu lives in a frame.** Your account, stats and links stay on the left while the page scrolls. Under 920px wide, the frame moves to the top.
- **There are crumbs in it.** The frame's edge breaks up into loose pixels, and headings sit on a trail of them.
- **Buttons look like buttons.** They're raised, text boxes are sunken, and corners are square.
- **Links remember.** Unvisited links are butter coloured and visited ones go a duller brown, so you can see which torrents you've already opened.
- **Red means look here.** It's in the logo, the marker beside the current page, and alerts.

<div align="center">
<br>
<img src="assets/torrents.png" alt="The Crumbs torrents page in Old Crumbs, with each album's formats listed under its cover" width="840">
</div>

## Lettering and colours

The menu and headings use a pixel typeface drawn for this theme, with accented Latin letters so artist names don't change font halfway through. Everything else is Verdana at 11px.

<div align="center">
<br>
<img src="assets/lettering.png" alt="The pixel typeface in capitals, lower case, numbers and accented letters, above the theme's nine main colours" width="840">
</div>

## Change it

<details>
<summary>Build from source</summary>

You need Python 3 and three packages.

```sh
pip install fonttools brotli pillow
python3 src/build.py
```

The build draws the font, the logo and the crumb edges, then packs them into the stylesheets.

| File | What's in it |
| --- | --- |
| `src/theme.src.css` | The theme. Its colours are at the top. |
| `src/glyphs.py` | Every letter in the typeface, drawn as rows of dots. |
| `src/logo.py` | The wordmark and where its crumbs land. |
| `src/assets.py` | The font builder, the frame's edge and the heading trails. |

The frame's edge and the heading trails take their browns from `src/build.py`, so change those too if you change the frame.

</details>

The albums, artists and members in the pictures are made up. This is a fan theme and has nothing to do with the people who run Crumbs.

## Licence

MIT, by [Fletcher Holt](https://github.com/fletcherholt).
