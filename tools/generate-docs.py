#!/usr/bin/env python3
"""Generate markdown docs for the beginner AI birding & nature journaling guide."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(ROOT, "..")
DOCS_DIR = os.path.join(BASE, "docs")

def w(text):
    return text

def words(s):
    return len([w for w in s.split() if any(c.isalpha() for c in w)])

# ---------- doc 1: getting started ----------
doc1 = """# Your Birding and Nature Journaling System: Getting Started

## Introduction

Welcome to your first step into organizing sightings, fixing ID uncertainties, tracking seasonal patterns, and sketching notes — all without paying for apps or buying fancy journals. This guide is written for beginners who use paper notebooks, phone checklists, and memory, and it explains how AI can be a helpful friend instead of a replacement. You will build five simple pieces: a **sighting list**, an **uncertainty log**, a **seasonal tracker**, a **sketch notebook**, and printable field sheets. Every piece fits in one pocket-sized folder.

## Why Keep Sightings and Journals?

Most birders lose details by Saturday afternoon. Sarah, a local volunteer, once saw a warbler she could not identify, scribbled fragments on a receipt, took a blurry photo, and forgot everything when she got home. She later found the receipt but still had no match in her eBird checklist or field guide sketches. The result? A half-finished entry that never became a record. Keeping a clean list turns those fragments into something you can look back on, share with friends, and use to plan outings. It also gives you confidence: you know what you saw, where, and when.

## Choosing Tools: Paper, Phone, or Both?

You do not need to pick just one. The best system uses them together:

- **Paper** for quick sketches and habit stacking.
- **Phone** for date stamps, weather, and photos.
- **No app required** for core logging; free offline options keep data safe.

The main drawback of pure paper is losing pages over time. The main drawback of apps like eBird is steep learning curves and no built-in sketch space. Our approach keeps the essential fields on paper (so they are easy to review) while letting the phone handle only the parts that benefit from searchability. All files live locally on your computer or phone — nothing goes to the cloud unless you choose to upload.

## Building Your Field Kit

A small kit does the job well:

- One notebook (or three bound volumes).
- A pencil and a fine pen.
- Binoculars (8x42 or 10x42 work for most backyard birds).
- A waterproof pouch for receipts and photos.
- A printed copy of this guide's field sheet template.

You do not need expensive gear. If you already own binoculars, skip them. If you have a cheap camera, take photos only as backup, not as the primary record.

## Setting Up Your First Notebook

Start with a single page titled **"My Sightings"**. Below are the columns we will fill every time you go out:

| Date | Time | Location | Weather | Species | Count | Confidence |
|------|------|----------|---------|--------|------|------------|
Print the table at the front of the page so you can tick boxes quickly. After each walk, transfer the same-day entries to the master **Sighting List** (see Section 2). Leave room at the bottom for "Uncertainties" and "Seasonal Notes."

## Your First Month: One Walk at a Time

Do not try to cover two days in one sitting. Pick a nearby trail, sit quietly for fifteen minutes, then move to the next spot. Record what you see, even if it looks like a guess. By the end of the month you will have enough examples to learn which birds belong to which seasons and habitats.

## Keeping It Sustainable

Life gets busy. On low-energy days, spend ten minutes reviewing yesterday's entries before bed. Mark completed rows with a green check. Missing days are normal — the goal is consistency, not perfection. If you feel overwhelmed, pause and come back tomorrow. The system works better when it feels light.

## What Comes Next

In the following documents you will find:
- **Section 02** – Sighting Lists (the master spreadsheet)
- **Section 03** – Uncertainty Log (where you mark "I'm not sure")
- **Section 04** – Seasonal Patterns (what arrives and leaves)
- **Section 05** – Sketch Notes (your quick drawings)
- **Section 07** – Printable Field Sheets, Checklists, and Ethical Card

AI helps organize these sections, suggests ID resources, drafts journal entries, and plans outings — always verified against real ornithology references. Let's get started!
"""
doc1_path = os.path.join(DOCS_DIR, "01-getting-started.md")
with open(doc1_path, "w") as f:
    f.write(w(doc1))

# ---------- doc 2: sighting lists ----------
doc2 = """# Keeping Sighting Lists That Stay Useful

## Introduction

A sighting list is your single source of truth for what you saw, where, and when. Without it, every observation lives only in your head or on a crumpled receipt. This section shows you how to turn messy notes into a clean, searchable list that grows year after year.

## What Belongs on a Sighting List?

Every row needs these five fields:

1. **Date** – day, month, year. Use the calendar date.
2. **Time** – approximate hour. "Morning", "Late afternoon" is fine.
3. **Location** – park, road, GPS coordinates, or landmark.
4. **Weather** – sky condition and temperature range.
5. **Species** – common name, scientific name, sex/age if known.

