# Your four-card profile

## What GitHub can and cannot do
| Effect | In a README |
|:--|:--|
| Layered, overlapping card look | Yes, drawn into the SVGs |
| Floating, popping, sliding, rotating words | Yes, looping CSS inside SVG images |
| Clickable project and contact areas | Yes, each area is its own linked image |
| Cards that stick and stack while scrolling | **No** |
| Animation triggered by scrolling or focus | **No** (timing follows the browser, not your reader) |
| Hover effects, custom page CSS, JavaScript | **No** |

## Folder structure
```
README.md                 the deck (generated)
assets/                   wide landscape SVG cards
customize/profile.json    your name and links
customize/build.py        design and wording; regenerates README and assets
customize/lettering.py    turns text into vector outlines
customize/data/           Fraunces, Lora and Mulish outlines (OFL), icon paths
```

## Add your details
Fill `customize/profile.json`, then run `python3 customize/build.py`.
Until a repository link is added, its project card says "Repository link coming soon".
Contact buttons without a link do nothing useful yet (GitHub opens the image), so fill them before publishing.
All wording is in `build.py`; edit there, not in the generated files.

## Publish
1. Use the public repository named exactly like your username. **Back it up first** if it exists.
2. Upload `README.md`, `assets/` and `customize/`.
3. Replace the old `assets/` folder. If you uploaded the previous version, also delete `scripts/` and `.github/workflows/pastel-stats.yml`.

There are no external services, tokens or workflows.

## Check on github.com
- [ ] Real name appears and fits
- [ ] Card slices join without visible seams (try 100% and other zoom levels)
- [ ] Buttons stay in one row, on desktop and phone
- [ ] Landscape cards scale to fit the phone browser
- [ ] Light and dark themes
- [ ] Animations play; text stays readable if motion is reduced
- [ ] All three project links and every contact link open correctly, also signed out

## The full scroll experience: a separate site
A portfolio on GitHub Pages (repository `username.github.io`) can do what the README cannot:
- each card uses `position: sticky` so the next one slides over it;
- CSS scroll-driven animations or `IntersectionObserver` scale the covered card back and pop in the focused card's content;
- real web fonts, hover lift, and a reduced-motion fallback.

The README would then link to it from the Connect card (`portfolio_url`).
