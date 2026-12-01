# Changelog

## v1.2.0 — 2026-12-01

### Editorial & Series Structure

- Consolidated the series roadmap from six volumes to three self-contained volumes (Volume 1: Foundations, Chapters 0–6; Volume 2: Prompting and Core Development Tasks, Chapters 7–15; Volume 3: Agentic Engineering, Architecture, and Production Systems, Chapters 16–23).
- Recalibrated the prerequisite statements across the README, Volume 1 overview, Chapter 0, and Chapter 1, and added collapsible reference answers to every chapter's Review Questions.
- Tightened Chapter 1–2 overlap, resolved the Chapter 3 lab's forward dependency on Chapter 5, added the full `app/auth/password_reset.py` implementation and an illustrative `AGENTS.md` to Chapter 4, clarified Chapter 5's workstation vs. Raspberry Pi 5 scope and Continue setup, and condensed Chapter 6's repetitive test listings via verified excerpts.
- Expanded the glossary with `ADR`, `CI`, `Diff`, `Reasoning model`, `SDLC`, `Slopsquatting`, `Vibe coding`, and `Weights`.

### Site & Tooling

- Fixed CI git checkout depth (`fetch-depth: 0`) so Starlight's `lastUpdated` dates reflect real commit history, removed the duplicate `404.md` route, added `# excerpt:` support to `scripts/check_examples.py`, added `og:image` social metadata, and added print-friendly CSS rules.

## v1.1.0 — 2026-11-18

### Site

- The site moves from MkDocs Material on GitHub Pages to Astro Starlight on Cloudflare at https://book.somaari.in/, styled with the somaari themes and self-hosted fonts. Every page path and heading anchor stays the same.
- The old GitHub Pages URLs redirect to the matching pages on the new site, keeping the `#anchor`.
- The book source moves from `chapters/` to `src/content/docs/`. Preview with `npm run dev`; `sh scripts/check.sh` replaces `mkdocs build --strict`. `mkdocs.yml` is removed.

### Licensing

- From this commit, book content is licensed under CC BY-NC-SA 4.0. Copies obtained earlier under CC BY 4.0 (including v1.0.0) keep the rights granted at that time.
- Code (`examples/`, `scripts/`, CI and tooling) stays under the MIT License. Code listings in the chapters that also appear in `examples/` are additionally available under MIT.
- Commercial use of the book content, including print or ebook editions, requires written permission from the author.

See [LICENSE](LICENSE) for the full terms.

## v1.0.0 — 2026-10-03

- First release of Volume 1 (Part 1: Foundations), Chapters 0–6 and the glossary.
