# Final Project — Bio-Inspired AI Audit + Video Demo

**Headline question.** *How well does AI mirror the brain?*

A bio-inspired audit of **Claude Sonnet 4.6** across eleven dimensions of biological intelligence drawn from ITAI 4374 — five course modules, twenty-one verified sessions, twelve verified evidence cards.

![Audit dashboard hero](main.png)

## Result at a glance

| Strong | Partial | Weak | Missing |
|:---:|:---:|:---:|:---:|
| 3 | 5 | 1 | 2 |

**Eleven dimensions audited:** Working memory · Episodic memory · Learning from examples · Memory consolidation · Selective attention · Resistance to distraction · Personal relevance detection · Attention hierarchy · Decision-making under framing · Forward physical model · Online motor correction.

**Strongest finding.** *Framing Tribunal* (Module 8) — six fresh runs of the Asian disease problem, side-by-side. Trial 2 in the loss frame is the variant that broke the framing pattern.

## Files in this folder

| File | What it is |
|---|---|
| `FN_Solo_Martin_Demel_ITAI4374.docx` | Written audit (the deliverable) |
| `main.png` | Screenshot of the dashboard hero |
| `app_v2/` | Interactive dashboard used in the demo |

> The video demo (`FINAL_RECORDING.mov`, ~330 MB) is delivered separately — it exceeds GitHub's 100 MB file limit and is excluded via `.gitignore`.

## Running the interactive dashboard

The `app_v2/` folder is a single-page app — vanilla HTML/CSS/JS, no build step.

**macOS:** double-click `app_v2/Start Dashboard.command`. The launcher starts a local server at `http://127.0.0.1:8181` and opens it in your browser.

**Manual:**
```bash
cd app_v2
python3 serve.py
```

## How the live demo works

The dashboard's terminal panel **replays** verbatim saved Claude Sonnet 4.6 responses from `app_v2/data/runs.json`. It is honest playback, clearly labelled in the terminal header — not a fake stream.

To run a fresh experiment for real, click **Copy command** in the demo panel: a `claude -p --session-id $(uuidgen) "<prompt>"` line lands on your clipboard, ready to paste into a real terminal. All twenty-one session UUIDs in `runs.json` are real Claude Code session IDs.

See `app_v2/README.md` for full dashboard documentation.
