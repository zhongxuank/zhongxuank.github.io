#!/usr/bin/env python3
"""Add one project entry to /projects/index.html (newest first).

Usage:
  python3 scripts/add_project.py --title "Name" --summary "One or two sentences." \
      --year 2026 [--tags "AI agents, Python"] \
      --link "Code=https://github.com/..." [--link "Live=https://..."] [--date YYYY-MM-DD]

Escapes all text, only accepts https:// links, refuses duplicate titles.
"""
import argparse, html, re, sys, datetime, pathlib

PAGE = pathlib.Path(__file__).resolve().parent.parent / "projects" / "index.html"
START = "<!-- PROJECTS:START -->"

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--title", required=True)
    p.add_argument("--summary", required=True)
    p.add_argument("--year", required=True)
    p.add_argument("--tags", default="")
    p.add_argument("--link", action="append", default=[], help='"Label=https://url"')
    p.add_argument("--date", default=datetime.date.today().isoformat())
    a = p.parse_args()

    if not re.fullmatch(r"\d{4}", a.year):
        sys.exit("--year must be 4 digits")
    links = []
    for l in a.link:
        label, _, url = l.partition("=")
        if not label.strip() or not url.startswith("https://"):
            sys.exit(f'bad --link {l!r}: use "Label=https://..."')
        links.append((label.strip(), url.strip()))

    src = PAGE.read_text()
    if START not in src:
        sys.exit("marker not found in projects/index.html")
    slug = re.sub(r"[^a-z0-9]+", "-", a.title.lower()).strip("-")
    if f'id="p-{slug}"' in src:
        sys.exit(f"project {a.title!r} already exists (id p-{slug}); edit it by hand instead")

    e = html.escape
    meta = " · ".join(x for x in [a.year] + [t.strip() for t in a.tags.split(",") if t.strip()])
    lk = "".join(
        f'<a href="{e(u, quote=True)}" target="_blank" rel="noopener noreferrer">{e(lb)} '
        f'<span aria-hidden="true">&#8599;</span><span class="vh"> (opens in a new tab)</span></a>'
        for lb, u in links
    )
    entry = (
        f'<li class="project" id="p-{slug}" data-added="{e(a.date)}">'
        f'<h2 class="ptitle">{e(a.title)}</h2>'
        f'<p class="pmeta">{e(meta)}</p>'
        f'<p class="pdesc">{e(a.summary)}</p>'
        + (f'<p class="plinks">{lk}</p>' if lk else "")
        + "</li>\n"
    )
    out = src.replace(START, START + "\n" + entry.rstrip("\n"), 1)
    # drop the empty-state line once a real project exists
    out = re.sub(r'<p class="proj-empty" data-empty>.*?</p>\n', "", out, count=1)
    PAGE.write_text(out)
    print(f"added {a.title!r} -> projects/index.html (id p-{slug})")

main()