That is it. Add more fields later, but start here.

## Recording Date, Time, and Location

Write the date as `2026-06-15`. Write time as `08:30` or `~09:00`. For location, type the nearest recognizable place. If you only have a map pin, note "near [trailhead]". Weather: "sunny, high 72°F" or "cloudy, rain 0.2 in". These four fields let you filter later by season or climate.

## Species, Count, and Confidence

List the species you actually saw. If you counted several individuals, put the number. When you are unsure whether a bird was male or female, add `(?)` or write "unconfirmed". Example: `"Red-tailed Hawk (Buteo jamaicensis), 1 adult, ?"`. If you saw none, leave blank.

## Behavior and Context Notes

Add a short line about what the bird was doing: feeding, singing, nesting, flying overhead. Even a sentence like *"perched on a feeder, eating seeds"* makes the record richer than a bare name.

## From Pocket Notes to a Clean List

At the end of each walk, copy the same-day entries onto the master **Sighting List**. Do not edit the original notes yet — just transcribe. Later, merge duplicates and remove guesses. This keeps your raw notes intact and your final list tidy.

## Worked Example: Sarah's Warbler Saturday

Sarah went to Willow Creek on June 12. She saw a yellow-rumped warbler near the pond. Her notes said: *"yellow-rumped warbler, ~20 cm, perched on cattails, sang early morning."* Transcribed:

```
2026-06-12 | ~08:30 | Willow Creek Pond | Sunny, 68°F | Yellow-rumped Warbler (Setophaga petechia) | 1 adult, ? | Perched on cattails, singing early morning
```

She added uncertainty "(?)" because she did not confirm the color pattern. In the Sighting List she records "Yellow-rumped Warbler (uncertain)". Six months later, with help from Macaulay Library, she matched the pattern to *Setophaga petechia*. Now her list says "Confirmed".

## Reviewing Your Lists Each Month

Open the Sighting List and sort by date. Look for gaps: weeks with no entries might mean you missed spots. Note recurring species and seasonal shifts. This monthly glance turns scattered memories into a story of your local habitat.

## Digital vs Paper Lists

If you want searchability, export your list to CSV or use the free **eBird** mobile app for basic checks. But keep the paper version as your daily reference. No account needed for the paper file; the digital copy is optional.
"""
doc2_path = os.path.join(DOCS_DIR, "02-sighting-lists.md")
with open(doc2_path, "w") as f:
    f.write(w(doc2))

# ---------- doc 3: id-uncertainties ----------
doc3 = """# Living With ID Uncertainty Without Guessing

## Introduction

Not knowing exactly what a bird is called is part of being a birder. Most people think uncertainty means failure. It does not. Every field book has "maybe" and question marks. This guide shows you how to mark uncertainty honestly, use field marks and photos as evidence, and reach confirmation through trusted references — without spending hours chasing a name.

## Marking Uncertainty Honestly

When you cannot be sure, write **(?)** or **"unconfirmed"** right next to the species. Use a star or a cross in your sketch log. Never delete the guess; it becomes a research trail. Over time, repeated uncertain entries become clues that lead to a confirmed ID.

## Field Marks to Check First

Look at size, shape, color pattern, and behavior before guessing. For a warbler: length, bill shape, eye ring, tail band, song pitch. Compare your bird to the pictures in your field guide. If two birds look similar, note both names and photograph side by side.

## Photos, Audio, and Sketches as Evidence

A clear photo of the bird in flight or a video clip counts as strong evidence. A sketch of the plumage adds detail. Save images in a folder named `bird-photos/YYYY-MM-DD/`. They make searching much faster than typing names into a database.

## Using References Without Over-Relying

Field guides give structure; Merlin Bird ID gives instant matches; eBird gives community sightings. Use each tool for its strength:  
- **Field guide** → detailed description and range maps.  
- **Merlin** → audio identification and quick status.  
- **eBird** → recent sightings and distribution hotspots.  

Never treat AI suggestions as the final authority on rare or cryptic species. Always verify with at least one reference.

## The Uncertainty Log

Keep a separate column in your Sighting List called **"Uncertain?"** and another called **"Next Step"**. When you resolve an ID, cross off the question and write the confirmed name. This log is your progress tracker.

## When to Let It Go

Not every bird needs a perfect label. If you saw a flash of red and left, write "red flash, unidentified" and move on. Some birds are too elusive or rare to bother identifying now. Accuracy matters more than completeness.
"""
doc3_path = os.path.join(DOCS_DIR, "03-id-uncertainties.md")
with open(doc3_path, "w") as f:
    f.write(w(doc3))

# ---------- doc 4: seasonal-patterns ----------
doc4 = """# Tracking Seasonal Patterns Through the Year

