#!/usr/bin/env python3
"""Generate the Newsroom years project pages.

The pages live at the same paths they had on the old eschow.com site
(/projects/YYYY/M/D/slug/), so links keep working after eschow.com is
forwarded here. Edit PROJECTS below, then run from the repo root:

    python3 tools/build_projects.py

and commit the generated projects/ folder. GitHub Pages serves the HTML
as-is; this script is only a convenience for keeping the pages in step.

Content comes from Emily's saved copies of the old eschow.com pages
(quote = the Post's own dek, body = her notes, links, awards, screenshots).
Screenshots sit next to each page's index.html as <name>.jpg.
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
        "summary": "A Washington Post investigation into U.S. military drone crashes around the world.",
        "quote": (
            "Since 2001, the U.S. military has had a problem with drones crashing around the world. "
            "Last year, though, set a record for Air Force drone crashes. All told, 20 large Air Force "
            "drones were destroyed or badly damaged in accidents last year, the worst annual toll ever, "
            "according to a Washington Post investigation. Driving the increase was a rise in mishaps "
            "involving the Air Force\u2019s most advanced \u201chunter-killer\u201d drone, the Reaper."
        ),
        "body": [],
        "links": [
            ("See the full project", "https://www.washingtonpost.com/graphics/national/drone-crashes/database/"),
            ("Read the related story", "http://www.washingtonpost.com/sf/investigative/2014/06/20/when-drones-fall-from-the-sky/"),
        ],
        "awards": [
            "Best American Infographics 2014",
            "SND36 Award of Excellence for Combination Print & Digital",
            "SND36 Award of Excellence for Breaking/Daily News: Single-subject project",
            "Malofiej 23 Silver for Features",
        ],
        "images": ["drones01", "drones02", "drones04", "drones05", "drones06", "drones07", "drones08"],
    },
    {
        "path": "projects/2014/11/9/the-nword-project",
        "title": "The n-word: an interactive project",
        "award": "Emmy nomination, 2015",
        "summary": "A team of Washington Post journalists explored the history of the n-word, its evolution and its place in American vernacular today.",
        "quote": (
            "After the National Football League made the controversial decision to ban the n-word on the "
            "field this year, a team of Washington Post journalists explored the history of the word, its "
            "evolution and its place in American vernacular today."
        ),
        "body": [],
        "links": [
            ("See the full project", "https://www.washingtonpost.com/wp-dre/features/the-n-word"),
        ],
        "awards": [
            "Emmy 2015 nomination for New Approaches: Documentaries",
            "SND36 Gold for Use of Multimedia",
            "SND36 Silver for Combination Print & Digital",
            "Society for Features Journalism First Place for Digital Innovation 2014",
            "Society for Features Journalism Third Place for Integrated Storytelling",
            "White House News Photographers Association First Place for Best Multimedia Package",
            "Online Journalism Award finalist for Excellence and innovation in visual digital storytelling, large",
        ],
        "images": ["nword03", "nword04", "nword06", "nword07", "nword08", "nword09", "nword10",
                   "nword12", "nword13", "nword14", "nword15", "nword16", "nword17", "nword18", "nword19"],
    },
    {
        "path": "projects/2015/3/20/shaken-science",
        "title": "Shaken Science",
        "award": "SND Awards of Excellence",
        "summary": "A Washington Post investigation, with Northwestern University\u2019s Medill Justice Project, into the disputed science behind Shaken Baby Syndrome.",
        "quote": (
            "Doctors and engineers have challenged the science behind Shaken Baby Syndrome for more than a "
            "decade, but the disputed diagnosis is still being used to help build murder and abuse cases "
            "nationwide. The Washington Post, in an investigation with journalists at Northwestern "
            "University\u2019s Medill Justice Project, for the first time identified 200 criminal cases in "
            "47 states that ended when charges were dropped or dismissed, defendants were found not guilty "
            "or convictions were overturned."
        ),
        "body": [
            "I oversaw the design and development of this project, and pitched in on some of the development towards the end.",
        ],
        "links": [
            ("See the full project", "https://www.washingtonpost.com/graphics/investigations/shaken-baby-syndrome/"),
        ],
        "awards": [
            "SND37 Award of Excellence for Combination Print & Digital",
            "SND37 Award of Excellence for Use of Multimedia",
        ],
        "images": ["shakenscience02", "shakenscience03", "shakenscience04", "shakenscience05", "shakenscience06",
                   "shakenscience07", "shakenscience08", "shakenscience09", "shakenscience10"],
    },
    {
        "path": "projects/2014/12/3/refuge-18-stories-from-the-syrian-exodus",
        "title": "Refuge: 18 stories from the Syrian exodus",
        "award": "Malofiej Bronze · OJA finalist",
        "summary": "A story gallery of Syrian refugees\u2019 voices, built for The Washington Post.",
        "quote": (
            "A child broken. Homes destroyed. Millions of lives upended. Syria\u2019s refugee crisis is "
            "altering the Middle East."
        ),
        "body": [
            "Reporter Kevin Sullivan and photographer Linda Davidson had an idea for a series of stories and "
            "held a brainstorm before their reporting trip to Syria. They came back with powerful photographs "
            "and an interest in showing the voices of Syrian refugees outside our standard article template. "
            "Tim Wong mocked up this \u201cstory gallery\u201d experience, and I worked with our WordPress "
            "developer Connor Jennings to build out the templates.",
        ],
        "links": [
            ("See the full project", "http://www.washingtonpost.com/sf/syrian-refugees/story/refuge/"),
        ],
        "awards": [
            "Malofiej 22 Bronze for Features",
            "Online Journalism Award finalist for Feature (large)",
            "SND35 Award of Excellence for Coverage Features",
            "SND35 Silver for Organization portfolio",
        ],
        "images": ["refugee02", "refugee03", "refugee07", "refugee08", "refugee09", "refugee10",
                   "refugee11", "refugee12", "refugee13", "refugee14"],
    },
    {
        "path": "projects/2014/9/8/homes-for-the-taking-liens-loss-and-profiteers",
        "title": "Homes for the Taking",
        "award": "GEN Data Journalism Award 2014",
        "summary": "A Washington Post investigation into how the District sold small tax debts to investors, and residents lost their homes.",
        "quote": (
            "Too old, too tired and not enough money to fight. The District sold their small debts to "
            "investors, now their homes are gone for good."
        ),
        "body": [],
        "links": [
            ("See the full project", "http://www.washingtonpost.com/sf/investigative/2013/09/08/left-with-nothing/"),
        ],
        "awards": [
            "Global Editors Network 2014 Data Journalism Award winner for best data-driven investigation",
            "Online Journalism Awards finalist for the University of Florida Award in Investigative Data Journalism (large)",
            "SND35 Award of Excellence for Coverage Features",
            "SND35 Silver for Organization portfolio",
        ],
        "images": ["taxliens01", "taxliens02", "taxliens03", "taxliens04",
                   "taxliens05", "taxliens06", "taxliens07", "taxliens08"],
    },
    {
        "path": "projects/2013/8/10/the-perils-of-great-falls",
        "title": "The perils of Great Falls",
        "award": "Malofiej Silver",
        "summary": "From thundering falls to placid-looking shallows, deadly hazards lurk in water all along the Potomac River Gorge.",
        "quote": (
            "From thundering falls to placid-looking shallows, deadly hazards lurk in water all along the "
            "Potomac River Gorge."
        ),
        "body": [
            "This project was a graphics collaboration. I helped work out the digital presentation and the "
            "right UI, with editing and suggestions from the rest of the team, and built the page with HTML, "
            "CSS and light JavaScript.",
        ],
        "links": [
            ("See the full project", "http://www.washingtonpost.com/wp-srv/special/local/the-perils-of-great-falls/"),
        ],
        "awards": [
            "Malofiej 22 Silver for Features",
            "SND35 Award of Excellence for Use of Multimedia",
        ],
        "images": ["greatfalls01", "greatfalls02", "greatfalls03", "greatfalls04", "greatfalls05",
                   "greatfalls06", "greatfalls07", "greatfalls08", "greatfalls09"],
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
<meta property="og:image" content="{image}">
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
    title = p["title"]
    out = []
    if p["quote"]:
        out.append(f'  <blockquote class="dek"><p>{escape(p["quote"])}</p><footer>The Washington Post</footer></blockquote>')
    for para in p["body"]:
        out.append(f"  <p>{escape(para)}</p>")
    if p["links"]:
        btns = "".join(
            f'<a class="btn {"btn-plum" if i == 0 else "btn-outline"}" href="{escape(url)}">{escape(label)} →</a>'
            for i, (label, url) in enumerate(p["links"])
        )
        out.append(f'  <p class="actions">{btns}</p>')
    if p["awards"]:
        items = "".join(f"<li>{escape(a)}</li>" for a in p["awards"])
        out.append(f'  <h2 class="awards-h">Awards and recognition</h2>\n  <ul class="awards">{items}</ul>')
    if p["images"]:
        figs = "\n".join(
            f'    <img src="{href(p)}{name}.jpg" width="1000" height="608" loading="{"eager" if i == 0 else "lazy"}" '
            f'alt="Screenshot {i + 1} of {len(p["images"])} from {escape(title)}">'
            for i, name in enumerate(p["images"])
        )
        out.append(f'  <h2 class="shots-h">Screenshots</h2>\n  <div class="shots">\n{figs}\n  </div>')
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
            image=SITE + href(p) + p["images"][0] + ".jpg" if p["images"] else SITE + "/og.png",
            details=details(p),
            others=others,
        )
        out = ROOT / p["path"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(html)
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    build()
