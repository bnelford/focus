# Contributing

This repo holds the front page of the FOCUS community sites, the shared navigation, and the sitemap. See [DISCLAIMER.md](DISCLAIMER.md).

## Where to report

- A problem with a section's content goes to that section's repo: [focus-explainers](https://github.com/beau-finopsorg/focus-explainers), [focus-tools](https://github.com/beau-finopsorg/focus-tools), [focus-gap-analyses](https://github.com/beau-finopsorg/focus-gap-analyses), or [focus-ecosystem](https://github.com/beau-finopsorg/focus-ecosystem).
- A problem with the front page, the shared navigation, footer, or notice, or a broken link across sites: open a [site issue](https://github.com/beau-finopsorg/beau-finopsorg.github.io/issues/new?template=site-issue.yml) here.

## Pull requests

- Keep each pull request small and about one thing.
- The navigation, notice, footer, titles, and social tags on every page are generated. Change `scripts/sync_chrome.py` (and `scripts/build_pages.py` in focus-gap-analyses), then run it; don't edit those blocks by hand.
- Do not add logos, trademark symbols, or official-looking footers.
- Write plainly. No marketing language.

## Licenses

By contributing, you agree that code is under MIT and written documentation is under CC BY 4.0. See [LICENSE-NOTES.md](LICENSE-NOTES.md).
