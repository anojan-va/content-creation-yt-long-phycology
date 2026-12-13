"""Build parts/part1.json for the 1-minute "Why Your Brain Won't Shut Up at 2 AM" sample.

Editing style (the 7th look, borrowing the reference video's motion-graphics ideas):
- "cine" film-halation grade on stock (Lemo Opuscar-inspired film look)
- "outline" hollow-to-solid-yellow Anton captions
- "beat": 0.018 librosa beat-synced zoom pulse on strong beats of the music bed
- "burn" warm film-burn transitions + zoom/rgb/pixel transitions into graphics
- 4 new motion graphics: Manim-style math write-on donut & axes/bars, 8-bit pixel-art arcade scene,
  3D orbiting wireframe brain, and gravity/bounce physics-stacking thought blocks.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent


def I(n, f=(.5, .5), z=1.1, **kw):
    return {"img": f"../img/o-{n}.jpg", "focus": list(f), "zoom": z, **kw}


def V(n, st=1.0, z=1.08, **kw):
    return {"video": f"../stock/{n}.mp4", "start": st, "zoom": z, **kw}


def M(*lines, mark=None, times=None, **kw):
    return {"mg": "marker", "lines": list(lines), "mark": mark or [lines[-1]], "times": times or [0.0] * len(lines), **kw}


def LT(title, sub, at=0.1):
    return {"mg": "lower_third", "title": title, "sub": sub, "at": at}


def NOTE(title, text, at=0.1):
    return {"mg": "notify", "title": title, "text": text, "at": at}


TRACKS = {
    "intrigue": ("../../../reels/audio/music/echoes.mp3", 140.0),
    "tense": ("../../../reels/audio/music/out-of-this-world.mp3", 80.0),
    "warm": ("../../../reels/audio/music/fifth-of-february.mp3", 20.0),
}

P1 = [
    ("It's two in the morning.",
     V("insomnia-clock", 2.0, z=1.08),
     {"sfx": ["hook", {"name": "tick", "at": "@two"}], "punch": {"at": "@two", "zoom": 1.24},
      "overlays": [{"mg": "tag", "text": "● 02:00 AM", "at": 0.1}], "music": "intrigue"}),

    ("Your body is exhausted,",
     I("bed-awake", (.34, .48), 1.15, to=[.32, .45], to_zoom=1.45, drift=0),
     {"in": "burn"}),

    ("but your brain just called a meeting.",
     I("brain-meeting-c", (.5, .42), 1.05, to=[.54, .28], to_zoom=1.42, drift=0),
     {"in": "zoom", "sfx": [{"name": "reveal", "at": "@meeting", "gain": 0.6}]}),

    ("That thing you said at work.",
     V("office-meeting", 2.0, z=1.08),
     {"in": "whip"}),

    ("The text she never answered.",
     {"mg": "physics", "title": "2:00 AM AGENDA",
      "blocks": [["WORK MISTAKE", 0.05], ["NO REPLY", "@never"]]},
     {"in": "rgb", "sfx": [{"name": "impact", "at": 0.35, "gain": 0.5},
                           {"name": "boom", "at": "@never", "gain": 0.55}]}),

    ("A conversation from six years ago",
     I("replay-b", (.55, .45), 1.05, to=[.65, .36], to_zoom=1.4, drift=0),
     {"in": "burn"}),

    ("that you still replay, word for word.",
     I("replay-b", (.36, .48), 1.45, to=[.66, .34], to_zoom=1.55, drift=0),
     {"in": "cut", "overlays": [{"mg": "tag", "text": "◀◀ REPLAY  6 YRS AGO", "at": "@replay"}],
      "sfx": [{"name": "shutter", "at": "@replay"}]}),

    ("If that's you, you're not broken.",
     M("YOU'RE", "NOT BROKEN.", mark=["NOT BROKEN."], times=[0.0, "@not"]),
     {"in": "pixel", "music": "tense", "sfx": [{"name": "bass", "at": "@broken", "gain": 0.6}]}),

    ("Your brain is doing exactly what it was built to do.",
     {"mg": "orbit3d", "label": "DEFAULT MODE", "at": "@built"},
     {"in": "zoom", "sfx": [{"name": "reveal", "at": "@built", "gain": 0.55}]}),

    ("My friend Emma calls it her night shift.",
     V("emma-awake", 2.0, z=1.1),
     {"in": "burn", "music": "warm", "pause_before": 0.25,
      "overlays": [LT("EMMA", "My friend · 'The Night Shift'", at="@Emma")]}),

    ("The moment the lights go off,",
     V("emma-bed", 2.0, z=1.08),
     {"in": "cut", "fx": [{"name": "light_off", "at": "@off"}],
      "sfx": [{"name": "switch", "at": "@off", "gain": 0.85}]}),

    ("her mind clocks in.",
     {"mg": "arcade", "clock": "02:00", "title": "NIGHT SHIFT", "sub": "MIND CLOCKS IN", "at": "@clocks"},
     {"in": "pixel", "sfx": [{"name": "click", "at": "@clocks", "gain": 0.8},
                             {"name": "pop", "at": "@in", "gain": 0.6}]}),

    ("And here's what surprised me.",
     I("surprised-b", (.45, .42), 1.08, to=[.38, .35], to_zoom=1.42, drift=0),
     {"in": "whip", "music": "intrigue", "pause_before": 0.25}),

    ("In 2010, two Harvard researchers, Matthew Killingsworth and Daniel Gilbert,",
     V("campus", 2.0, z=1.08),
     {"in": "burn", "overlays": [LT("KILLINGSWORTH & GILBERT (2010)", "Harvard University · Science", at="@Harvard")]}),

    ("pinged over two thousand people on their phones at random moments of the day.",
     V("phone-ping", 1.5, z=1.12),
     {"in": "whip", "overlays": [NOTE("Harvard Study", "What are you thinking right now?", at="@pinged")],
      "sfx": [{"name": "pop", "at": "@pinged", "gain": 0.7}]}),

    ("Almost half the time, forty-seven percent,",
     {"mg": "manim", "mode": "donut", "title": "MIND WANDERING STUDY", "pct": 47, "at": "@half",
      "lines": ["Wandering mind", "47% of the day"], "line_times": [0.1, "@half"]},
     {"in": "zoom", "sfx": [{"name": "sweep", "at": "@half", "gain": 0.55},
                            {"name": "bass", "at": "@percent", "gain": 0.6}]}),

    ("people weren't thinking about what they were doing.",
     I("wander", (.52, .42), 1.05, to=[.48, .25], to_zoom=1.42, drift=0),
     {"in": "burn"}),

    ("And when their minds wandered, they were usually less happy.",
     {"mg": "manim", "mode": "bars", "title": "HAPPINESS SCORE", "axis": "Mood",
      "bars": [["PRESENT", 82, "blue"], ["WANDERING", 42, "yellow"]], "times": [0.2, "@less"]},
     {"in": "whip", "sfx": [{"name": "impact", "at": "@less", "gain": 0.55}]}),

    ("So overthinking isn't a flaw in you.",
     I("dial", (.48, .48), 1.08, to=[.36, .42], to_zoom=1.38, drift=0),
     {"in": "burn", "music": "tense"}),

    ("It's your brain's default setting.",
     {"mg": "orbit3d", "label": "DEFAULT SETTING", "at": "@default"},
     {"in": "rgb", "sfx": [{"name": "bass", "at": "@default", "gain": 0.65}]}),

    ("But why does it get so loud at night?",
     I("loud-night-b", (.5, .44), 1.05, to=[.5, .36], to_zoom=1.45, drift=0),
     {"in": "rgb", "shake": ["@loud"], "music_fx": "muffle",
      "sfx": [{"name": "zap", "at": "@loud", "gain": 0.5}]}),

    ("That's the part almost nobody talks about.",
     V("window-night", 2.0, z=1.1),
     {"in": "burn", "voice_fx": {"at": "@nobody", "fx": "echo"},
      "sfx": [{"name": "boom", "at": "@nobody", "gain": 0.6}]}),
]

SFX_FOR = {
    "burn": "swoosh",
    "pixel": "glitch-hit",
    "rgb": "zap",
    "whip": "swoosh-fast",
    "zoom": "sweep",
    "flash": "swoosh-fast",
    "dip": "whoosh",
}


def kind(v):
    return "img" if "img" in v else "video" if "video" in v else "mg"


def words(s):
    return [re.sub(r"[^a-z0-9']", "", w.lower()) for w in s.split()]


def auto(shots):
    out, prev = [], None
    for sh in shots:
        sh = dict(sh)
        k = kind(sh["v"])
        if "in" not in sh and prev:
            sh["in"] = "cut"
        if sh.get("in") in SFX_FOR:
            sh["sfx"] = [{"name": SFX_FOR[sh["in"]], "gain": 0.45}] + sh.get("sfx", [])
        if k == "mg":
            sh.setdefault("captions", False)
        for ov in sh.get("overlays", []):
            if ov["mg"] == "lower_third":
                sh["sfx"] = sh.get("sfx", []) + [{"name": "swoosh-fast", "at": ov["at"], "gain": 0.5}]
            if ov["mg"] == "notify":
                sh["sfx"] = sh.get("sfx", []) + [{"name": "pop", "at": ov["at"], "gain": 0.6}]
        out.append(sh)
        prev = k
    return out


def split_long(shots, limit=4.6):
    wj = HERE.parent / "output" / "overthinking" / "sample_work" / "whisper.json"
    if not wj.exists():
        return shots
    ws_t = [w["start"] for w in json.loads(wj.read_text())["words"]]
    counts = [len(words(sh["text"])) for sh in shots]
    scale = len(ws_t) / sum(counts)
    starts, c = [], 0
    for k in counts:
        starts.append(ws_t[min(len(ws_t) - 1, round(c * scale))])
        c += k
    ends = starts[1:] + [ws_t[-1] + 0.6]
    out = []
    for sh, b, e in zip(shots, starts, ends):
        d, k = e - b, kind(sh["v"])
        ws = sh["text"].split()
        if d <= limit or k == "mg" or len(ws) < 6 or sh.get("punch"):
            out.append(sh)
            continue
        mid = len(ws) / 2
        cand = [i for i in range(2, len(ws) - 2) if ws[i - 1][-1] in ",.?!;:"] or list(range(2, len(ws) - 2))
        cut = min(cand, key=lambda i: abs(i - mid) - (0.6 if ws[i - 1][-1] in ",.?!;:" else 0))
        first, second = " ".join(ws[:cut]), " ".join(ws[cut:])
        tail = set(words(second))
        a = dict(sh, text=first)
        b2 = {"text": second, "in": "cut", "sfx": [{"name": "swoosh-fast", "gain": 0.3}]}
        for key in ("sfx", "overlays", "shake"):
            items = sh.get(key, [])
            mv = [x for x in items if isinstance(x.get("at") if isinstance(x, dict) else x, str)
                  and re.sub(r"[+\-][\d.]+$", "", (x["at"] if isinstance(x, dict) else x))[1:].lower() in tail]
            if items:
                a[key] = [x for x in items if x not in mv]
            if mv:
                b2[key] = b2.get(key, []) + mv
        if "voice_fx" in sh and sh["voice_fx"]["at"][1:].lower() in tail:
            b2["voice_fx"] = a.pop("voice_fx")
        v = dict(sh["v"])
        if k == "img":
            v.pop("to", None), v.pop("to_zoom", None), v.pop("drift", None)
            z = v.get("zoom", 1.1)
            v["zoom"] = round(z / 1.3, 2) if z >= 1.45 else round(min(1.6, z * 1.25), 2)
        else:
            v.update(start=round(v.get("start", 1.0) + d * cut / len(ws), 2),
                     zoom=round(v.get("zoom", 1.08) * 1.15, 2))
        b2["v"] = v
        out += [a, b2]
    return out


def main():
    want = words((HERE / "parts" / "p1.txt").read_text())
    got = [w for t, _, _ in P1 for w in words(t)]
    if want != got:
        i = next(i for i, (a, b) in enumerate(zip(want + ["<end>"], got + ["<end>"])) if a != b)
        raise SystemExit(f"shot text differs at word {i}: script {want[i:i + 6]} vs shots {got[i:i + 6]}")
    shots = split_long(auto([{"text": t, "v": v, **ex} for t, v, ex in P1]))
    cues, used = [], set()
    for i, sh in enumerate(shots):
        m = sh.pop("music", None)
        if m:
            cues.append({"shot": i, "music": TRACKS[m][0], **({"start": TRACKS[m][1]} if m not in used else {})})
            used.add(m)
    spec = {
        "out": "../../output/overthinking/sample.mp4",
        "audio": "p1.wav",
        "speed": 1.0,
        "tail": 1.6,
        "music_fade": 1.6,
        "fade_out": 1.4,
        "music_cues": cues,
        "music_volume": 0.32,
        "progress": True,
        "style": {
            "grade": "cine",
            "captions": "outline",
            "caption_y": 0.86,
            "vignette": 0.36,
            "grain": 4,
            "beat": 0.018,
            "chip": {"text": "2:00 AM · OVERTHINKING", "from": 2.5},
        },
        "shots": shots,
    }
    (HERE / "parts" / "part1.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False))
    kinds = [kind(s["v"]) for s in shots]
    print(f"sample: {len(shots)} shots ({kinds.count('img')} AI, {kinds.count('video')} stock, {kinds.count('mg')} graphics)")


if __name__ == "__main__":
    main()
