# ADHD Energy-Aware Productivity Manual

A substantive beginner manual with genuinely accessible, low-energy productivity strategies for ADHD brains: energy-aware task breakdown, forgiving timers, body-double alternatives, and mental energy tracking—no shame, no neurotypical assumptions.

**Copyright 2026 Asdale Dynamics, LLC**

---

## Usage

Copy-paste these commands to get started:

```bash
# Open the manual in your browser
open index.html

# Or read the Markdown docs
cd docs
for f in *.md; do
  echo "=== $f ==="
  pandoc "$f" -s -o "$(basename "$f" .md).html"
done

# Run the forgiving timer script
chmod +x ../docs/forgiving-timer.sh
./docs/forgiving-timer.sh 30
```

---

## Quick Start

Open `index.html` in any modern browser to read the static HTML site, or read the Markdown docs directly in your favorite Markdown viewer.

```bash
# Open the manual in your browser
open index.html

# Or read the Markdown docs
cd docs
for f in *.md; do
  echo "=== $f ==="
  pandoc "$f" -s -o "$(basename "$f" .md).html"
done

# Run the forgiving timer script
chmod +x ../docs/forgiving-timer.sh
./docs/forgiving-timer.sh 30
```

---

## Contents

- [energy-aware-task-breakdown.md](docs/energy-aware-task-breakdown.md) — Match tasks to your energy vector
- [forgiving-timers.md](docs/forgiving-timers.md) — Timer design that works with ADHD brains
- [body-double-alternatives.md](docs/body-double-alternatives.md) — Body-double alternatives when no one's around
- [mental-energy-tracking.md](docs/mental-energy-tracking.md) — Track mental energy in three states: ↑ / → / ↓

---

## Installation

No installation needed. This is a static HTML site and Markdown documentation set. Just open `index.html` in any modern browser, or read the `.md` files in your favorite Markdown viewer.

---

## Development

```bash
# View the manual as a single HTML file (requires pandoc)
pandoc docs/*.md -s -o manual.html

# Lint Markdown (if markdownlint is installed)
markdownlint docs/*.md
```

---

## License

[MIT](LICENSE)

---

## Who This Is For

Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). His book *The Massive AI Manual* and hub site dylanasdale.github.io explain AI "like a friend would": plain English, step by step, never condescending.

LLC focus: beginner-friendly AI education, books and guides, and practical tools that the LLC can publish or sell.

This manual is for:
- Substitute beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

---

## Style

Clear, warm, polished, tested, local-first, no secrets or personal data. Uses "Copyright (c) 2026 Asdale Dynamics, LLC" in LICENSE files and credits Asdale Dynamics, LLC in READMEs.