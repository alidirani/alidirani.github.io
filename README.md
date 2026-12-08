# alidirani.github.io

My website: what I do, the services I sell, my open-source work and four case studies.

It's one static page: HTML and CSS, no build step, no JavaScript, no tracking, light and dark
themes from the visitor's settings. GitHub Pages serves it from `main`.

- `index.html`, `styles.css`, `404.html`, `favicon.svg`: the site.
- `scripts/check_site.py`: run by CI on every change. Pages parse, in-page links point at real
  ids, local files exist, external links are https, no placeholder is left.

## Custom domain

Once the domain is registered:
1. Add a `CNAME` file containing the domain (e.g. `alidirani.com`).
2. At the DNS provider: four `A` records for the apex to GitHub Pages' addresses
   (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153), and a `CNAME` for `www`
   to `alidirani.github.io`.
3. In the repository's Pages settings, set the domain and turn on "Enforce HTTPS".

Check the addresses against GitHub's Pages documentation before you set them.
