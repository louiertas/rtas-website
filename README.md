# RTAS website

Website of Robledo Tax and Accounting Services (rtas.ph).

- index.html: the whole site (pages, tax calculator, contact form)
- logo-light.png, louie.jpg: images

## How the site is built (since Dec 2026)
- Edit `src/site.html` (the single source), then run `python3 tools/build.py`.
- The build writes one folder per page (`/about/`, `/registration-guide/`, `/services/<id>/` ...) with its own title, description, canonical URL, Open Graph tags and structured data, plus `sitemap.xml`, `robots.txt` and `404.html`.
- Old `/#page` links redirect to the new addresses automatically.
