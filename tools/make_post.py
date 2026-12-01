#!/usr/bin/env python3
"""Pädagogen-Wiki: baut aus posts/<id>/spec.json die Medien und die post.json.

Aufruf: python3 tools/make_post.py posts/<id>
  - zeichnet Bilder (tools/render.js), bei Reels zusätzlich video.mp4 (ffmpeg, stumm)
  - schreibt post.json mit "approved": false. Freigegeben wird erst nach "Ja, posten".
"""
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from lesezeit import lesezeit  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent


VOICE_DIR = pathlib.Path("/mnt/project-files/paedagogen-wiki/stimme")
MUSIC_DIR = pathlib.Path("/mnt/project-files/paedagogen-wiki/musik")


def speak(d: pathlib.Path, scenes: list) -> list:
    """Spricht jede Szene mit der freien Piper-Stimme ein (Modell liegt in VOICE_DIR, nicht im Repo).
    Gibt die Dauer je Szene in Sekunden zurück, oder [] wenn keine Stimme verfügbar ist."""
    import os
    # Stimme wählen: PW_VOICE (Teil des Dateinamens), sonst Datei "standard.txt" in VOICE_DIR, sonst die erste
    want = os.environ.get("PW_VOICE") or ((VOICE_DIR / "standard.txt").read_text().strip() if (VOICE_DIR / "standard.txt").exists() else "")
    models = [m for m in sorted(VOICE_DIR.glob("*.onnx")) if want in m.name] or sorted(VOICE_DIR.glob("*.onnx"))
    # Stimme nur, wenn die Person eine ausgewählt hat (Datei aktiv.txt in VOICE_DIR) oder PW_VOICE gesetzt ist
    if not (os.environ.get("PW_VOICE") or (VOICE_DIR / "aktiv.txt").exists()):
        return []
    if not models:
        return []
    import re
    import wave
    from piper import PiperVoice
    from piper.config import SynthesisConfig
    voice = PiperVoice.load(str(models[0]))
    # ruhig und entspannt: langsamer, etwas mehr Melodie, Pause zwischen Überschrift und Erklärung
    cfg = SynthesisConfig(length_scale=1.22, noise_scale=0.6, noise_w_scale=0.9)
    out = d / "voice"
    out.mkdir(exist_ok=True)
    lens = []
    for i, scene in enumerate(scenes, 1):
        rate, frames = None, b""
        for j, t in enumerate(scene):
            t = re.sub(r"<[^>]+>", " ", t.replace("&shy;", "")).replace("„", "").replace("“", "").strip()
            if not t:
                continue
            t = t if t[-1] in ".!?" else t.rstrip(":") + "."
            tmp = out / "tmp.wav"
            with wave.open(str(tmp), "wb") as wf:
                voice.synthesize_wav(t, wf, syn_config=cfg)
            with wave.open(str(tmp), "rb") as wf:
                rate, width = wf.getframerate(), wf.getsampwidth()
                if frames:
                    frames += b"\x00" * int(rate * 0.55) * width  # Atempause
                frames += wf.readframes(wf.getnframes())
        with wave.open(str(out / f"scene-{i:02d}.wav"), "wb") as wf:
            wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(rate); wf.writeframes(frames)
        lens.append(len(frames) / 2 / rate)
    return lens


def make_video(d: pathlib.Path, scenes: list, fade=0.3, voice=True) -> None:
    # Jede Szene bleibt so lange stehen, dass man sie entspannt lesen kann (tools/lesezeit.py)
    # und, mit Stimme, bis der Text fertig vorgelesen ist.
    vl = speak(d, scenes) if voice else []
    durs = [max(lesezeit(*s), (vl[i] + 0.8) if vl else 0) + fade for i, s in enumerate(scenes)]
    n = len(scenes)
    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for i, t in enumerate(durs):
        args += ["-loop", "1", "-t", str(t), "-i", str(d / f"scene-{i + 1}.png")]
    total = sum(durs) - fade * (n - 1)
    args += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo"]
    fc, prev, off = [], "[0:v]", 0.0
    starts = [0.0]
    for i in range(1, n):
        off += durs[i - 1] - fade
        starts.append(off)
        fc.append(f"{prev}[{i}:v]xfade=transition=fade:duration={fade}:offset={off:.2f}[v{i}]")
        prev = f"[v{i}]"
    fc.append(f"{prev}format=yuv420p,fps=30[out]")
    audio = [f"[{n}:a]anull[a0]"]
    mix = ["[a0]"]
    k = n + 1
    if vl:
        for i in range(n):
            args += ["-i", str(d / "voice" / f"scene-{i + 1:02d}.wav")]
            ms = int((starts[i] + 0.15) * 1000)
            audio.append(f"[{k}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,afade=t=in:d=0.06,lowpass=f=6500,acompressor=threshold=0.1:ratio=2:attack=25:release=250,aecho=0.8:0.5:40|70:0.10|0.06,adelay={ms}|{ms}[s{i}]")
            mix.append(f"[s{i}]")
            k += 1
    music = sorted(MUSIC_DIR.glob("*.mp3")) if MUSIC_DIR.exists() else []
    if music:
        args += ["-stream_loop", "-1", "-i", str(music[0])]
        vol = 0.10 if vl else 0.25  # mit Stimme sehr leise darunter
        audio.append(f"[{k}:a]aresample=44100,volume={vol},afade=t=out:st={max(total - 1.5, 0):.2f}:d=1.5[m]")
        mix.append("[m]")
    audio.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:normalize=0,atrim=0:{total:.2f},alimiter=limit=0.89[aout]")
    fc += audio
    args += ["-filter_complex", ";".join(fc), "-map", "[out]", "-map", "[aout]", "-c:v", "libx264",
             "-preset", "medium", "-crf", "20", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart",
             str(d / "video.mp4")]
    subprocess.run(args, check=True)


def main(rel: str) -> None:
    d = (ROOT / rel).resolve()
    spec = json.loads((d / "spec.json").read_text(encoding="utf-8"))
    subprocess.run(["node", str(ROOT / "tools" / "render.js"), str(d)], check=True)
    post = {k: spec[k] for k in ("type", "publish_at", "caption", "first_comment", "platforms", "youtube") if k in spec}
    post["approved"] = False
    if spec["type"] == "reel":
        n = len(spec["design"]["scenes"])
        make_video(d, spec["design"]["scenes"])
        for i in range(n):
            (d / f"scene-{i + 1}.png").unlink()
        post["video"], post["cover"] = "video.mp4", "cover.jpg"
    else:
        slides = sorted(p.name for p in d.glob("slide-*.jpg"))
        alts = spec.get("alts", [])
        post["images"] = [{"file": f, "alt": alts[i] if i < len(alts) else ""} for i, f in enumerate(slides)]
        if len(slides) > 1:
            post["type"] = "carousel"
    (d / "post.json").write_text(json.dumps(post, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("fertig:", d.name)


if __name__ == "__main__":
    main(sys.argv[1])
