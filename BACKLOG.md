# Website rebuild backlog

Outstanding items for the esmitnick.com rebuild, in the order to work them.
Status: `todo` → `drafting` → `review` (draft on a branch, waiting on Emily) → `done` (merged to `master`).

| # | Item | Status | Where | Notes |
|---|------|--------|-------|-------|
| 1 | Link the six Newsroom years project titles to project pages | review | `index.html`, `projects/` | Pages rebuilt on this site at the old eschow.com paths (`/projects/YYYY/M/D/slug/`), so they survive the forward. Content filled in under item 7. |
| 2 | "Browse the archive →" link in Newsroom years | review | `index.html`, `.news-copy` | Dropped (Emily's call): all six projects are linked right beside it and there is no archive page or outside archive to point to. |
| 3 | Case study pages for the three Selected work cards | todo | `index.html`, `#work` `.cards` | All three cards link to `#work`. Needs a page per case study (e.g. `work/agentic-development.html`). |
| 4 | "All case studies →" link | todo | `index.html`, `.work-head` | Points at `#work`. Depends on #3: a `work/index.html` listing page, or drop the link. |
| 5 | Social share image `og.png` (1200x630) | todo | repo root | `og:image` already points to it; the file doesn't exist yet, so link previews show no image. |
| 6 | Forward eschow.com to esmitnick.com | todo | Registrar / DNS (outside this repo) | Emily's action. Keep the ImprovMX MX records. See README "Domains". If the registrar can forward with the path kept, old `eschow.com/projects/...` links land on the rebuilt pages instead of the homepage. |
| 7 | Fill in the six project pages: Post dek, Emily's notes, story links, full awards list, screenshots | review | `tools/build_projects.py` (`PROJECTS`), `projects/` | Taken from Emily's saved HTML copies of the old eschow.com pages (Dec 2026). Screenshots converted from PNG to JPEG. Story links still point at washingtonpost.com; not checked from here (host blocked). |

## How to work this list

One item per branch. For each item:
1. Set its status to `drafting`.
2. Draft the change. Never invent facts, numbers or URLs: if a source is missing, stop and ask Emily.
3. Preview the page locally and check links.
4. Set status to `review` and push the branch for Emily to look at.
5. After it's merged to `master`, set status to `done`.
