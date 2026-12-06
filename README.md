# Seokhyun Yoon — portfolio site

Plain HTML/CSS/JS rebuild of the Wix Studio site. No build tools are needed to view it.

## View it
Unzip, then double-click `index.html` (needs an internet connection: images, videos, fonts and music still load from Wix's media servers).

## Pages
- `index.html` home, `work.html`, `about.html` (Contact = `about.html#contact`)
- `projects/*.html` the 9 project pages (NOAT → Threshold → IMONE → ROK → Samsung → ROOD → ITV → G12 → Posters → NOAT)

## Replace the grey NOAT / Threshold boxes with real images
Each grey box shows its file name in the corner (e.g. `noat/ooh-2.jpg`).
Export that frame from Figma, save it under `assets/` with that name (e.g. `assets/noat/ooh-2.jpg`),
then run `python3 build/gen.py` from this folder. The box becomes the image.
Threshold's hero uses `assets/threshold/hero.jpg`.

## Edit text or layout
All content is in `build/pages.py` (one block per page). Edit it, then run `python3 build/gen.py`.
Shared styles: `css/style.css`. Effects (header hide/show, scrolling text, music player,
scroll-zoom images, Say Hi faces, carousels): `js/main.js`.

## Resume / Portfolio PDF links
Put the files at `assets/resume.pdf` and `assets/portfolio.pdf`.

## Put it online
Any static host works, e.g. drag the folder onto Netlify Drop (app.netlify.com/drop),
or push it to GitHub and turn on GitHub Pages / import it in Vercel.
