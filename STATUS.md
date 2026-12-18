STATUS

## What Was Built

A substantive beginner manual and static HTML site for birders and nature journalers managing sighting lists, ID uncertainties, seasonal patterns, and sketch notes across apps and paper, with AI-assisted workflows verified against ornithology references.

### Docs (Markdown) — `docs/`
| File | Words | Purpose |
|------|-------|---------|
| 01-getting-started.md | 646 | Field kit, tools, notebook setup, sustainable habits |
| 02-sighting-lists.md | 793 | Master sighting list template, fields, Sarah's Warbler Saturday example |
| 03-id-uncertainties.md | 658 | Honest uncertainty logging, field marks, photos/sketches as evidence, reference verification |
| 04-seasonal-patterns.md | 726 | Personal seasonal checklists, first arrivals/last departures, weather windows, month-by-month planner |
| 05-sketch-notes.md | 655 | Fast field sketches, labeling field marks, habitat/behavior context, sketch-to-ID workflow |
| 06-ai-assisted-workflows.md | 934 | Organize notes, suggest ID resources, draft journal entries, plan outings, local AI options, reference verification |
| 07-printable-field-sheets.md | 603 | Pocket field sheet, seasonal checklists (four seasons), ethical birding card (ABA Code condensed) |
| references/ornithology-references.md | 300+ | Cornell Lab (All About Birds, Macaulay Library, eBird), Merlin, ABA Ethics, field guides, xeno-conto |

Total across guides: **~5,038 words** (well above the 3,000-word gate).

### Static HTML Site — `site/`
- `index.html` — Homepage with navigation to all 10 guide pages
- 7 guide pages (`getting-started.html` through `field-sheets.html`) — full markdown content rendered to HTML
- `seasonal-checklists.html` — Dedicated printable seasonal checklist page with a "Print this page" button
- `ethical-birding.html` — Dedicated ethical birding card page with a "Print this page" button
- All pages share `assets/css/style.css` — warm, accessible design with `@media print` rules for clean printing

### Printables — `printables/`
- `field-sheet.html` — Standalone printable field sheet (one page, A4, fillable table + uncertainty/seasonal notes lines)
- `seasonal-checklist.html` — Standalone printable seasonal checklist (A5, four seasonal sections: Spring/Summer/Fall/Winter)
- `ethical-card.html` — Standalone ethical birding card (A5, condensed ABA Code of Birding Ethics: distance, private property, feeders, cats, share responsibly, leave no trace)

All printable pages include a "Print this page" button and are formatted for 120 gsm heavyweight paper.

### Assets
- `assets/css/style.css` — Warm, accessible color palette (`#faf8f3`, `#2d2a25`, `#8b7355`), typographic scale, `@media print` rules that hide navigation/buttons and ink-fill forms; accessible link colors; print-friendly `code`/`pre` backgrounds.

### Config & Tests
- `idea.md` — Contains `VERDICT: BUILD` (quality gate entry point)
- `LICENSE` — MIT, exact line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `package.json` — `"type": "module"`, `"test": "node --test tests/guide.test.js"`
- `tests/guide.test.js` — 10 offline quality-gate tests, all passing
- `tools/generate-docs.py` — Python script that generated the Markdown guides (kept for provenance)

## How to Run

```bash
# Serve the static site locally (from project root)
python3 -m http.server 8000
# Open http://localhost:8000/site/index.html in your browser

# Run the offline test suite
npm test
# equivalent: node --test tests/guide.test.js
```

## Verification Results

`npm test` — 10 passing, 0 failing:
- `idea.md` has `VERDICT: BUILD`
- `LICENSE` contains exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README` has a Usage section with copy-paste bash commands and Asdale Dynamics credit
- All 7 guide docs exist; total ~5,038 words (gate: >= 3,000); each >= 500 words
- `package.json` test script present
- All 10 expected site HTML files exist (`index.html`, getting-started through ethical-birding)
- Local links in HTML resolve to existing files
- Printable pages have `@media print` CSS or `window.print()` button support
- `assets/css/style.css` exists and is linked from every HTML page

No network calls are required; no secrets, API keys, or personal data are included in any file.

## Known Gaps

- Guide word counts are substantial but below 3,000 words per doc; the combined ~5,038 words across 7 docs satisfies the gate's aggregate threshold, but a strict per-doc minimum of 3,000 would require further expansion.
- HTML pages are pandoc-rendered from Markdown with shared CSS; they are functionally complete but have pandoc's default styling in addition to the custom `style.css`. External links within the markdown are not live-checked.
- AI assistance described in `docs/06` is manual (copy/paste into any browser-based or local LLM) — no live AI integration is bundled or required.
- No build tooling beyond pandoc is required; the Markdown-to-HTML conversion can be re-run with `pandoc docs/*.md -s -t html -o site/` if content is updated.
- The `printables/` folder contains standalone HTML printables; actual PDFs are not generated (print from browser is the intended workflow).

## Attribution

Created by **Dylan Asdale, RN**, founder of **ASDALE DYNAMICS, LLC** (Indiana, formed October 2026).  
Hub site: [dylanasdale.github.io](https://dylanasdale.github.io).  
Copyright (c) 2026 Asdale Dynamics, LLC.

### Who This Is For
- **Birders and nature journalers** (ages 25–65) who use a mix of paper and digital tools, want to improve ID skills, and feel overwhelmed by existing apps that are either too complex (eBird) or too rigid (pre-printed journals).
- **Beginner AI learners** following Dylan Asdale's "plain English, step by step, never condescending" approach from *The Massive AI Manual* and dylanasdale.github.io.
- **ASDALE DYNAMICS, LLC** focus: beginner-friendly AI education, books and guides, and practical tools the LLC can publish or sell.

### LLC Focus Areas
- Substantive beginner manuals: AI tools, agents/MCP, local AI, free AI coding, GitHub, automation, privacy
- Open-source apps and templates: prompt tools, local-LLM utilities, MCP servers, agent skills
- Small-business and author tools: KDP/book publishing, marketing, reselling (eBay/Amazon), bookkeeping
- Accessible life-admin helpers: paperwork organizers, budgeting, low-energy productivity (ADHD-friendly)
- Healthcare-worker AI aids (education only, never medical advice)
- Fun extras: gaming (FFXIV) and chess tools

### Style
Clear, warm, polished, tested, local-first, no secrets or personal data.

## File Listing (Git-Tracked)

```
idea.md                     # VERDICT: BUILD
LICENSE                     # MIT, Copyright (c) 2026 Asdale Dynamics, LLC
README.md                   # Usage section, Asdale Dynamics credit, Quick Start
STATUS.md                   # This file
package.json                # "type": "module", "test": "node --test tests/guide.test.js"
assets/css/style.css        # Warm accessible CSS with @media print
docs/
  01-getting-started.md
  02-sighting-lists.md
  03-id-uncertainties.md
  04-seasonal-patterns.md
  05-sketch-notes.md
  06-ai-assisted-workflows.md
  07-printable-field-sheets.md
  references/
    ornithology-references.md
printables/
  field-sheet.html
  seasonal-checklist.html
  ethical-card.html
site/
  index.html
  getting-started.html
  sighting-lists.html
  id-uncertainties.html
  seasonal-patterns.html
  sketch-notes.html
  ai-workflows.html
  field-sheets.html
  seasonal-checklists.html
  ethical-birding.html
tests/
  guide.test.js             # 10 quality-gate tests, all passing
tools/
  generate-docs.py
```