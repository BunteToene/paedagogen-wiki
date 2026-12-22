#!/usr/bin/env python3
"""Reel v2 (Victoria-Stimme, Animation, Takt-Untertitel, leise Musik) aus spec.json bauen.
Aufruf: python3 tools/reel2/build.py <post-ordner>  ->  video.mp4 + cover.jpg im Post-Ordner
spec.design.v2 = {hook:[gross, zeile2], bar:[ueberschrift, unterzeile], promise:[satz, pille],
                  items:[[text, label] x3], why, end:[frage, zusatz], say:[8 Sprechsätze]}
say-Reihenfolge: hook1, hook2, promise, item1, item2, item3, why, end (je max. ca. 5 s).
Seit 11.12.: GSAP-Bewegung (Karten federn, Nummern ploppen), Wort-für-Wort-Untertitel, Fortschrittsbalken,
danach automatische Abschrift mit faster-whisper (WHISPER=0 schaltet ab).
Einmalig im Container: npm i -g gsap; pip install faster-whisper soundfile; apt-get install -y espeak-ng"""
import json, os, pathlib, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
MODEL = pathlib.Path(os.environ.get("VICTORIA", "/mnt/project-files/paedagogen-wiki/stimme/victoria-onnx"))
MUSIC = pathlib.Path("/mnt/project-files/paedagogen-wiki/musik/spring-in-my-step.mp3")
d = pathlib.Path(sys.argv[1]).resolve()
spec = json.loads((d / "spec.json").read_text(encoding="utf-8"))
v2 = spec.get("v2") or spec["design"]["v2"]
OUT = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else d / "video.mp4"
COVER = OUT.with_suffix(".jpg") if len(sys.argv) > 2 else d / "cover.jpg"
assert len(v2["say"]) == 8 and len(v2["items"]) == 3
W = pathlib.Path("/tmp") / ("reel2_" + d.name); shutil.rmtree(W, ignore_errors=True); W.mkdir()
(W / "say.json").write_text(json.dumps(v2["say"], ensure_ascii=False))
(W / "keys.json").write_text(json.dumps(v2.get("keys", [None] * 8), ensure_ascii=False))
(W / "data.json").write_text(json.dumps({**v2, "accent": spec.get("accent")}, ensure_ascii=False))
CLONE = os.environ.get("CLONE")  # geklonte Stimme (15.12.2026): fertige Sätze statt Victoria
subprocess.run([sys.executable, str(HERE / ("tts_clone.py" if CLONE else "tts.py")), str(W / "say.json"), str(W / "voice"), str(MODEL)], check=True)
subprocess.run([sys.executable, str(HERE / "timeline.py"), str(W)], check=True)
env = {**os.environ, "NODE_PATH": subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()}
subprocess.run(["node", str(HERE / "anim.js"), str(W)], check=True, env=env)
tl = json.loads((W / "timeline.json").read_text()); T = tl["total"]
starts = [tl["starts"][0], tl["hook2"]] + tl["starts"][1:]
args = ["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-pattern_type", "glob", "-i", str(W / "frames/f*.jpg")]
fc, mix = [], []
for i, s in enumerate(starts):
    args += ["-i", str(W / f"voice/line-{i:02d}.wav")]; ms = int(s * 1000)
    fc.append(f"[{i+1}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,highpass=f=70,"+("" if CLONE else "equalizer=f=180:t=q:w=1.2:g=1.5,deesser=i=0.35,treble=g=-2:f=7000,")
              + f"acompressor=threshold=0.12:ratio=2:attack=30:release=300,adelay={ms}|{ms}[s{i}]"); mix.append(f"[s{i}]")
# leiser, weicher Klick als Erkennungs-Ton (selbst erzeugt, keine Lizenz nötig)
sfx = tl.get("sfx", [])
if sfx and os.environ.get("SFX", "1") == "1":
    click = W / "click.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i",
                    "aevalsrc='0.6*sin(2*PI*(520+500*exp(-t*40))*t)*exp(-t*28)':s=44100:d=0.25",
                    "-af", "lowpass=f=3500", str(click)], check=True)
    for j, s in enumerate(sfx):
        if s >= T: continue
        args += ["-i", str(click)]; ms = int(s * 1000); idx = len(starts) + 1 + j
        fc.append(f"[{idx}:a]aresample=44100,pan=stereo|c0=c0|c1=c0,volume=0.22,adelay={ms}|{ms}[x{j}]"); mix.append(f"[x{j}]")
    nsfx = len([s for s in sfx if s < T])
else:
    nsfx = 0
if MUSIC.exists():
    k = len(starts) + 1 + nsfx
    args += ["-stream_loop", "-1", "-i", str(MUSIC)]
    fc.append(f"[{k}:a]aresample=44100,volume=0.1,afade=t=in:d=0.2,afade=t=out:st={T-1.5:.2f}:d=1.5[m]"); mix.append("[m]")
fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=longest:normalize=0,apad,atrim=0:{T},alimiter=limit=0.89[a]")
args += ["-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-t", str(T), str(OUT)]
subprocess.run(args, check=True)
# Vorschaubild: Hook voll sichtbar (ca. 1,2 s)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.2", "-i", str(OUT), "-frames:v", "1", "-q:v", "2", str(COVER)], check=True)
if CLONE:  # geschnittene Sätze und Zeitplan für die Prüfung aufheben (melodie/Satzende)
    K = pathlib.Path(CLONE).parent / "schnitt"; shutil.rmtree(K, ignore_errors=True); shutil.copytree(W / "voice", K); shutil.copy(W / "timeline.json", K)
shutil.rmtree(W)
print("fertig:", d.name, T, "s")
# Gesprochenes abschreiben lassen (Prüfliste Teil 9): Sinn mit say vergleichen
if os.environ.get("WHISPER", "1") == "1":
    try:
        import numpy as np
        from faster_whisper import WhisperModel
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(OUT), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                             capture_output=True, check=True).stdout
        segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.float32), language="de")
        print("WHISPER:", " | ".join(s.text.strip() for s in segs))
        print("SOLL:   ", " | ".join(v2["say"]))
    except ImportError:
        print("WHISPER: nicht installiert, Gesprochenes NICHT geprüft")
