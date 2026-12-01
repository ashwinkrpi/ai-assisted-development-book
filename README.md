<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="images/banner-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="images/banner-light.png">
  <img alt="AI-Assisted Development Book" src="images/banner-light.png" width="100%">
</picture>

# AI Assisted Development Book — Volume 1

### *Part 1: Foundations of AI-Assisted Software Development*

[![Volume](https://img.shields.io/badge/Volume-1-6f42c1?style=for-the-badge)](#-release-plan)
[![Release](https://img.shields.io/badge/Release-v1.0.0-orange?style=for-the-badge)](https://github.com/ashwinkrpi/ai-assisted-development-book/releases/tag/v1.0.0)
[![Chapters](https://img.shields.io/badge/Chapters-0%E2%80%936-blue?style=for-the-badge)](https://book.somaari.in/)
[![Site](https://img.shields.io/badge/Site-book.somaari.in-success?style=for-the-badge)](https://book.somaari.in/)
[![Examples](https://img.shields.io/github/actions/workflow/status/ashwinkrpi/ai-assisted-development-book/examples.yml?branch=main&label=Examples&style=for-the-badge)](https://github.com/ashwinkrpi/ai-assisted-development-book/actions/workflows/examples.yml)
[![License](https://img.shields.io/badge/License-CC%20BY--NC--SA%204.0%20%2B%20MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 👋 Welcome

Software engineering is evolving rapidly, and AI is changing how we design, build, test, deploy, and maintain software.

This repository contains the **AI Assisted Development Book**, built around a simple principle:

> **AI is a force multiplier — not a replacement for engineering judgment.**

The book is released one **part** at a time, and each part is published as its own **volume**. **Volume 1** is **Part 1: Foundations**, which has six chapters, from what AI-assisted development is through building your first complete project. It is publication-ready: every chapter has a hands-on lab, the runnable code is tested in CI, and every output shown comes from a real run.

### Who this book is for

Developers who have written multi-file projects and want to adopt AI coding tools without giving up engineering discipline. No AI or machine-learning background is needed. The examples use Python (modules, virtual environments, `pytest`), git, and the command line; if any of those are new to you, start with [the Python tutorial](https://docs.python.org/3/tutorial/) (including [Virtual Environments and Packages](https://docs.python.org/3/tutorial/venv.html)), [*Pro Git*](https://git-scm.com/book/en/v2) (chapters 1–3), and [MDN's command line crash course](https://developer.mozilla.org/en-US/docs/Learn_web_development/Getting_started/Environment_setup/Command_line). New to AI tools? Begin with [Chapter 0 — Before You Begin](https://book.somaari.in/00-before-you-begin/).

📖 **Read it online:** [book.somaari.in](https://book.somaari.in/)

---

## 📖 Release Plan

The series is planned as **three self-contained volumes**, published one part at a time:

| Volume | Part | Chapters | Status |
|---|---|---|---|
| **Volume 1** | **Part 1 — Foundations** | 0–6 | ✅ Released — v1.0.0 (October 2026) |
| **Volume 2** | **Part 2 — Prompting and Core Development Tasks** | 7–15 | 🔜 Planned (in progress) |
| **Volume 3** | **Part 3 — Agentic Engineering, Architecture, and Production Systems** | 16–23 | 🔜 Planned |

Chapter titles for Volumes 2–3 are working outlines and may evolve as each volume is written and tested.

Each volume stands on its own. You don't need later volumes to get value from earlier ones.

---

## 📘 What's in Volume 1

| Chapter | Covers |
|---|---|
| [0 — Before You Begin](https://book.somaari.in/00-before-you-begin/) | Who the book is for, the three kinds of AI coding tools, choosing and setting one up, privacy settings, and prompting basics |
| [1 — Introduction to AI-Assisted Software Development](https://book.somaari.in/01-foundations/01-introduction/) | What AI-assisted development is (and isn't), the four principles behind the book, a password-reset case study, and the eight-step workflow used throughout |
| [2 — Why AI Is Transforming Software Development](https://book.somaari.in/01-foundations/02-why-ai-is-transforming-software-development/) | Why organizations adopt AI, where it adds value and where it doesn't, a legacy-modernization case study, and adoption principles |
| [3 — Understanding Large Language Models for Software Engineers](https://book.somaari.in/01-foundations/03-understanding-large-language-models/) | Tokens, context windows, training versus inference, why hallucinations happen, and practical guidelines |
| [4 — The AI-Assisted Software Development Lifecycle](https://book.somaari.in/01-foundations/04-ai-assisted-software-development-lifecycle/) | AI in each phase of the SDLC, prompt patterns, human quality gates enforced in CI, and working safely with AI agents |
| [5 — Building Your AI-Assisted Development Environment](https://book.somaari.in/01-foundations/05-building-your-ai-assisted-development-environment/) | Editor and tooling setup, project layout, security, and a local AI stack on a Raspberry Pi 5 |
| [6 — Your First AI-Assisted Software Project](https://book.somaari.in/01-foundations/06-your-first-ai-assisted-software-project/) | Building a command-line Notes Manager in a real, reviewed AI session, with tests and documentation |

Every chapter ends with a hands-on lab and review questions. A [glossary](https://book.somaari.in/glossary/) defines the AI terms used throughout.

---

## 🔜 What's Planned for Volume 2

**Part 2 — Prompting and Core Development Tasks.** It starts with prompt engineering and communicating with AI, then applies those skills to requirements, design, code, debugging and testing. None of these chapters are published yet; the titles below are the planned outline.

| Chapter | Covers |
|---|---|
| 7 — Prompt Engineering for Software Engineers | How to write prompts that give the AI the context, goal and constraints it needs |
| 8 — Advanced Prompting Techniques | Alternatives to chain-of-thought, task decomposition, structured outputs and prompt libraries |
| 9 — Context Management for AI-Assisted Development | How project context shapes what the AI produces, and how to supply and trim it |
| 10 — Conversational Workflows | Working with AI across long, multi-step conversations |
| 11 — AI-Assisted Requirements Engineering | Turning vague requests into clear, checkable requirements |
| 12 — AI-Assisted Architecture and System Design | Comparing design alternatives and trade-offs with AI |
| 13 — AI-Assisted Code Generation | Turning approved designs into production-quality code |
| 14 — AI-Assisted Debugging and Troubleshooting | Diagnosing failures with AI and verifying the fix |
| 15 — AI-Assisted Testing and Quality Assurance | Generating and reviewing tests, and checking what they cover |

## 🗺️ What's Planned for Volume 3

**Part 3 — Agentic Engineering, Architecture, and Production Systems.** Moves from single-feature workflows to evaluating tools, designing agentic and retrieval systems, building production-grade and AI-native services, and governing AI across a team.

| Chapter | Covers |
|---|---|
| 16 — Choosing and Combining AI Tools | Evaluating chat assistants, editor autocomplete, agentic CLIs, and local models on your own codebase; team cost and privacy trade-offs |
| 17 — Autonomous Agents and Tool Protocols | Agentic loops, sandboxing, permissions, Model Context Protocol (MCP), and failure recovery |
| 18 — Retrieval, Memory, and Context Engineering | Retrieval-augmented generation (RAG), codebase indexing, persistent project memory, and knowledge management |
| 19 — Building a Production Web Service | End-to-end backend API with AI assistance: contracts, migrations, authentication, and CI/CD |
| 20 — Building an AI-Native Application | Integrating LLMs into software you ship: structured outputs, evals, fallbacks, latency, and cost controls |
| 21 — Evaluating AI Systems and Workflows | Regression benchmarks, automated evals, and measuring delivery stability alongside speed |
| 22 — Security, Governance, and Team Standards | Supply-chain defense, secret/IP boundaries, review policy, and organizational adoption |
| 23 — Long-Term Maintainability and the Road Ahead | Controlling AI-driven complexity debt, evolving team habits, and principles that outlast tool churn |

---

## 📂 Repository Structure

```text
src/
├── pages/                # Astro pages: home card grid (index.astro) and 404.astro
├── content/docs/         # book source (published by Astro Starlight)
│   ├── ai-assisted-development/
│   │   └── index.md      # Volume 1 overview
│   ├── 00-before-you-begin.md
│   ├── glossary.md
│   └── 01-foundations/
│       ├── 01-introduction.md
│       ├── 02-why-ai-is-transforming-software-development.md
│       ├── 03-understanding-large-language-models.md
│       ├── 04-ai-assisted-software-development-lifecycle.md
│       ├── 05-building-your-ai-assisted-development-environment.md
│       └── 06-your-first-ai-assisted-software-project.md
├── components/           # Starlight overrides: somaari theme picker, header, footer
├── styles/               # somaari theme tokens and fonts for Starlight
└── data/
    ├── books.json        # book catalog rendered on the home page
    └── themes.json       # theme list, seasonal schedule and fonts to preload (from somaari-common)
public/                   # robots.txt, _headers (security headers), favicon.svg
└── theme/                # committed copy of the somaari themes and fonts (from somaari-common)
examples/                 # runnable companion code, tested in CI
├── ch04-password-reset/
└── ch06-notes-manager/
transcripts/              # verbatim AI session behind Chapter 6
scripts/
├── check.sh              # the full check: examples, script tests, build, site checks
├── check_examples.py     # checks chapter code matches examples/
├── check_site.py         # checks the built site (paths, anchors, headers, search)
├── make_redirects.py     # writes redirect pages for the old GitHub Pages URLs
└── sync-common.sh        # copies themes and fonts from somaari-common
images/                   # README banner images
.github/workflows/
├── site.yml              # builds the site and deploys it to Cloudflare
└── examples.yml          # runs the example tests
astro.config.mjs          # site configuration and sidebar
wrangler.jsonc            # Cloudflare Workers configuration
package.json
CHANGELOG.md
CONTRIBUTING.md
LICENSE
README.md
```

---

## 🌐 Building the Site Locally

The site is built with [Astro](https://astro.build) and [Starlight](https://starlight.astro.build), styled with the somaari themes. You need Node.js (the version in `.node-version`).

```bash
npm ci                # install the locked dependencies
npm run dev           # preview with live reload
npm run build         # build the site into dist/
sh scripts/check.sh   # the full check that CI runs
```

`npm run dev` prints the local address to open (by default `http://localhost:4321`). Every push and pull request runs `sh scripts/check.sh` through `.github/workflows/site.yml`, and pushes to `main` deploy the live site to Cloudflare.

---

## 🚀 Getting Started

1. Read [Chapter 0](https://book.somaari.in/00-before-you-begin/) if you're new to AI tools, then [Chapter 1](https://book.somaari.in/01-foundations/01-introduction/), or browse the [live site](https://book.somaari.in/).
2. Do the hands-on lab at the end of each chapter.
3. Apply the eight-step workflow from Chapter 1 to a small task in your own work.

---

## 🤝 Contributing

Pull requests are limited to collaborators, so outside pull requests can't be opened. Corrections, suggestions and bug reports are very welcome in [Issues](https://github.com/ashwinkrpi/ai-assisted-development-book/issues); please read **[CONTRIBUTING.md](CONTRIBUTING.md)** before opening one. You're also welcome to fork the repository for your own use.

---

## 📜 License

- **Book content** (`src/content/docs/`, `images/`, `transcripts/` and this README) is licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). You may share and adapt it for non-commercial purposes, with attribution, under the same license.
- **Commercial use**, including selling print or ebook editions, requires written permission from the author.
- **Code** (`examples/`, `scripts/`, CI and tooling, and the code listings in the chapters that also appear in `examples/`) is licensed under the MIT License.

See [LICENSE](LICENSE) for the full terms, and [CHANGELOG.md](CHANGELOG.md) for how licensing changed between releases.

**How to cite or attribute:** Ashwin Koppam Raghavendra, *AI Assisted Development Book — Volume 1*, 2026, https://book.somaari.in/, licensed under CC BY-NC-SA 4.0.

---

## ⭐ Support

If you found this volume useful:

- ⭐ Star the repository
- 🍴 Fork it
- 💬 Share it with your team
- 🚀 Watch for Volume 2

---

<div align="center">

**Build responsibly. Learn continuously. Ship confidently.**

</div>
