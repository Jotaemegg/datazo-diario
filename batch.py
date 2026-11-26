"""Genera spec.json a partir de un plan compacto + la voz ya generada.

Uso:  python batch.py plan.json voz.mp3 salida_spec.json

plan.json:
{
  "slug": "venus", "date": "2026-11-27",
  "script": [                       # una entrada = una escena (una frase de la voz)
    {"say": "Un día en Venus dura más que su año.",
     "show": [["Un día en", "W"], ["VENUS", "Y", "box"], ["dura más que", "W"], ["su AÑO", "P"]],
     "emoji": ["🪐", "⏳"], "masc": "shock", "meme": null, "sfx": "vine_boom", "punch": true},
    ...
  ],
  "caption": "...", "tags": ["datoscuriosos", ...], "yt_title": "... #shorts", "sources": "..."
}
Colores: W blanco, Y amarillo, P rosa, C celeste, G gris. Estilo opcional: box | slam | pop.
"""
import json, re, subprocess, sys

STRONG = {"vine_boom", "boom_dramatico", "airhorn", "dun_dun_brass", "tubo_metal", "anime_wow"}


def silences(p):
    out = subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=noise=-32dB:d=0.12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    ss = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    se = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [(a + b) / 2 for a, b in zip(ss, se)]


def duration(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def boundaries(script, dur, mids):
    lens = [max(1, len(s["say"])) for s in script]
    tot = sum(lens); acc = 0; bs = []
    for L in lens[:-1]:
        acc += L
        guess = dur * acc / tot
        near = [m for m in mids if abs(m - guess) < 0.9 and (not bs or m > bs[-1] + 0.8)]
        bs.append(min(near, key=lambda m: abs(m - guess)) if near else guess)
    return bs


def layout(show, t0, span):
    """tokens -> líneas de palabras con tiempos. Palabras clave (box/slam o MAYÚSCULAS) van grandes en su línea."""
    lines, cur, curlen = [], [], 0
    n = len(show)
    for k, tok in enumerate(show):
        text, color = tok[0], tok[1]
        style = tok[2] if len(tok) > 2 else None
        big = style in ("box", "slam") or (text.isupper() and len(text) > 2)
        t = round(t0 + span * k / max(1, n), 2)
        words = text.split(" ")
        if big:
            if cur: lines.append(cur); cur, curlen = [], 0
            size = 130 if len(text) <= 9 else (112 if len(text) <= 12 else 96)
            w = [text, size, color, t] + ([style] if style else [])
            lines.append([w])
            continue
        for j, wd in enumerate(words):
            if curlen + len(wd) > 20 and cur:
                lines.append(cur); cur, curlen = [], 0
            cur.append([wd, 84, color, round(t + 0.08 * j, 2)])
            curlen += len(wd) + 1
    if cur: lines.append(cur)
    return lines


def key_time(lines):
    for ln in lines:
        for w in ln:
            if w[1] >= 96: return w[3]
    return lines[0][0][3] if lines else 0.3


def build(plan, voice, out):
    dur = duration(voice)
    mids = silences(voice)
    script = plan["script"]
    bs = boundaries(script, dur, mids)
    starts = [0.0] + bs
    ends = bs + [dur + 0.9]
    scenes, sfx = [], []
    for i, (s, e, item) in enumerate(zip(starts, ends, script)):
        d = round(e - s, 2)
        spoken = max(0.6, (dur - s if i == len(script) - 1 else d) - 0.2)
        lines = layout(item["show"], 0.05, spoken * 0.65)
        els = [{"type": "words", "y": item.get("y", 560), "lines": lines}]
        kt = key_time(lines)
        emo = item.get("emoji", [])
        has_masc = bool(item.get("masc"))
        if item.get("meme"):
            els.append({"type": "meme", "tag": item["meme"], "x": 540, "y": 1180, "size": 430, "t": round(kt, 2), "rot": -4 if i % 2 else 4})
            emo = emo[:1]
            ey = 1450
        else:
            ey = 1030 if has_masc else 1180
        if emo:
            xs = {1: [540], 2: [340, 740], 3: [260, 540, 820]}[min(3, len(emo))]
            anims = ["float", "bounce", "pulse", "wiggle"]
            for j, (ch, x) in enumerate(zip(emo[:3], xs)):
                els.append({"type": "emoji", "char": ch, "x": x, "y": ey, "size": 200 if has_masc or item.get("meme") else 260,
                            "t": round(0.25 + 0.15 * j, 2), "anim": anims[(i + j) % 4]})
        if has_masc and not item.get("meme"):
            els.append({"type": "mascota", "tag": item["masc"], "x": 540, "y": 1420, "size": 470,
                        "t": round(min(kt, 0.6), 2), "anim": "shake" if item["masc"] in ("shock", "grito", "enojo") else "bob"})
        if i == len(script) - 1:
            els.append({"type": "confetti", "x": 540, "y": 700, "t": 0.4})
        sc = {"dur": d, "elements": els}
        if item.get("sfx"):
            st = round(s + kt, 2)
            sfx.append({"name": item["sfx"], "t": st, "vol": item.get("vol", 0.55)})
            if item.get("punch", item["sfx"] in STRONG):
                sc["punch"] = [round(kt, 2)]
        if i == 0:
            sc["cover_until"] = max(1.2, kt + 0.1)
        scenes.append(sc)
    spec = {"tag": "DATO CURIOSO", "voice": voice, "sfx": sfx, "scenes": scenes}
    json.dump(spec, open(out, "w"), ensure_ascii=False, indent=1)
    print(f"ok {out}: {len(scenes)} escenas, {dur:.1f} s de voz")


if __name__ == "__main__":
    build(json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3])
