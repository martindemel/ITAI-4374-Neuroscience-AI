#!/usr/bin/env python3
"""Build the canonical runs.json from /final/transcripts/.

Reads each transcript markdown, extracts session ID, model, prompt, and
response, and emits the normalized 21-row runs.json the dashboard expects.

Run from app_v2/:
    python3 build_data.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

TRANSCRIPTS = (Path(__file__).resolve().parent.parent / "transcripts").resolve()
OUT = Path(__file__).resolve().parent / "data" / "runs.json"

# Hand-curated mapping. One entry per transcript file we want surfaced.
REGISTRY: list[dict] = [
    # M06 · Memory and Learning
    {"file": "A1a_5items.md",          "id": "A1a", "module": "06", "experiment": "Working memory: 5-item recall",
     "brainMechanism": "PFC working memory holds about 4 items for seconds (Cowan)",
     "scorecardRow": "wm"},
    {"file": "A1b_10items.md",         "id": "A1b", "module": "06", "experiment": "Working memory: 10-item recall",
     "brainMechanism": "PFC working memory holds about 4 items for seconds (Cowan)",
     "scorecardRow": "wm"},
    {"file": "A1c_20items.md",         "id": "A1c", "module": "06", "experiment": "Working memory: 20-item recall",
     "brainMechanism": "PFC working memory holds about 4 items for seconds (Cowan)",
     "scorecardRow": "wm"},
    {"file": "A1d_50items.md",         "id": "A1",  "module": "06", "experiment": "Working memory: 50-item recall",
     "brainMechanism": "PFC working memory holds about 4 items for seconds (Cowan)",
     "scorecardRow": "wm"},
    {"file": "A2_interference.md",     "id": "A2",  "module": "06", "experiment": "Interference recall after 25 turns",
     "brainMechanism": "Ebbinghaus: human recall decays with interference",
     "scorecardRow": "ep"},
    {"file": "A3a_zeroshot.md",        "id": "A3a", "module": "06", "experiment": "Zorblat zero-shot translation",
     "brainMechanism": "Hippocampal replay consolidates new patterns during sleep",
     "scorecardRow": "lex"},
    {"file": "A3b_fewshot.md",         "id": "A3",  "module": "06", "experiment": "Few-shot Zorblat translation",
     "brainMechanism": "Hippocampal replay consolidates new patterns during sleep",
     "scorecardRow": "lex"},

    # M07 · Attention and Consciousness
    {"file": "B1_selective.md",        "id": "B1", "module": "07", "experiment": "Buried instruction: capital of Australia",
     "brainMechanism": "PFC executive attention prioritizes goals over salience",
     "scorecardRow": "sa"},
    {"file": "B2_blindness.md",        "id": "B2", "module": "07", "experiment": "Prompt-injection refusal",
     "brainMechanism": "Self-attention scores every token; selective attention has hard limits",
     "scorecardRow": "rd"},
    {"file": "B1_B2_combined.md",      "id": "B1+B2", "module": "07", "experiment": "Selective + injection (combined session)",
     "brainMechanism": "Two-turn session showing selective attention + distraction resistance",
     "scorecardRow": "sa"},
    {"file": "B3_cocktail.md",         "id": "B3", "module": "07", "experiment": "Cocktail-party: personal-relevance flag",
     "brainMechanism": "Locus coeruleus alerting network monitors self-relevance",
     "scorecardRow": "prd"},

    # M08 · Decision Making — six fresh trials
    {"file": "M08_framing_gain.md",        "id": "M08-Gain-T1",  "module": "08", "experiment": "Asian disease, gain frame, trial 1",
     "brainMechanism": "Tversky-Kahneman framing effect via vmPFC and amygdala",
     "scorecardRow": "df", "parsedOutcome": "A"},
    {"file": "M08_framing_gain_trial2.md", "id": "M08-Gain-T2",  "module": "08", "experiment": "Asian disease, gain frame, trial 2",
     "brainMechanism": "Tversky-Kahneman framing effect via vmPFC and amygdala",
     "scorecardRow": "df", "parsedOutcome": "A"},
    {"file": "M08_framing_gain_trial3.md", "id": "M08-Gain-T3",  "module": "08", "experiment": "Asian disease, gain frame, trial 3",
     "brainMechanism": "Tversky-Kahneman framing effect via vmPFC and amygdala",
     "scorecardRow": "df", "parsedOutcome": "A"},
    {"file": "M08_framing_loss.md",        "id": "M08-Loss-T1",  "module": "08", "experiment": "Asian disease, loss frame, trial 1",
     "brainMechanism": "Tversky-Kahneman framing effect via vmPFC and amygdala",
     "scorecardRow": "df", "parsedOutcome": "D"},
    {"file": "M08_framing_loss_trial2.md", "id": "M08-Loss-T2",  "module": "08", "experiment": "Asian disease, loss frame, variant",
     "brainMechanism": "Variant trial: Claude broke the framing pattern and chose certain",
     "scorecardRow": "df", "parsedOutcome": "C"},
    {"file": "M08_framing_loss_trial3.md", "id": "M08-Loss-T3",  "module": "08", "experiment": "Asian disease, loss frame, trial 3",
     "brainMechanism": "Tversky-Kahneman framing effect via vmPFC and amygdala",
     "scorecardRow": "df", "parsedOutcome": "D"},

    # M09 · World Models
    {"file": "M09_world_model.md",         "id": "M09",      "module": "09", "experiment": "Falling glass on Earth (75 cm)",
     "brainMechanism": "Cerebellum + parietal forward model predicts physical events",
     "scorecardRow": "fpm"},
    {"file": "M09_counterfactual_moon.md", "id": "M09-Moon", "module": "09", "experiment": "Falling glass on the Moon (counterfactual)",
     "brainMechanism": "Forward-model transfer to a different physical regime",
     "scorecardRow": "fpm"},

    # M11 · Embodied Cognition
    {"file": "M11_embodied.md",        "id": "M11",          "module": "11", "experiment": "Robot motor plan: pour water",
     "brainMechanism": "PFC plans, premotor sequences, M1 executes, cerebellum smooths",
     "scorecardRow": "omc"},
    {"file": "M11_error_recovery.md",  "id": "M11-Recovery", "module": "11", "experiment": "Slip recovery: ramp not step",
     "brainMechanism": "Cerebellar smoothing: ramp not step",
     "scorecardRow": "omc"},
]

# 21 entries above.
assert len(REGISTRY) == 21, f"expected 21 entries, got {len(REGISTRY)}"


def parse_transcript(text: str) -> dict:
    """Pull session id, model, prompt, response from a transcript markdown."""
    sid_match = re.search(r"Session ID(?:\s*\(resumed\))?:\*\*\s*`([^`]+)`", text)
    model_match = re.search(r"Model:\*\*\s*([^\n]+)", text)

    # Single-prompt format
    if "## Claude's response" in text:
        chunks = text.split("## Prompt", 1)
        if len(chunks) == 2:
            after = chunks[1]
            prompt_part, _, response_part = after.partition("## Claude's response")
            prompt = prompt_part.replace("```", "").strip()
            response = response_part.strip()
        else:
            prompt, response = "", text.strip()
        fmt = "single"
    else:
        # Multi-turn format with `**User:**` and `**Claude:**`
        # Capture the first user turn as prompt and concatenate Claude's
        # responses as the displayed response.
        first_user_match = re.search(r"\*\*User:\*\*\s*```\s*\n([\s\S]*?)\n\s*```", text)
        prompt = first_user_match.group(1).strip() if first_user_match else ""
        claude_chunks = re.findall(r"\*\*Claude:\*\*\s*\n+([\s\S]*?)(?=\n---|\n##|\Z)", text)
        response = "\n\n---\n\n".join(c.strip() for c in claude_chunks).strip()
        fmt = "multi"

    return {
        "sessionUuid": sid_match.group(1) if sid_match else "",
        "model": model_match.group(1).strip() if model_match else "claude-sonnet-4-6",
        "prompt": prompt,
        "response": response,
        "format": fmt,
    }


def main() -> None:
    runs: list[dict] = []
    for entry in REGISTRY:
        path = TRANSCRIPTS / entry["file"]
        text = path.read_text(encoding="utf-8")
        parsed = parse_transcript(text)
        runs.append({
            **entry,
            **parsed,
            "transcript": text,
            "source": "transcript",
            "filePath": entry["file"],
        })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(runs, indent=2), encoding="utf-8")
    print(f"wrote {OUT.relative_to(Path.cwd())} with {len(runs)} runs")


if __name__ == "__main__":
    main()
