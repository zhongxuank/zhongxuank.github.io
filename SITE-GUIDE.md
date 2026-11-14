# Site guide (zhongxuank.github.io)

Static site, no build step. GitHub Pages serves `master`. Owner: Claude Code (main website chat), on Xuan's behalf.

- Pages: `index.html`, `about/`, `projects/`, `dance/`, `blog/`, `olive/`, `404.html`. Style: `css/site.css`.
- Nav is duplicated in every page's `<header>`; a new top-level page must be added to all of them.
- Adding a project: `python3 scripts/add_project.py --title ... --summary ... --year ... --link "Code=https://..."` (see the add-website-project skill).
- Never push to `master` without Xuan's explicit OK. Work on a branch, commit, then ask.
- No trackers, cookies or third-party scripts. Links to other sites open in a new tab.
