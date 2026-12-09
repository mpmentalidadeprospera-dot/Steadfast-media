#!/usr/bin/env python3
"""Narrate a script one line at a time, with Chatterbox (MIT, default), Kokoro (Apache-2.0, --engine kokoro) or
ElevenLabs (paid plan with commercial rights, --engine elevenlabs; needs ELEVENLABS_API_KEY, the repository secret)
or Qwen3-TTS (Apache-2.0, free for commercial use, --engine qwen3).

    python narrate.py --script longform/pilot/script.json --out out/default
    python narrate.py --script ... --ref longform/voices/ref_bm_lewis.wav --out out/lewis
    python narrate.py --script ... --engine kokoro --voice am_fenrir --speed 0.92 --out out/fenrir
    python narrate.py --script ... --engine elevenlabs --voice nPczCjzI2devNBz1zQrb --speed 0.92 --out out/brian
    python narrate.py --script ... --engine qwen3 --voice "design:A deep, calm male narrator..." --out out/design
    python narrate.py --script ... --engine qwen3 --voice longform/voices/qwen_narrator.wav --out out/narrator

Qwen3-TTS: "design:<description>" makes a voice from words (VoiceDesign 1.7B) - use it once, on a short line, to
create a synthetic reference clip; a .wav path clones that clip (Base 1.7B, the transcript beside it in a .txt with
the same name, or --ref-text), so every line of every video keeps the same voice. Synthetic voices only - never a
clone of a real person.

ElevenLabs reads "say_11" when a line has it, else the on-screen text without quote marks. Each line is sent with
the line before and after it (previous_text / next_text), so the delivery flows like one read instead of 50 takes.
Only ElevenLabs' own voices (premade or Voice Library, used under the plan's licence) - never a clone of a real
person without their consent.

Kokoro reads "say_kokoro" when a line has it, else the on-screen text without quote marks (its own G2P knows
"Stoic"; the "say" spellings like "Stowick" are tuned for Chatterbox).

Writes, in --out:
  lines/<id>.wav     each line, trimmed of leading/trailing silence
  narration.wav      all lines joined with the script's pauses
  timings.json       start/end of every line inside narration.wav + speed stats

Runs on CPU (GitHub Actions has no GPU); the model downloads from Hugging Face.
"""

from __future__ import annotations

import argparse
import json
import os
import time
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

LEAD_IN_S = 0.4


