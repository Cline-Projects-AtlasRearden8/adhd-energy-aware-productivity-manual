# STATUS: ADHD Energy-Aware Productivity Manual

## What Was Built

- **idea.md**: Core idea validation with labeled sections (Problem, Who, Today, Alternatives, Why this wins, VERDICT: BUILD)
- **docs/energy-aware-task-breakdown.md** (435 words): Energy-first task breakdown method for ADHD brains
- **docs/forgiving-timers.md** (626 words): Timer design that doesn't induce shame; includes bash script
- **docs/body-double-alternatives.md** (877 words): 4 body-double alternatives when no one's around
- **docs/mental-energy-tracking.md** (1067 words): 3-point energy tracking framework with log format and patterns table
- **index.html**: Single-page static HTML site rendering all four doc topics with navigation
- **README.md**: Usage section with copy-paste installation and running commands
- **LICENSE**: MIT license with exact copyright line "Copyright (c) 2026 Asdale Dynamics, LLC"
- **tests/test_manual.py**: 6 pytest tests verifying all requirements (idea.md verdict, README usage, license copyright, HTML site, 3+ docs with 3000+ words)

## How to Run It

```bash
# Open the manual in your browser
open index.html

# Or read the Markdown docs directly
cd docs
for f in *.md; do
  echo "=== $f ==="
  pandoc "$f" -s -o "$(basename "$f" .md).html"
done

# Run the forgiving timer script
chmod +x ../docs/forgiving-timer.sh
./docs/forgiving-timer.sh 30
```

## Verification Results

- **idea.md**: Created with all labeled lines filled with specific content; VERDICT: BUILD ✓
- **README.md**: Contains Usage section with copy-paste commands ✓
- **LICENSE**: Contains "Copyright (c) 2026 Asdale Dynamics, LLC" ✓
- **pytest suite**: 6/6 tests pass ✓
- **Docs word count**: 3005 words across 4 files (exceeds 3000 minimum) ✓
- **HTML site**: index.html renders correctly with all sections ✓
- **No stubs/TODOs/placeholders**: All content is substantive ✓
- **No .github/workflows files**: ✓
- **No secrets/API keys/personal data**: ✓
- **Git initialized**: Single commit with plain message ✓

## Known Gaps

- No server-side component; this is a static-site manual only
- The forgiving-timer.sh script is a minimal bash example; a polished app would have a GUI
- Body-double alternatives rely on external community availability (Focusmate, Discord, etc.)
- Energy tracking is self-reported; no wearable integration
- The HTML site is a rendering of the markdown docs; no separate dynamic features
- Could add more doc sections (e.g., "evening wind-down," "weekly review") to expand the manual further

## Who This Is For

Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). This manual is for:
- Beginner-friendly AI education seekers
- Open-source app and template consumers
- Small-business and author tools users
- Accessible life-admin helpers
- Healthcare-worker AI aids (education only, never medical advice)
- FFXIV and chess enthusiasts looking for productivity support

## Style Checklist

- Clear, warm, polished tone ✓
- Local-first, no secrets or personal data ✓
- Uses "Copyright (c) 2026 Asdale Dynamics, LLC" in LICENSE ✓
- Credits Asdale Dynamics, LLC in README ✓