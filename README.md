# esmitnick.com

Static homepage for Emily Mitnick, published with GitHub Pages from the `master` branch. Plain HTML and CSS, no build step. Pushing to `master` updates the live site in a minute or two.

## Edit
- Copy: `index.html`. Colors and sizes: the variables at the top of `style.css`.
- Headshot: `headshot.jpg` (4:5 portrait, 760x950).
- Social image: add a 1200x630 `og.png` (the page already points to it).
- Newsroom project titles: add links to each project URL from the old site (see the TODO in `index.html`).

## Domains
- Primary: `esmitnick.com` (the `CNAME` file). GitHub Pages serves one custom domain per site.
- `eschow.com` can't be a second domain on this site. Forward it to `https://esmitnick.com` at the registrar or DNS host. That is a plain redirect, so old deep links land on the homepage.
- GitHub's DNS records for the apex domain: four `A` records for `@` (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153) and a `CNAME` for `www` pointing to `eschow.github.io`. Check GitHub's current Pages docs before changing DNS.
- Email: `hello@esmitnick.com` forwards through ImprovMX. Keep its MX records when you change DNS.
- Old URLs such as `/pet-photography` land on `404.html`, which redirects to the homepage.
