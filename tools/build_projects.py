#!/usr/bin/env python3
"""Generate the Newsroom years project pages.

The pages live at the same paths they had on the old eschow.com site
(/projects/YYYY/M/D/slug/), so links keep working after eschow.com is
forwarded here. Edit PROJECTS below, then run from the repo root:

    python3 tools/build_projects.py

and commit the generated projects/ folder. GitHub Pages serves the HTML
as-is; this script is only a convenience for keeping the pages in step.

Fill in only what came from the old pages or the published stories.
Leave a field empty rather than guess: empty fields are simply not shown.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://esmitnick.com"

PROJECTS = [
    {
        "path": "projects/2014/6/20/hazards-above-fallen-from-the-skies",
        "title": "Hazards above: drone crashes",
        "award": "Best American Infographics 2014",
        "summary": "",      # one or two sentences, used for the meta description
        "body": [],         # paragraphs of description, plain text
        "role": "",         # e.g. "Graphics and design editor"
        "story_url": "",    # the published washingtonpost.com story
    },
    {
        "path": "projects/2014/11/9/the-nword-project",
        "title": "The n-word: an interactive project",
        "award": "Emmy nomination, 2015",
        "summary": "", "body": [], "role": "", "story_url": "",
    },
    {
        "path": "projects/2015/3/20/shaken-science",
        "title": "Shaken Science",
        "award": "SND Awards of Excellence",
        "summary": "", "body": [], "role": "", "story_url": "",
    },
    {
        "path": "projects/2014/12/3/refuge-18-stories-from-the-syrian-exodus",
        "title": "Refuge: 18 stories from the Syrian exodus",
        "award": "Malofiej Bronze · OJA finalist",
        "summary": "", "body": [], "role": "", "story_url": "",
    },
    {
        "path": "projects/2014/9/8/homes-for-the-taking-liens-loss-and-profiteers",
        "title": "Homes for the Taking",
        "award": "GEN Data Journalism Award 2014",
        "summary": "", "body": [], "role": "", "story_url": "",
    },
    {
        "path": "projects/2013/8/10/the-perils-of-great-falls",
        "title": "The perils of Great Falls",
        "award": "Malofiej Silver",
        "summary": "", "body": [], "role": "", "story_url": "",
    },
]

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Emily Mitnick</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#FBF7F2">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{site}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:opsz,wght@6..72,400;6..72,500;6..72,600&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="wrap site-header">
  <a class="brand" href="/">
    <span class="brand-name">Emily Mitnick</span>
    <span class="brand-sub">formerly Emily Chow</span>
  </a>
  <nav class="nav" aria-label="Main">
    <a href="/#work">Work</a>
    <a href="/#newsroom">Newsroom years</a>
    <a href="/#about">About</a>
    <a class="btn btn-rust" href="/#contact">Get in touch</a>
  </nav>
</header>

<main id="main">
<article class="wrap project">
  <p class="eyebrow"><a href="/#newsroom">Newsroom years</a> · The Washington Post</p>
  <h1>{title}</h1>
  <p class="award">{award}</p>
{details}</article>

<section class="project-more" aria-labelledby="more-h">
  <div class="wrap">
    <h2 id="more-h">More from the newsroom years</h2>
    <ol class="projects">
{others}
    </ol>
  </div>
</section>
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="hello">
      <p><a href="/">← Back to the homepage</a></p>
    </div>
    <nav class="elsewhere" aria-label="Elsewhere">
      <a href="mailto:hello@esmitnick.com">hello@esmitnick.com</a>
      <a href="https://www.linkedin.com/in/eschow">LinkedIn</a>
    </nav>
  </div>
</footer>

</body>
</html>
"""


def href(p):
    return "/" + p["path"] + "/"


def details(p):
    out = []
    if p["role"]:
        out.append(f'  <p class="role">{escape(p["role"])}</p>')
    for para in p["body"]:
        out.append(f"  <p>{escape(para)}</p>")
    if p["story_url"]:
        out.append(
            f'  <p class="actions"><a class="btn btn-plum" href="{escape(p["story_url"])}">'
            "Read it at The Washington Post →</a></p>"
        )
    return "".join(line + "\n" for line in out)


def build():
    for p in PROJECTS:
        others = "\n".join(
            f'      <li><span class="p-title"><a href="{href(o)}">{escape(o["title"])}</a></span>'
            f'<span class="p-award">{escape(o["award"])}</span></li>'
            for o in PROJECTS if o is not p
        )
        description = p["summary"] or f'{p["title"]}, a Washington Post project by Emily Mitnick (formerly Chow). {p["award"]}.'
        html = PAGE.format(
            title=escape(p["title"]),
            award=escape(p["award"]),
            description=escape(description),
            url=SITE + href(p),
            site=SITE,
            details=details(p),
            others=others,
        )
        out = ROOT / p["path"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build()
