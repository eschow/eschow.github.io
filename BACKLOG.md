# Website rebuild backlog

Outstanding items for the esmitnick.com rebuild, in the order to work them.
Status: `todo` → `drafting` → `review` (draft on a branch, waiting on Emily) → `done` (merged to `master`).

| # | Item | Status | Where | Notes |
|---|------|--------|-------|-------|
| 1 | Link the six Newsroom years project titles to their project URLs from the old eschow.com site | review | `index.html`, `#newsroom` `.projects` list | URLs must come from the old site, not be guessed. |
| 2 | "Browse the archive →" link in Newsroom years | todo | `index.html`, `.news-copy` | Points at `#newsroom` (itself). Decide: link to an archive page, an external portfolio, or drop it. |
| 3 | Case study pages for the three Selected work cards | todo | `index.html`, `#work` `.cards` | All three cards link to `#work`. Needs a page per case study (e.g. `work/agentic-development.html`). |
| 4 | "All case studies →" link | todo | `index.html`, `.work-head` | Points at `#work`. Depends on #3: a `work/index.html` listing page, or drop the link. |
| 5 | Social share image `og.png` (1200x630) | todo | repo root | `og:image` already points to it; the file doesn't exist yet, so link previews show no image. |
| 6 | Forward eschow.com to esmitnick.com | todo | Registrar / DNS (outside this repo) | Emily's action. Keep the ImprovMX MX records. See README "Domains". **Blocker:** the six Newsroom links (item 1) point at www.eschow.com project pages; a plain forward sends them to the homepage. Move those pages somewhere permanent first, or relink to the washingtonpost.com stories. |

## How to work this list

One item per branch. For each item:
1. Set its status to `drafting`.
2. Draft the change. Never invent facts, numbers or URLs: if a source is missing, stop and ask Emily.
3. Preview the page locally and check links.
4. Set status to `review` and push the branch for Emily to look at.
5. After it's merged to `master`, set status to `done`.
