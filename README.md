# focus

[![Unofficial community project](https://img.shields.io/badge/unofficial-community%20project-c5f24a?labelColor=0a0a0b)](https://bnelford.github.io/focus/)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fbnelford.github.io%2Ffocus%2F&label=site)](https://bnelford.github.io/focus/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-555)](LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-555)](LICENSE-DOCS)
[![Last commit](https://img.shields.io/github/last-commit/bnelford/focus)](https://github.com/bnelford/focus/commits/main)

Front page for the unofficial FOCUS community resources at https://bnelford.github.io/focus/: [explainers](https://github.com/bnelford/focus-explainers), [tools](https://github.com/bnelford/focus-tools), [gap analyses](https://github.com/bnelford/focus-gap-analyses), and [ecosystem](https://github.com/bnelford/focus-ecosystem).

## Shared chrome

Every page of the five sites carries the same top bar (the four sections plus the specification), a section row inside a section, breadcrumbs from the site root, the unofficial notice with a Disclaimer link, the standard footer, a "Page | Section | FOCUS community (unofficial)" title, and canonical and social tags with `assets/og-default.png`. `scripts/sync_chrome.py` holds all of it and writes it into the hand-built sites (this repo, focus-explainers, focus-tools, focus-ecosystem) from sibling checkouts. It also writes `sitemap.xml` and `robots.txt` here:

```sh
(cd ../focus-gap-analyses && python3 scripts/build_pages.py)   # first, so the sitemap sees it
python3 scripts/sync_chrome.py ..
```

focus-gap-analyses renders the same chrome from its own `scripts/build_pages.py`; change `SUITE_SECTIONS`, `FOOTER`, and `social_meta` there along with the matching parts here. The chrome needs bf v1.2 or later. `404.html` here serves missing pages on the whole site.

Styled with [bf](https://github.com/bnelford/bf-design-system). Code is MIT; written documentation is CC BY 4.0.
