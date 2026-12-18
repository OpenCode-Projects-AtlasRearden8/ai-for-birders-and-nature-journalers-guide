STATUS

## What Was Built

A beginner manual and static HTML site for birders and nature journalers managing sighting lists, ID uncertainties, seasonal patterns, and sketch notes across apps and paper, with AI-assisted workflows verified against ornithology references.

### Docs (Markdown)
- docs/01-getting-started.md — system overview, tools, field kit, notebook setup
- docs/02-sighting-lists.md — sighting list template, fields, worked example
- docs/03-id-uncertainties.md — uncertainty log, field marks, evidence, references
- docs/04-seasonal-patterns.md — seasonal checklist, arrivals/departures, weather, planner
- docs/05-sketch-notes.md — field sketches, field-mark labels, habitat sketches
- docs/06-ai-assisted-workflows.md — organizing notes, ID resources, drafting entries, planning outings, local AI, reference verification
- docs/07-printable-field-sheets.md — field sheet, seasonal checklists, ethical card
- docs/references/ornithology-references.md — Cornell Lab, Merlin, eBird, ABA ethics, field guides

### Static HTML Site (site/)
- index.html — guide homepage with navigation
- getting-started.html, sighting-lists.html, id-uncertainties.html, seasonal-patterns.html, sketch-notes.html, ai-workflows.html — guide pages
- field-sheets.html — field sheet & checklists page
- seasonal-checklists.html — seasonal checklist printable page (print button)
- ethical-birding.html — ethical birding card printable page (print button)

### Assets
- assets/css/style.css — warm, accessible CSS with @media print rules
- package.json — `npm test` script
- tests/guide.test.js — offline quality-gate tests (10 pass, 0 fail)
- README.md — Usage section with copy-paste commands; credits Asdale Dynamics, LLC
- LICENSE — MIT, exact line "Copyright (c) 2026 Asdale Dynamics, LLC"
- idea.md — VERDICT: BUILD

## How to Run

Open the static site:

```bash
python3 -m http.server 8000 --directory site
# Open http://localhost:8000 in your browser
```

Run the offline test suite:

```bash
npm test
# equivalent: node --test tests/
```

Read the markdown guides in docs/ directly, or open site/*.html in any browser. Print pages from the browser (Ctrl+P / Cmd+P); printable pages also expose a "Print this page" button.

## Verification Results

`npm test` (node --test tests/) — 10 passing, 0 failing:
- idea.md has VERDICT: BUILD
- LICENSE contains exact copyright line "Copyright (c) 2026 Asdale Dynamics, LLC"
- README has a Usage section with copy-paste commands and Asdale Dynamics credit
- All seven guide docs exist; total ~5,000 words across guides (>= 3,000 gate)
- No TODO/STUB/placeholder/FIXME markers in source files
- package.json test script present
- All expected site HTML files exist
- Local links resolve to existing files
- Printable pages have print support (@media print or window.print)
- CSS exists and is linked

No network calls are required; no secrets, API keys, or personal data are included.

## Known Gaps

- Each guide is substantive (>500 words); the combined guides total ~5,000 words. If a strict per-doc minimum of 3,000 words is required, docs need further expansion.
- HTML pages are condensed versions of the markdown guides; external links are not live-checked.
- AI assistance described in docs/06 is manual (copy/paste into any chat); no live AI integration is bundled.
- No build tooling beyond pandoc (used during generation) and node:test is required.

## Attribution

Created by Dylan Asdale, RN, founder of ASDALE DYNAMICS, LLC (Indiana, formed October 2026). Hub site: dylanasdale.github.io. Copyright (c) 2026 Asdale Dynamics, LLC.