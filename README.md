# aifunfacts

Companion site for the Instagram page [@aifunfacts2026](https://www.instagram.com/aifunfacts2026/): one page, **India Startups**, with a collapsible section per domain.

- `topics/<domain>.md`: one Markdown file per domain (first line `# Title`, optional italic one-liner, then the content). Current: `drone-startups.md`.
- `build.py`: renders every topic into `index.html`. Edit the Markdown, run `python3 build.py`, commit, push.
- Deep link to a domain with a hash: `/#drone-startups`.

Published with GitHub Pages from `main`.
