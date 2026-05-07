# Bio-Inspired AI Audit · Dashboard

A single-page dashboard that visualizes the results of auditing Claude Sonnet 4.6
against neuroscience principles from ITAI 4374. Built for the final-project video
demo.

## Quickstart

Double-click **`Start Dashboard.command`** in this folder.

The launcher starts a local server on `http://127.0.0.1:8181` and opens it in your
browser. Press `Ctrl+C` in the terminal window to stop.

If you prefer to start it manually:

```bash
python3 serve.py
# or any port:
python3 serve.py 9090
```

## What the dashboard shows

- **Hero** — audit at a glance: 11 dimensions, 5 modules, 21 sessions
- **Scorecard wall** — every brain-inspired dimension rated Strong / Partial /
  Weak / Missing. Click any card to see the linked transcripts and the
  reasoning behind the rating.
- **Module strip** — one card per course module with experiment counts.
- **Framing Tribunal · M08** — the strongest finding. Six fresh sessions of the
  Asian disease problem, side-by-side. Trial 2 in the loss frame is the variant
  that broke the pattern.
- **Earth vs Moon · M09** — quantitative ratios + qualitative differences for
  the falling-glass counterfactual.
- **Memory · M06** — capacity at four list sizes, the 27-turn interference
  timeline, the few-shot Zorblat translation.
- **Attention · M07** — the three behavioral probes plus the BERT layer-1 vs
  layer-11 attention pattern.
- **Embodied · M11** — the eleven-phase pour-water plan and the slip-recovery
  branch tree.
- **Live demo** — pick any experiment and replay the saved Claude response in
  the terminal at human reading speed. Or copy the verbatim `claude -p` command
  to clipboard and run it for a fresh trial.
- **Brain-Inspired Redesign** — five concrete recommendations grounded in
  specific brain mechanisms.
- **Sessions table** — every saved transcript, sortable, click to expand.

## How the live demo works

The terminal panel streams the actual saved Claude Sonnet 4.6 response from the
selected transcript, character by character. It is **replay**, not a fake stream
— the underlying text comes from `data/runs.json`, which was built from the
original session transcripts in `/final/transcripts/`.

To run a fresh experiment for real on camera:

1. Pick an experiment from the demo dropdown.
2. Click **Copy command**. A line like
   `claude -p --session-id $(uuidgen) "<prompt>"` is now on your clipboard.
3. Paste into your terminal next to the dashboard.
4. The new run gets a fresh UUID; the dashboard remains showing the saved
   evidence side-by-side for comparison.

## Files

```
app_v2/
├── index.html               · single-file SPA, no build step
├── serve.py                 · python3 -m http.server with anti-cache headers
├── Start Dashboard.command  · double-click launcher (macOS)
├── build_data.py            · regenerate data/runs.json from /final/transcripts/
├── data/
│   ├── runs.json            · 21 saved transcripts with session UUIDs
│   ├── scorecard.json       · 11-row Brain vs AI scorecard
│   └── redesign.json        · 5 brain-inspired recommendations
└── README.md                · this file
```

## Regenerating data

If transcripts are added or edited under `/final/transcripts/`, regenerate
`data/runs.json` with:

```bash
python3 build_data.py
```

The script reads each transcript markdown, extracts the session UUID, prompt,
and response, and writes a normalized `runs.json` for the dashboard.

## Stack

- Vanilla HTML + CSS + JavaScript. No build step. No node_modules.
- Python 3 standard-library `http.server` for serving (anything that can serve
  static files works).
- Inter, JetBrains Mono, and Space Grotesk via Google Fonts.

## Keyboard shortcuts

- `Esc` · close the drawer

## Theme

A sun/moon button next to the clock in the topbar toggles between dark and
light mode. The choice is saved in `localStorage` and restored on next visit.
First visit follows the system `prefers-color-scheme` setting. Where supported
(Chrome, Edge, Safari TP), the switch uses the View Transitions API for a
smooth cross-fade.

The terminal panel intentionally stays dark in both themes — it's a terminal.

## Authenticity notes

- All 21 session UUIDs in `data/runs.json` are real Claude Code session IDs.
  They map 1:1 to JSONL files under `~/.claude/projects/` on the recording
  machine.
- The replay button streams the verbatim saved response. It is honest playback,
  clearly labelled `REPLAY · saved Claude Sonnet 4.6 response` in the terminal
  header. To get a brand-new generation, use the **Copy command** button and
  paste in a real terminal.
