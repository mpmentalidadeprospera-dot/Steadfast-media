---
name: shorts-from-long
description: "The Steadfast: pick and make 9:16 Shorts-ponte from one of our long videos (longform/videos/vNN). Use when a plan asks for Shorts tied to a long video, or someone asks to cut Shorts from a long. Scores segments from our own word timings, snaps them to word boundaries and re-renders them natively at 1080x1920 with our renderer; never crops the 16:9 file."
---

# Shorts from a long video (The Steadfast)

Adapted from AgriciDaniel/claude-shorts (MIT, (c) 2026 Daniel Agrici): the scoring rubric (`references/scoring-rubric.md`,
edited: open loop instead of payoff) and `scripts/snap_boundaries.py`. Their Remotion caption renderer, face
reframing and caption styles are not used: our videos are drawn by code, so a Short is rendered again at 9:16
instead of cropping the long one.

## Inputs
- `longform/videos/vNN/script.json` and the narration folder of that video (`timings.json`, `words.json`, from
  `tools/voice_v2.py` / `narrate.py` + `align.py`; faster-whisper word timings).
- `longform/plano/README.md` rules 1 and 2 (Shorts-ponte: 2 per long, same theme, open ending, `"longo": "vNN"`).
- `shorts/REGRAS_RETENCAO.md` (the 7 retention rules and the checklist before rendering).

## Steps
1. **Candidates.** Read the script and list 8–12 candidate spans of 15–45 s that start on a line able to work as a
   hook in the first second. Score each with `references/scoring-rubric.md` (hook 0.30, coherence 0.25,
   emotion 0.20, value 0.15, open loop 0.10). Keep the top 2 that are on different ideas.
2. **Snap.** Write the two spans as `segments.json` (`[{"start": s, "end": e, "title": "..."}]`), convert the
   narration's `words.json` to `{"words": [{"word", "start", "end"}]}` and run
   `python3 .claude/skills/shorts-from-long/scripts/snap_boundaries.py --segments segments.json --transcript words_tr.json --output snapped.json`.
   Never cut mid-word; end just before the line that closes the idea (the long video closes it).
3. **Re-render at 9:16.** Make `longform/videos/vNN-sA/shots.json` from the long video's shots for that span,
   re-laid out for 1080x1920 (subjects centred, captions above the bottom 420 px safe zone, top 220 px clear),
   same style, same narration cut (trim `narration.wav` and shift timings). Render with `longform/render/render.py`.
   Keep the Short's frame 0 legible and the ending open (REGRAS_RETENCAO.md).
4. **Deliver.** Loudness -14 LUFS / -1.5 dBTP, `ffmpeg-skill` `check.py --platform shorts` (and `reels`) before
   it goes to the media branch and the queue. In the weekly message, list which Short links to which long video:
   the "related video" link is set by hand in YouTube Studio (the API has no field for it).

## Never
- Crop the 16:9 render to 9:16 or cut with `-c copy` (keyframe drift).
- Resolve the idea completely inside the Short.
