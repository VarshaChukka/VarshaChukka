# Setting up your profile

## Folder structure
```
README.md                          your profile
assets/                            all SVGs (hero, headings, projects, chips, stats)
scripts/stats.py                   draws the two GitHub analytics cards
.github/workflows/pastel-stats.yml runs it daily
customize/profile.json             your name and links
customize/build.py                 rebuilds README.md and assets
customize/lettering.py, data/      letter outlines (OFL licence included) and icon paths
SETUP.md                           this guide (no need to upload)
```

## 1. Add your details
Edit `customize/profile.json`, then run `python3 customize/build.py` (Python 3, nothing to install).
Blank fields are left out of the README, so nothing links to a dead page.

- `name`, `github_username`, `email`, `linkedin_url`, `portfolio_url`
- `links`: repositories, StudySpot site, hackathon project and certificate URLs
- `show_profile_views`: `true` to add a view counter (needs `github_username`)

Edit text in `build.py`, not in `README.md`, because rebuilding overwrites the README and assets.
Rebuilding does not touch `stats.svg` or `activity.svg`.

## 2. Create the profile repository
1. Your profile repository is a **public** repository named exactly like your username.
2. **If it already exists, back it up first** (clone it or download the ZIP) and compare before replacing `README.md`. Check for file name clashes in `assets/`, `scripts/` and `.github/workflows/`.
3. Upload the contents of this folder to the repository root, on the default branch. Include the hidden `.github` folder: use `git push`, as drag-and-drop can skip it. If it is missing, use *Add file → Create new file*, name it `.github/workflows/pastel-stats.yml` and paste the contents.

## 3. External integrations
### Pastel analytics (GitHub Actions, no third-party card service)
1. Open **Actions**, enable workflows if asked, choose **Pastel stats → Run workflow**.
2. It uses the built-in `GITHUB_TOKEN`; you do not need to create a token.
3. If the push step fails with 403: **Settings → Actions → General → Workflow permissions → Read and write**. A branch protection rule can also block the push.
4. It then refreshes daily. GitHub may pause schedules in public repositories after long inactivity; re-enable it in Actions.

What the numbers mean: contributions are those the Actions token can see in your contribution calendar, so totals may differ from what you see when signed in. Streak days are in UTC. Languages cover your public, non-fork repositories by code size, excluding Jupyter Notebook.

### Profile views (optional)
Uses the third-party service komarev.com. It could not be tested while building. If the badge breaks, set `show_profile_views` to `false` and rebuild.

### Everything else
The typing animation, illustration, icons and dividers are local files, with no outside service.
Icon shapes come from Simple Icons; brand marks belong to their owners.

## 4. Verification checklist (on github.com)
- [ ] Your real name shows in the hero, and it fits
- [ ] Typing line cycles through all four phrases
- [ ] Flowers and divider move gently
- [ ] Light and dark GitHub themes both look right
- [ ] On a phone browser, the narrow hero and banners appear (the GitHub mobile app may behave differently)
- [ ] Every chip and banner image loads
- [ ] Each contact and project link opens the right page (also check signed out)
- [ ] Pastel stats workflow is green and both cards show numbers
- [ ] CGPA, dates, 88.8% accuracy and test count are still accurate
- [ ] You are happy for your email to be public, if you added it
