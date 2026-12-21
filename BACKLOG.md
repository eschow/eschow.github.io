# Website rebuild backlog

Outstanding items for the esmitnick.com rebuild, in the order to work them.
Status: `todo` → `drafting` → `review` (draft on a branch, waiting on Emily) → `done` (merged to `master`).

| # | Item | Status | Where | Notes |
|---|------|--------|-------|-------|
| 1 | Link the six Newsroom years project titles to project pages | done | `index.html`, `projects/` | Pages rebuilt on this site at the old eschow.com paths (`/projects/YYYY/M/D/slug/`), so they survive the forward. Content filled in under item 7. |
| 2 | "Browse the archive →" link in Newsroom years | done | `index.html`, `.news-copy` | Dropped (Emily's call): all six projects are linked right beside it and there is no archive page or outside archive to point to. |
| 3 | Case study pages for the three Selected work cards | todo | `index.html`, `#work` `.cards` | All three cards link to `#work`. Needs a page per case study (e.g. `work/agentic-development.html`). |
| 5 | Social share image `og.png` (1200x630) | todo | repo root | `og:image` already points to it; the file doesn't exist yet, so link previews show no image. |
| 6 | Forward eschow.com to esmitnick.com | review | `eschow/eschow-com-redirect`, Bluehost DNS | Small GitHub Pages site on eschow.com forwards every path to the same path on esmitnick.com. Waiting on Emily: turn on Pages for that repo, then switch eschow.com's DNS at Bluehost from Squarespace to GitHub (keep any MX records). Mark `done` once eschow.com forwards over HTTPS and Squarespace is cancelled. |
| 7 | Fill in the six project pages: Post dek, Emily's notes, story links, full awards list, screenshots | done | `tools/build_projects.py` (`PROJECTS`), `projects/` | Taken from Emily's saved HTML copies of the old eschow.com pages (Dec 2026). Screenshots converted from PNG to JPEG. Story links still point at washingtonpost.com; not checked from here (host blocked). |

## How to work this list

One item per branch. For each item:
1. Set its status to `drafting`.
2. Draft the change. Never invent facts, numbers or URLs: if a source is missing, stop and ask Emily.
3. Preview the page locally and check links.
4. Set status to `review` and push the branch for Emily to look at.
5. After it's merged to `master`, set status to `done`.