def trim(wav: np.ndarray, sr: int) -> np.ndarray:
    import librosa

    trimmed, _ = librosa.effects.trim(wav, top_db=38, frame_length=1024, hop_length=256)
    pad = np.zeros(int(0.05 * sr), dtype=np.float32)
    return np.concatenate([pad, trimmed, pad])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--script", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", default=None, help="reference clip to clone (optional)")
    ap.add_argument("--exaggeration", type=float, default=0.5)
    ap.add_argument("--cfg", type=float, default=0.45)
    ap.add_argument("--temperature", type=float, default=0.8)
    ap.add_argument("--seed", type=int, default=7)
    ap.add_argument("--engine", default="chatterbox", choices=["chatterbox", "kokoro", "elevenlabs", "fetch", "qwen3"])
    ap.add_argument("--ref-text", default=None, help="qwen3 clone: transcript of the reference clip")
    ap.add_argument("--qwen-size", default="1.7B", help="qwen3 model size (1.7B or 0.6B)")
    ap.add_argument("--urls", default=None, help="fetch: JSON {line id: audio URL} (a voiceover made elsewhere, e.g. vidIQ)")
    ap.add_argument("--model", default="eleven_multilingual_v2", help="ElevenLabs model id")
    ap.add_argument("--stability", type=float, default=0.45, help="ElevenLabs stability (lower = more expressive)")
    ap.add_argument("--style", type=float, default=0.25, help="ElevenLabs style exaggeration")
    ap.add_argument("--voice", default="am_michael", help="Kokoro voice (a* = American, b* = British); 'x,y' blends")
    ap.add_argument("--speed", type=float, default=1.0, help="Kokoro speaking speed")
    args = ap.parse_args()

    torch.set_num_threads(os.cpu_count() or 4)
    t0 = time.time()
    script_lines = json.loads(Path(args.script).read_text(encoding="utf-8"))["lines"]
    if args.engine == "fetch":
        import subprocess
        import tempfile
        import urllib.request

        urls = json.loads(args.urls)
        sr = 24000

        def speak(line):
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / "a.mp3").write_bytes(urllib.request.urlopen(urls[line["id"]], timeout=120).read())
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/a.mp3", "-ac", "1", "-ar", str(sr), f"{d}/a.wav"], check=True)
                wav, _ = sf.read(f"{d}/a.wav", dtype="float32")
            return wav
    elif args.engine == "elevenlabs":
        import subprocess
        import tempfile
        import urllib.request

        key = os.environ["ELEVENLABS_API_KEY"]
        sr = 24000
        clean = lambda ln: (ln.get("say_11") or ln["text"]).replace("“", "").replace("”", "").replace("…", "").strip()
        order = [ln["id"] for ln in script_lines]

        def speak(line):
            i = order.index(line["id"])
            body = {"text": clean(line), "model_id": args.model, "seed": args.seed + i,
                    "voice_settings": {"stability": args.stability, "similarity_boost": 0.8, "style": args.style,
                                       "use_speaker_boost": True, "speed": args.speed}}
            if args.model.startswith("eleven_multilingual") or args.model.startswith("eleven_turbo"):
                if i > 0:
                    body["previous_text"] = clean(script_lines[i - 1])
                if i + 1 < len(script_lines):
                    body["next_text"] = clean(script_lines[i + 1])
            req = urllib.request.Request(
                f"https://api.elevenlabs.io/v1/text-to-speech/{args.voice}?output_format=mp3_44100_128",
                data=json.dumps(body).encode(), headers={"xi-api-key": key, "Content-Type": "application/json"})
            for attempt in range(4):
                try:
                    mp3 = urllib.request.urlopen(req, timeout=120).read()
                    break
                except Exception as e:                      # rate limit or a dropped connection: wait and retry
                    print(f"  retry {attempt + 1}: {e}", flush=True)
                    time.sleep(5 * (attempt + 1))
            else:
                raise SystemExit(f"ElevenLabs failed on {line['id']}")
            with tempfile.TemporaryDirectory() as d:
                (Path(d) / "a.mp3").write_bytes(mp3)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/a.mp3", "-ac", "1", "-ar", str(sr), f"{d}/a.wav"], check=True)
                wav, _ = sf.read(f"{d}/a.wav", dtype="float32")
            return wav
    elif args.engine == "qwen3":
        import librosa
        from qwen_tts import Qwen3TTSModel

        sr = 24000
        clean = lambda ln: (ln.get("say_qwen") or ln["text"]).replace("“", "").replace("”", "").replace("…", "").strip()
        design = args.voice.startswith("design:")
        repo = f"Qwen/Qwen3-TTS-12Hz-{args.qwen_size}-{'VoiceDesign' if design else 'Base'}"
        model = Qwen3TTSModel.from_pretrained(repo, device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
        if not design:
            ref_text = args.ref_text or Path(args.voice).with_suffix(".txt").read_text(encoding="utf-8").strip()
            prompt = model.create_voice_clone_prompt(ref_audio=args.voice, ref_text=ref_text)

        def speak(line):
            if design:
                wavs, osr = model.generate_voice_design(text=clean(line), instruct=args.voice[len("design:"):].strip(),
                                                        language="English")
            else:
                wavs, osr = model.generate_voice_clone(text=clean(line), language="English", voice_clone_prompt=prompt)
            wav = np.asarray(wavs[0], dtype=np.float32).reshape(-1)
            return wav if osr == sr else librosa.resample(wav, orig_sr=osr, target_sr=sr).astype(np.float32)
    elif args.engine == "kokoro":
        from kokoro import KPipeline

        pipe = KPipeline(lang_code=args.voice.split(",")[0][0])
        sr = 24000

        def speak(line):
            text = line.get("say_kokoro") or line["text"].replace("“", "").replace("”", "").replace("…", "").strip()
            chunks = []
            for r in pipe(text, voice=args.voice, speed=args.speed, split_pattern=None):
                a = r.audio if hasattr(r, "audio") else r[2]
                chunks.append(a.cpu().numpy() if hasattr(a, "cpu") else np.asarray(a))
            return np.concatenate(chunks).astype(np.float32)
    else:
        from chatterbox.tts import ChatterboxTTS

        model = ChatterboxTTS.from_pretrained(device="cpu")
        sr = model.sr

        def speak(line):
            wav = model.generate(line.get("say", line["text"]), audio_prompt_path=args.ref,
                                 exaggeration=args.exaggeration, cfg_weight=args.cfg, temperature=args.temperature)
            return wav.squeeze(0).cpu().numpy().astype(np.float32)
    load_s = time.time() - t0

    script = json.loads(Path(args.script).read_text(encoding="utf-8"))
    out = Path(args.out)
    (out / "lines").mkdir(parents=True, exist_ok=True)

    pieces: list[np.ndarray] = [np.zeros(int(LEAD_IN_S * sr), dtype=np.float32)]
    cursor = LEAD_IN_S
    timings = []
    gen_s = 0.0
    for i, line in enumerate(script["lines"]):
        torch.manual_seed(args.seed + i)
        t1 = time.time()
        wav = speak(line)
        gen_s += time.time() - t1
        audio = trim(wav, sr)
        sf.write(out / "lines" / f"{line['id']}.wav", audio, sr)
        dur = len(audio) / sr
        entry = {"id": line["id"], "text": line["text"], "start": round(cursor, 3), "end": round(cursor + dur, 3)}
        if "say" in line:
            entry["say"] = line["say"]
        timings.append(entry)
        pieces.append(audio)
        pause = float(line.get("pause_after", 0.4))
        pieces.append(np.zeros(int(pause * sr), dtype=np.float32))
        cursor += dur + pause
        print(f"{line['id']}: {dur:.2f}s audio in {time.time() - t1:.1f}s", flush=True)

    narration = np.concatenate(pieces)
    peak = float(np.max(np.abs(narration))) or 1.0
    narration = (narration / peak * 0.89).astype(np.float32)
    sf.write(out / "narration.wav", narration, sr)
    total_audio = sum(t["end"] - t["start"] for t in timings)
    stats = {
        "voice": (f"kokoro:{args.voice}@{args.speed}" if args.engine == "kokoro"
                  else f"elevenlabs:{args.voice}:{args.model}@{args.speed}" if args.engine == "elevenlabs"
                  else f"fetch:{args.voice}" if args.engine == "fetch"
                  else f"qwen3-{args.qwen_size}:{args.voice[:80]}" if args.engine == "qwen3"
                  else (Path(args.ref).stem if args.ref else "chatterbox-default")),
        "sample_rate": sr,
        "duration_s": round(len(narration) / sr, 2),
        "model_load_s": round(load_s, 1),
        "generation_s": round(gen_s, 1),
        "seconds_of_compute_per_second_of_audio": round(gen_s / max(total_audio, 0.1), 2),
        "settings": {"exaggeration": args.exaggeration, "cfg_weight": args.cfg, "temperature": args.temperature},
    }
    (out / "timings.json").write_text(json.dumps({"stats": stats, "lines": timings}, indent=2), encoding="utf-8")
    print(json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