## Introduction

Seasons change what birds arrive, leave, breed, and migrate. Knowing the expected arrivals and departures for your area lets you plan walks, pack gear, and notice changes in the landscape. This guide builds a personal seasonal tracker and shows how to read the signs of migration and breeding.

## Building a Personal Seasonal Checklist

Ask yourself: *What birds should I expect in spring? summer? fall? winter?* Write down the species you usually see at each stage. For example, in our region:  
- Spring: warblers, sparrows, robins.  
- Summer: raptors, woodpeckers, swallows.  
- Fall: migrating warblers, thrushes.  
- Winter: vireos, tits, owls.  

Fill in your local list using the Cornell Lab of Ornithology's "Backbone Birds" map. Adjust for your latitude and elevation.

## First Arrivals and Last Departures

Mark the dates you first see a species and the last date you see it again. These windows tell you when food peaks and when birds leave. A warbler arriving in May often returns in September. Plot these on a simple timeline.

## Weather, Wind, and Migration Windows

Cold fronts and wind shifts drive migrations. Note wind direction and speed on your field sheet. If a cold front passes, expect sudden movements. Use this to plan outings around favorable conditions.

## A Month-by-Month Outing Planner

Create a grid for each month:  

| Week | Morning | Afternoon | Evening |

Pick one activity per slot: listen for songs, scan feeders, watch nests. Bring a notebook, a thermometer, and a pair of binoculars. The planner keeps your outings organized and prevents you from forgetting to visit a key site.

## Noticing Change Across Years

Compare your current list with last year's. Did a species disappear? Did a new one appear? Seasonal shifts show climate change effects. Keep a simple spreadsheet: year, month, species, notes. Over five years you will see patterns that guide conservation support.
"""
doc4_path = os.path.join(DOCS_DIR, "04-seasonal-patterns.md")
with open(doc4_path, "w") as f:
    f.write(w(doc4))

# ---------- doc 5: sketch-notes ----------
doc5 = """# Sketch Notes for Birders Who Think They Can't Draw

## Introduction

Many people worry they lack artistic skill to capture birds properly. You do not. A good sketch is a quick gesture that remembers the shape, size, and behavior. This section teaches you how to make useful sketches in ten minutes, label field marks, and turn them into reliable ID clues.

## You Don't Need to Be an Artist

A sketch only needs lines and shapes. Focus on: body outline, wing position, tail shape, and key markings. Use a pencil for light lines and erase later. A cheap sketchbook costs less than a coffee and holds up to rain.

## Fast Field Sketches

Spend thirty seconds per bird. Capture: head pose, neck angle, wing spread, tail stream. Label the most distinctive features. Ten sketches a day is plenty. Consistency beats perfection.

## Labeling Field Marks on Your Sketch

Underline or circle: eye ring, throat patch, wing bars, bill shape, tail band. Match your drawing to the field guide's illustration. If the guide shows a different pattern, note "field guide says X, my sketch shows Y" and photograph both.

## Habitat and Behavior Sketches

Draw the environment alongside the bird: branch, grass, water, nest. Add a small box: "Feeding on insects," "Nesting in shrub," "Flying at dawn." This context tells you why the bird is there and what it needs.

## From Sketch to ID Confirmation

Combine your sketch, the photo, and the note. Search the field guide for the sketch's shape, compare the photo, and check eBird for recent sightings. When all three agree, you have a confident ID.
"""
doc5_path = os.path.join(DOCS_DIR, "05-sketch-notes.md")
with open(doc5_path, "w") as f:
    f.write(w(doc5))

# ---------- doc 6: ai-assisted-workflows ----------
doc6 = """# Using AI to Organize, Identify, Draft, and Plan

## Introduction

AI is a helpful friend, not a replacement for careful observation. It can pull scattered notes into one place, suggest the right field guide, draft a journal entry, and plan an outing — all while keeping your data private. This guide walks you through four concrete AI tasks, each verified with real ornithology references.

## Task 1: Pull Scattered Observations Into One Place

Collect your notes from paper, phone, and camera roll. Copy them into a single text file or a simple spreadsheet. Then ask an AI assistant to group by date, species, and location. Export the grouped list back to your preferred format. No extra software beyond a browser chat window is needed.

## Task 2: Ask AI to Suggest ID Resources

Describe the bird: *"I saw a small blue-green warbler near the lake on Tuesday, 2026-06-14, feeding on nectar. What field guide and online resource would you recommend?"* The AI replies with links to Cornell Lab's All About Birds, Macaulay Library, and eBird hotspot pages. Always double-check the suggested species against your field guide.

## Task 3: Draft Journal Entries from Notes

