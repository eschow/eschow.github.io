# esmitnick.com

Static homepage for Emily Mitnick, published with GitHub Pages from the `master` branch. Plain HTML and CSS, no build step. Pushing to `master` updates the live site in a minute or two.

## Edit
- Copy: `index.html`. Colors and sizes: the variables at the top of `style.css`.
- Headshot: `headshot.jpg` (4:5 portrait, 760x950).
- Social image: add a 1200x630 `og.png` (the page already points to it).
- Newsroom project pages: `projects/YYYY/M/D/slug/index.html`, at the same paths as on the old eschow.com site. They are generated: edit `PROJECTS` in `tools/build_projects.py`, run `python3 tools/build_projects.py`, and commit the result. Screenshots sit next to each page as `<name>.jpg`.

## Domains
- Primary: `esmitnick.com` (the `CNAME` file). GitHub Pages serves one custom domain per site.
- `eschow.com` can't be a second domain on this site. Forward it to `https://esmitnick.com` at the registrar or DNS host. If the forward keeps the path, old project links (`eschow.com/projects/...`) land on the rebuilt project pages; a plain redirect sends every old link to the homepage.
- GitHub's DNS records for the apex domain: four `A` records for `@` (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153) and a `CNAME` for `www` pointing to `eschow.github.io`. Check GitHub's current Pages docs before changing DNS.
- Email: `hello@esmitnick.com` forwards through ImprovMX. Keep its MX records when you change DNS.
- Old URLs such as `/pet-photography` land on `404.html`, which redirects to the homepage.
