# eschow.com

Static homepage for Emily Mitnick. Plain HTML and CSS, no build step. Copy comes from the Dec 18, 2026 design canvas.

## Edit
- Copy: `index.html`. Colors and sizes: the variables at the top of `style.css`.
- Headshot: save a 4:5 portrait as `headshot.jpg`, then follow the comment in the hero section of `index.html`.
- Social image: add a 1200x630 `og.png` (the page already points to it).
- Newsroom project titles: add links to each project URL from the old site (see the TODO in `index.html`).

## Deploy on GitHub Pages
1. Create a repo (for example `eschow/eschow.github.io`) and push these files to `main`.
2. Repo Settings > Pages > Deploy from branch > `main` / root. The `CNAME` file already says `eschow.com`.
3. At the DNS host for eschow.com (Squarespace Domains > DNS Settings), replace the old Squarespace records:
   - four `A` records for `@`: 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153
   - a `CNAME` for `www` pointing to `eschow.github.io`
4. Back in Pages, wait for the DNS check to pass, then tick Enforce HTTPS.

Check GitHub's current Pages docs for these IPs before changing DNS.

Old URLs such as /pet-photography will land on `404.html`, which redirects to the homepage.
