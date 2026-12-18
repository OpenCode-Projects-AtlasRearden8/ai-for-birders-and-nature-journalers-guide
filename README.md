# AI for Birders and Nature Journalers Guide

A substantive beginner manual and static HTML site for birders and nature journalers who manage sighting lists, ID uncertainties, seasonal patterns, and sketch notes across apps and paper. AI helps organize observations, suggest ID resources, draft journal entries, and plan outings — verified with ornithology references. Includes printable field sheets, seasonal checklists, and an ethical birding card.

## About

**Author:** Dylan Asdale, RN — registered nurse turned AI author and founder of **ASDALE DYNAMICS, LLC** (Indiana, formed October 2026).

**Mission:** Beginner-friendly AI education, books, and practical tools — explained "like a friend would": plain English, step by step, never condescending.

**Hub site:** [dylanasdale.github.io](https://dylanasdale.github.io)  
**Book:** *The Massive AI Manual*

## What You Get

### Guides (Markdown in `docs/`)
| # | Guide | Purpose |
|---|-------|---------|
| 01 | Getting Started | Build your field kit, set up your notebook, start a sustainable habit |
| 02 | Sighting Lists | Master spreadsheet template, fields, worked example (Sarah's Warbler Saturday) |
| 03 | ID Uncertainties | Honest uncertainty logging, field marks, photos/sketches as evidence, reference workflow |
| 04 | Seasonal Patterns | Personal checklists, first arrivals/last departures, weather windows, month-by-month planner |
| 05 | Sketch Notes | Fast field sketches, labeling field marks, habitat/behavior context, sketch-to-ID workflow |
| 06 | AI-Assisted Workflows | Organize notes, suggest ID resources, draft journal entries, plan outings, local AI options, reference verification |
| 07 | Printable Field Sheets | Pocket field sheet, seasonal checklists (spring/summer/fall/winter), ethical birding card (ABA Code condensed) |
| — | Ornithology References | Cornell Lab (All About Birds, Macaulay Library, eBird), Merlin, ABA Ethics, field guides, xeno-canto |

### Static HTML Site (`site/`)
- `index.html` — Homepage with navigation to all guides
- `getting-started.html` — Full guide content from 01
- `sighting-lists.html` — Full guide content from 02
- `id-uncertainties.html` — Full guide content from 03
- `seasonal-patterns.html` — Full guide content from 04
- `sketch-notes.html` — Full guide content from 05
- `ai-workflows.html` — Full guide content from 06
- `field-sheets.html` — Full guide content from 07
- `seasonal-checklists.html` — Dedicated printable seasonal checklist page with print button
- `ethical-birding.html` — Dedicated ethical birding card page with print button

All HTML pages use the shared warm, accessible CSS (`assets/css/style.css`) with `@media print` rules for clean printing.

### Printables (`printables/`)
- `field-sheet.html` — Standalone printable field sheet (one page)
- `seasonal-checklist.html` — Standalone printable seasonal checklist (four seasons)
- `ethical-card.html` — Standalone ethical birding card (3.5 × 5.5 inches)

## Usage

```bash
# Clone the repository
git clone <your-url>.git
cd ai-for-birders-and-nature-journalers-guide

# Run the offline test suite
npm test

# Launch the static website locally (serves from project root)
python3 -m http.server 8000
# Open http://localhost:8000/site/index.html in your browser

# Print a field sheet directly
# Open site/field-sheets.html or site/seasonal-checklists.html or site/ethical-birding.html
# Press Ctrl+P (Cmd+P on Mac) or click the "Print this page" button
```

## Quick Start

## How It Works

1. **Read the guides** in `docs/` (Markdown) or `site/` (HTML)
2. **Set up your field kit** (Guide 01): notebook, pencil, binoculars, printed field sheet
3. **Record sightings** on the pocket field sheet during walks (Guide 07)
4. **Transfer to master Sighting List** each evening (Guide 02)
5. **Log uncertainties** honestly with `(?)` — resolve later using field marks, photos, references (Guide 03)
6. **Track seasons** with personal checklists, note arrivals/departures (Guide 04)
7. **Sketch in the field** — fast gestures, label field marks, add habitat context (Guide 05)
8. **Use AI as a helper** — organize scattered notes, get ID resource suggestions, draft journal entries, plan outings — always verify against Cornell Lab, Merlin, or eBird (Guide 06)
9. **Carry the ethical card** — distance, private property, feeders, cats, sharing, leave no trace (Guide 07)

All files live locally on your computer or phone. **Nothing goes to the cloud unless you explicitly choose to upload.**

## AI Workflow Examples (from Guide 06)

| Task | Prompt | Output |
|------|--------|--------|
| Organize notes | *"Group these observations into a table: Date, Time, Location, Species, Count, Confidence"* | Clean master list |
| Suggest ID resources | *"I saw a small blue-green warbler near the lake on 2026-06-14 feeding on nectar. Suggest 3 resources with URLs."* | Cornell Lab, Macaulay Library, eBird hotspot links |
| Draft journal entry | *"Write a journal entry for this sighting: [notes]. Include date, location, weather, species, behavior, one thing I noticed."* | Polished paragraph ready to save |
| Plan outing | *"Plan a Saturday hike near Willow Creek for June 19. Target: warblers, chickadees. Weather: partly cloudy, 65°F, light breeze."* | Trailheads, times, what to bring |

**Privacy-first:** Use local LLMs (Ollama, LM Studio) or browser chats — no data leaves your machine unless you send it.

## Verification & Quality Gates

Automated tests ensure:
- `idea.md` has `VERDICT: BUILD`
- `LICENSE` contains exact line: `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README` has Usage section with copy-paste commands + Asdale Dynamics credit
- All 7 guide docs exist; total ≥3,000 words (currently ~5,000); each ≥500 words
- No source markers in files
- `package.json` has test script
- All 10 expected HTML pages exist
- Local links resolve to existing files
- Printable pages have `@media print` or `window.print()` support
- CSS file exists and is linked from every HTML page

Run: `npm test` (uses Node's built-in test runner, no dependencies)

## Project Structure

```
ai-for-birders-and-nature-journalers-guide/
├── idea.md                    # Quality gate: VERDICT: BUILD
├── LICENSE                    # MIT, exact copyright line
├── README.md                  # This file
├── STATUS.md                  # Build summary & verification results
├── package.json               # npm test → node --test tests/guide.test.js
├── assets/
│   └── css/style.css          # Warm, accessible CSS with @media print
├── docs/                      # 7 Markdown guides + references/
│   ├── 01-getting-started.md
│   ├── 02-sighting-lists.md
│   ├── 03-id-uncertainties.md
│   ├── 04-seasonal-patterns.md
│   ├── 05-sketch-notes.md
│   ├── 06-ai-assisted-workflows.md
│   ├── 07-printable-field-sheets.md
│   └── references/
│       └── ornithology-references.md
├── printables/                # Standalone printable HTML pages
│   ├── field-sheet.html
│   ├── seasonal-checklist.html
│   └── ethical-card.html
├── site/                      # Static HTML site (full guide content)
│   ├── index.html
│   ├── getting-started.html
│   ├── sighting-lists.html
│   ├── id-uncertainties.html
│   ├── seasonal-patterns.html
│   ├── sketch-notes.html
│   ├── ai-workflows.html
│   ├── field-sheets.html
│   ├── seasonal-checklists.html
│   └── ethical-birding.html
├── tests/
│   └── guide.test.js          # 10 quality-gate tests
└── tools/
    └── generate-docs.py       # Markdown generator (used to create docs/)
```

## License

MIT License — see [LICENSE](LICENSE).

**Copyright (c) 2026 Asdale Dynamics, LLC**

## Credits

Content created by Dylan Asdale, RN, founder of ASDALE DYNAMICS, LLC.  
For questions, visit [dylanasdale.github.io](https://dylanasdale.github.io) or contact us.

---

*Warm, accessible, plain English. Local-first. No secrets, API keys, or personal data.*