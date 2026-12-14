# beau-finopsorg.github.io

[![Unofficial community project](https://img.shields.io/badge/unofficial-community%20project-c5f24a?labelColor=0a0a0b)](https://beau-finopsorg.github.io/)
[![Website](https://img.shields.io/website?url=https%3A%2F%2Fbeau-finopsorg.github.io%2F&label=site)](https://beau-finopsorg.github.io/)
[![Code: MIT](https://img.shields.io/badge/code-MIT-555)](LICENSE)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-555)](LICENSE-DOCS)
[![Last commit](https://img.shields.io/github/last-commit/beau-finopsorg/beau-finopsorg.github.io)](https://github.com/beau-finopsorg/beau-finopsorg.github.io/commits/main)

Front page for the unofficial FOCUS community resources at https://beau-finopsorg.github.io/: [explainers](https://github.com/beau-finopsorg/focus-explainers), [tools](https://github.com/beau-finopsorg/focus-tools), [gap analyses](https://github.com/beau-finopsorg/focus-gap-analyses), and [ecosystem](https://github.com/beau-finopsorg/focus-ecosystem).

## Shared navigation

Every page of the five sites carries the same top bar (the four sections plus the specification) and, inside a section, a second row with that section's pages. `scripts/sync_nav.py` holds the section list and writes the nav into the hand-built sites (this repo, focus-explainers, focus-tools, focus-ecosystem) from sibling checkouts:

```sh
python3 scripts/sync_nav.py ..
```

focus-gap-analyses renders the same markup from its own `scripts/build_pages.py`; change `SUITE_SECTIONS` there along with `SECTIONS` here. The nav needs bf v1.2 or later.

Styled with [bf](https://github.com/beau-finopsorg/bf-design-system). Code is MIT; written documentation is CC BY 4.0.