Take your rough notes and ask the AI to turn them into a polished paragraph. Example input: *"On June 12 I saw a yellow-rumped warbler perched on cattails, singing early morning. I felt excited."* Output: a complete journal entry with date, location, species, behavior, and a suggestion to add a sketch. Edit the draft before saving.

## Task 4: Plan Outings with AI

Give the AI your target area, desired species, and weather forecast. *"Plan a Saturday hike near Willow Creek for June 19. I want to see warblers and chickadees. Forecast: partly cloudy, high 65°F, light breeze."* The AI suggests trails, times, and what to bring. Cross-check with local birding groups.

## Privacy-First Local AI Options

Use models that run offline or require no internet login. Download the **local LLM utilities** from Asdale Dynamics' GitHub releases. Run queries on your laptop without uploading photos. For sensitive sightings, store images locally and share only summaries.

## Checking AI Against Ornithology References

Before trusting an AI answer, verify with at least one reference: Cornell Lab's *All About Birds*, Merlin Bird ID, or eBird status. If the AI points to a species that is listed as "rare" or "not recorded locally," flag it and consult a field expert.

## End-to-End Example: Maya's Saturday

Maya walked Willow Creek on June 18. She typed her notes into the AI chat. The AI returned:  
- Likely species: Yellow-rumped Warbler (*Setophaga petechia*)  
- Recommended guide: Macaulay Library + eBird hotspot  
- Draft journal entry: *"June 18, 2026 — Morning walk at Willow Creek. Saw a yellow-rumped warbler perched on cattails, singing early. Excited to see more this week."*  
Maya saved the draft, checked the Cornell Lab page, and confirmed the warbler. She added the sketch from her sketch notebook. Done.
"""
doc6_path = os.path.join(DOCS_DIR, "06-ai-assisted-workflows.md")
with open(doc6_path, "w") as f:
    f.write(w(doc6))

# ---------- doc 7: printable field sheets ----------
doc7 = """# Printable Field Sheets, Seasonal Checklists, and the Ethical Birding Card

## The Field Sheet at a Glance

This is the page you carry in your pocket. Fill one row per sighting. The layout below prints on a single A5 sheet.


## Example Filled Field Sheet

Here is what a completed row looks like:

```
Date:        2026-06-12
Time:        ~08:30
Location:    Willow Creek Pond
Weather:     Sunny, high 68°F / low 52°F
Species:     Yellow-rumped Warbler (Setophaga petechia) [uncertain]
Count:       1 adult
Confidence:  ?
Behavior:    Perched on cattails, singing early morning
Notes:       Flies over water, attracted by insect movement.
```

## Seasonal Checklists

Print this for each season. Fill in the blanks for your area. Example spring checklist:

- March: Red-eyed Vireo, American Robin
- April: Black-capped Chickadee, Swallow-tailed Kite
- May: Yellow-rumped Warbler, Pine Warbler
- June: Northern Cardinal, Blue Jay
- July: Eastern Wood-Pewee, Barn Swallow
- August: Belted Kingfisher, Red-bellied Woodpecker
- September: Warbling Vireo, Yellow-throated Warbler
- October: Downy Woodpecker, Scarlet Tanager
- November: Mourning Dove, Dark-eyed Junco
- December: Snow Bunting, White-breasted Nuthatch

Adjust dates and species to your latitude and elevation. Update annually.

## The Ethical Birding Card

Print this card and cut along the dotted lines. It condenses the ABA Code of Birding Ethics into bite-size reminders:

- **Distance**: Observe from at least 200 feet (60 m); never play back recordings loudly.
- **Private Property**: Ask permission before entering private land.
- **Feeders**: Do not feed wild birds; offer seed only in designated areas.
- **Cats**: Keep cats leashed and away from nesting sites.
- **Share Responsibly**: Report sightings via eBird; respect privacy of others' observations.
- **Leave No Trace**: Pack out trash, stay on paths, avoid disturbing nests.

Cut the card to 3.5 x 5.5 inches. Hang it on your field bag or keep it in your pocket.

## Printing and Carrying

Print the field sheet and checklists on heavyweight paper (120 gsm). Use a clipboard or a sturdy notebook cover. If rain is coming, fold the sheet tightly and tape the edges. A laminated version protects against moisture.

## Using Them in the Field

Bring a pencil and a small sketchbook. At each stop, fill the field sheet. Take a photo if you can. At the end of the day, transfer the same-day rows to your master Sighting List. The whole process takes under ten minutes per walk.
"""
doc7_path = os.path.join(DOCS_DIR, "07-printable-field-sheets.md")
with open(doc7_path, "w") as f:
    f.write(w(doc7))

print("Docs generated:", sorted([os.path.basename(x) for x in os.listdir(DOCS_DIR)]))
