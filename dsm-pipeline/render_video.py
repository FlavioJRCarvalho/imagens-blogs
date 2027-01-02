"""Gerador de Shorts stickman do Dinheiro Sem Máscara.
Uso: python3 render_video.py <pasta_do_video>
A pasta tem spec.json e audio/<id>.mp3 (uma linha de voz por id). Saídas na pasta:
video.mp4 (final com voz, legenda e vinheta -14 LUFS), miniatura.jpg, lines.json.
"""
import math, subprocess, sys, json, os
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FB = "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
def font(s): return ImageFont.truetype(FB, s)
NAVY = (26, 35, 64); CREAM = (255, 244, 224); ORANGE = (255, 122, 24)
RED = (214, 40, 57); GREEN = (40, 160, 90); GRAY = (226, 230, 238); WHITE = (255, 255, 255)
SKIN = (255, 236, 210); PANTS = (52, 70, 120); SHOE = (60, 45, 40); HAIR_B = (90, 55, 40); HAIR_C = (40, 30, 30)

D = sys.argv[1].rstrip("/") + "/"
SPEC = json.load(open(D + "spec.json"))
SHIRT = {k: tuple(v) for k, v in SPEC.get("shirts", {"bia": [190, 60, 80], "caio": [90, 90, 170]}).items()}
NAMES = SPEC["names"]

def dur_of(i):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{D}audio/{i}.mp3"])
    return float(out.strip())

T0 = 4.0
t = T0; lines = []
for l in SPEC["lines"]:
    du = dur_of(l["id"])
    lines.append(dict(id=l["id"], who=l["who"], txt=l["text"], s=t, e=t + du, dur=du))
    t += du + 0.4
TOTAL = t + 0.5
json.dump(lines, open(D + "lines.json", "w"))
L = {l["id"]: l for l in lines}
EMO = {}
for l in SPEC["lines"]:
    for who, e in l.get("emo", {}).items(): EMO[(who, l["id"])] = e
FIRST_CAIO = next(l for l in lines if l["who"] == "caio")

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def speaking(now, who): return any(l["who"] == who and l["s"] <= now <= l["e"] for l in lines)
def wrap(d, text, f, maxw):
    words, out, cur = text.split(), [], ""
    for w in words:
        c = (cur + " " + w).strip()
        if d.textlength(c, font=f) <= maxw: cur = c
        else: out.append(cur); cur = w
    out.append(cur); return out

CURID = [lines[0]["id"]]

def stick(d, x, y, now, who, kind, scale=1.0, facing=1, walk=False, label=""):
    sp = speaking(now, who); emo = EMO.get((who, CURID[0]), "calm"); s = scale
    breathe = math.sin(now * 2.4 + x) * 4 * s
    step = math.sin(now * 11) if walk else 0
    y = y + ((abs(step) * -10 * s) if walk else breathe)
    lw = max(3, int(9 * s)); hr = 82 * s
    hx, hy = x, y - 255 * s + breathe * 0.4
    tor_top = hy + hr + 6 * s; tor_bot = y
    fem = kind == "bia"; col = SHIRT[kind]
    for dx, ph in ((-30, 1), (30, -1)):
        fx = x + dx * s * (1 if fem else 1.3) + (step * ph * 34 * s if walk else 0)
        lift = (max(0, step * ph) * 22 * s) if walk else 0
        top = (x + dx * (0.7 if not fem else 1) * s, tor_bot + (55 if fem else -5) * s)
        bot = (fx, tor_bot + 140 * s - lift)
        d.line([top, bot], fill=(235, 200, 170) if fem else PANTS, width=int((16 if fem else 26) * s))
        d.ellipse([bot[0] - 26 * s, bot[1] - 12 * s, bot[0] + 34 * s, bot[1] + 16 * s], fill=SHOE, outline=NAVY, width=max(2, int(3 * s)))
    if fem:
        d.ellipse([hx - hr - 16 * s, hy - hr - 12 * s, hx + hr + 16 * s, hy + hr + 100 * s], fill=HAIR_B, outline=NAVY, width=max(2, int(4 * s)))
        d.polygon([(x - 48 * s, tor_top), (x + 48 * s, tor_top), (x + 100 * s, tor_bot + 60 * s), (x - 100 * s, tor_bot + 60 * s)], fill=col, outline=NAVY)
        d.rectangle([x - 6 * s, tor_top, x + 6 * s, tor_bot + 55 * s], fill=(90, 45, 120))
    else:
        d.rounded_rectangle([x - 55 * s, tor_top, x + 55 * s, tor_bot + 10 * s], radius=int(24 * s), fill=col, outline=NAVY, width=max(2, int(4 * s)))
    sh1 = (x + 50 * facing * s, tor_top + 25 * s); sh2 = (x - 50 * facing * s, tor_top + 25 * s)
    def arm(shp, hand):
        mid = ((shp[0] + hand[0]) / 2 + 10 * facing * s, (shp[1] + hand[1]) / 2 + 18 * s)
        d.line([shp, mid, hand], fill=col, width=int(22 * s), joint="curve")
        d.ellipse([hand[0] - 14 * s, hand[1] - 14 * s, hand[0] + 14 * s, hand[1] + 14 * s], fill=SKIN)
    if emo == "shock":
        arm(sh1, (x + 62 * facing * s, hy + 55 * s)); arm(sh2, (x - 62 * facing * s, hy + 55 * s))
    elif walk:
        arm(sh1, (x + 70 * facing * s + step * 40 * s, tor_top + 130 * s)); arm(sh2, (x - 70 * facing * s - step * 40 * s, tor_top + 130 * s))
    elif sp:
        g = math.sin(now * 5.5)
        arm(sh1, (x + (130 + 25 * g) * facing * s, tor_top - 10 * s + 55 * g * s)); arm(sh2, (x - (95 + 15 * g) * facing * s, tor_top + 95 * s - 30 * g * s))
    else:
        sw = math.sin(now * 2 + x) * 8 * s
        arm(sh1, (x + 100 * facing * s, tor_top + 125 * s + sw)); arm(sh2, (x - 100 * facing * s, tor_top + 125 * s - sw))
    d.rectangle([x - 12 * s, hy + hr - 6 * s, x + 12 * s, tor_top + 4 * s], fill=SKIN)
    d.ellipse([hx - hr - 10 * s, hy - 12 * s, hx - hr + 16 * s, hy + 26 * s], fill=SKIN, outline=NAVY, width=max(2, int(3 * s)))
    d.ellipse([hx + hr - 16 * s, hy - 12 * s, hx + hr + 10 * s, hy + 26 * s], fill=SKIN, outline=NAVY, width=max(2, int(3 * s)))
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=SKIN, outline=NAVY, width=lw)
    hc = HAIR_B if fem else HAIR_C
    d.pieslice([hx - hr - 2, hy - hr - 2, hx + hr + 2, hy + hr * (0.05 if fem else -0.15)], 180, 360, fill=hc, outline=NAVY, width=max(2, int(4 * s)))
    if fem: d.ellipse([hx + 40 * s, hy - hr - 28 * s, hx + 100 * s, hy - hr + 32 * s], fill=(230, 80, 120), outline=NAVY, width=max(2, int(3 * s)))
    look = 6 * s * facing; ey = hy - 8 * s; blink = (int(now * 10 + x) % 37 == 0)
    for dx in (-30, 30):
        ex = hx + dx * s
        if blink: d.line([(ex - 11 * s, ey), (ex + 11 * s, ey)], fill=NAVY, width=max(2, int(4 * s)))
        else:
            rr = (16 if emo in ("surprise", "shock") else 13) * s
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=WHITE, outline=NAVY, width=max(2, int(3 * s)))
            pr = 6.5 * s; d.ellipse([ex + look - pr, ey - pr, ex + look + pr, ey + pr], fill=NAVY)
    br = {"worry": (-10, 10), "surprise": (-14, -14), "shock": (-16, -16), "focus": (8, -8), "happy": (-4, -4), "calm": (0, 0)}[emo]
    for sgn in (-1, 1):
        ex = hx + sgn * 30 * s; yy = ey - 30 * s - (br[0] if emo in ("surprise", "shock", "happy") else 0) * s
        tilt = (br[0] if sgn == -1 else br[1]) * s * (0.5 if emo in ("worry", "focus") else 0)
        d.line([(ex - 14 * s, yy + tilt), (ex + 14 * s, yy - tilt)], fill=NAVY, width=max(2, int(5 * s)))
    for dx in (-48, 48): d.ellipse([hx + dx * s - 13 * s, hy + 22 * s, hx + dx * s + 13 * s, hy + 40 * s], fill=(255, 190, 180))
    my = hy + 42 * s; open_ = sp and int(now * 9) % 2 == 0
    if emo in ("surprise", "shock") or open_:
        hh = 24 if emo == "shock" else 16
        d.ellipse([hx - 16 * s, my - 6 * s, hx + 16 * s, my + hh * s], fill=(120, 30, 40), outline=NAVY, width=max(2, int(3 * s)))
    elif emo == "worry": d.arc([hx - 20 * s, my + 2 * s, hx + 20 * s, my + 26 * s], 200, 340, fill=NAVY, width=max(2, int(5 * s)))
    else: d.line([(hx - 16 * s, my + 6 * s), (hx + 16 * s, my + 6 * s)], fill=NAVY, width=max(2, int(5 * s)))
    if label:
        f = font(34); tw = d.textlength(label, font=f)
        d.rounded_rectangle([x - tw / 2 - 16, 987, x + tw / 2 + 16, 1039], radius=14, fill=NAVY)
        d.text((x - tw / 2, 989), label, font=f, fill=WHITE)

def bubble(d, x, y, w, text, fill, color, size=34):
    f = font(size); ls = wrap(d, text, f, w - 40); h = len(ls) * (size + 10) + 30
    d.rounded_rectangle([x, y, x + w, y + h], radius=26, fill=fill)
    for k, ln in enumerate(ls): d.text((x + 22, y + 15 + k * (size + 10)), ln, font=f, fill=color)

def caption(d, now):
    for l in lines:
        if l["s"] - 0.05 <= now <= l["e"] + 0.15:
            big = len(l["txt"]) > 120
            f = font(34 if big else 40); ls = wrap(d, l["txt"], f, 720 if big else 660)
            y = 1070
            if l["id"] == "n0" and now >= l["s"] + 0.45: y = 990 if big else 1010
            for ln in ls:
                tw = d.textlength(ln, font=f); x = 450 - tw / 2
                for ox, oy in ((-2, 0), (2, 0), (0, -2), (0, 2)): d.text((x + ox, y + oy), ln, font=f, fill=NAVY)
                d.text((x, y), ln, font=f, fill=(255, 240, 120)); y += 46 if big else 54
            return

def stamp(im, text, cx, cy, a):
    st = Image.new("RGBA", (620, 150), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    sd.rounded_rectangle([0, 0, 619, 149], radius=24, outline=RED, width=10)
    ff = font(80); tw = sd.textlength(text, font=ff); sd.text((310 - tw / 2, 28), text, font=ff, fill=RED)
    st = st.rotate(-10, expand=True, resample=Image.BICUBIC); sc = 0.35 + 0.15 * a
    st = st.resize((int(st.width * sc), int(st.height * sc))); im.paste(st, (cx - st.width // 2, cy), st)

# tempos dos passos do cartão final: posição do trecho dentro da fala do narrador
NAR = L["n0"]
def step_offsets():
    out = []
    for _, anchor in SPEC["steps"]:
        pos = NAR["txt"].find(anchor)
        pos = 0 if pos < 0 else pos
        out.append(max(1.0, NAR["dur"] * pos / max(1, len(NAR["txt"])) - 0.2))
    return out
STEP_OFF = step_offsets()
BANNER_END = max(1.0, STEP_OFF[0] - 0.2)

def scene(now):
    im = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(im)
    d.rectangle([0, 1380, W, H], fill=(236, 214, 178)); d.rectangle([0, 0, W, 240], fill=(250, 232, 200))
    hook_end = T0 - 0.8; hk = SPEC["hook"]
    if now < hook_end:
        d.rounded_rectangle([250, 470, 760, 1000], radius=50, fill=NAVY)
        d.rounded_rectangle([272, 510, 738, 960], radius=30, fill=WHITE)
        d.rounded_rectangle([300, 485, 720, 497], radius=5, fill=(90, 100, 130))
        if ease((now - 0.2) / 0.3) > 0.02:
            d.rounded_rectangle([292, 545, 718, 615], radius=18, fill=GREEN if hk.get("green") else RED)
            d.text((312, 560), hk["header"], font=font(32), fill=WHITE)
        if ease((now - 1.3) / 0.3) > 0.02: bubble(d, 292, 640, 426, hk["text"], GRAY, NAVY, 30)
        d.text((290, 930), hk.get("footer", ""), font=font(22), fill=(120, 130, 150))
        return im, 1.0
    cur = None
    for l in lines:
        if l["s"] - 0.3 <= now: cur = l
    cur = cur or lines[0]; cid = cur["id"]; CURID[0] = cid
    if cid != "n0":
        wi = ease((now - hook_end) / 0.8); bx = -200 + 500 * wi; bw = (now - hook_end) < 0.85
        stick(d, bx, 815, now, "bia", "bia", 1.0, 1, walk=bw, label="" if bw else NAMES["bia"])
        if cid == lines[0]["id"] and not bw: bubble(d, 520, 470, 420, SPEC["first_bubble"], WHITE, NAVY, 40)
        c_start = FIRST_CAIO["s"] - 0.9
        if now >= c_start:
            wi = ease((now - c_start) / 0.9); cx = 1350 - 650 * wi; cw = (now - c_start) < 0.95
            stick(d, cx, 815, now, "caio", "caio", 1.0, -1, walk=cw, label="" if cw else NAMES["caio"])
        if cid == SPEC["stamp"]["id"]: stamp(im, SPEC["stamp"]["text"], 540, 760, ease((now - cur["s"]) / 0.25))
    else:
        base = cur["s"]
        if now < base + BANNER_END:
            d.rounded_rectangle([130, 470, 880, 690], radius=30, fill=WHITE, outline=RED, width=8); ff = font(50)
            for k, tx in enumerate(SPEC["banner"]):
                tw = d.textlength(tx, font=ff); d.text((505 - tw / 2, 505 + k * 80), tx, font=ff, fill=RED)
        for k, ((tx, _), off) in enumerate(zip(SPEC["steps"], STEP_OFF)):
            if ease((now - base - off) / 0.35) < 0.02: continue
            yy = 440 + k * 150
            d.rounded_rectangle([130, yy, 880, yy + 120], radius=28, fill=WHITE if k < 2 else GREEN, outline=NAVY, width=5)
            d.ellipse([150, yy + 20, 230, yy + 100], fill=ORANGE)
            fn = font(48); n = str(k + 1); tw = d.textlength(n, font=fn); d.text((190 - tw / 2, yy + 26), n, font=fn, fill=WHITE)
            d.text((250, yy + 38), tx, font=font(33), fill=WHITE if k == 2 else NAVY)
    z = 1.0
    if cid != "n0":
        prog = (now - cur["s"]) / max(0.1, cur["e"] - cur["s"]); z = 1.0 + 0.035 * max(0, min(1, prog))
        if cid in SPEC.get("zoom_ids", []): z += 0.05 * ease((now - cur["s"]) / 0.4)
    return im, z

def title_band(d):
    d.rounded_rectangle([130, 300, 880, 420], radius=30, fill=ORANGE)
    f = font(SPEC.get("title_size", 42)); tt = SPEC["title_banner"]; d.text((505 - d.textlength(tt, font=f) / 2, 335), tt, font=f, fill=WHITE)

def frame(now):
    im, z = scene(now)
    if z > 1.001:
        ox, oy = 540, 1000; x0 = ox - ox / z; y0 = oy - oy / z
        im = im.crop((int(x0), int(y0), int(x0 + W / z), int(y0 + H / z))).resize((W, H), Image.BICUBIC)
    d = ImageDraw.Draw(im); title_band(d); caption(d, now); return im

def thumbnail():
    t = L[SPEC["thumb_line_id"]]["s"] + 1.2
    im, _ = scene(t); d = ImageDraw.Draw(im); title_band(d); f = font(84)
    for k, tx in enumerate(SPEC["thumb_headline"]):
        tw = d.textlength(tx, font=f); x = 450 - tw / 2; y = 1060 + k * 115
        for ox, oy in ((-4, 0), (4, 0), (0, -4), (0, 4)): d.text((x + ox, y + oy), tx, font=f, fill=NAVY)
        d.text((x, y), tx, font=f, fill=(255, 240, 120) if k == 0 else (255, 90, 90))
    im.save(D + "miniatura.jpg", quality=92)

if __name__ == "__main__":
    n = int(TOTAL * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", D + "mudo.mp4"], stdin=subprocess.PIPE)
    for k in range(n): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
    args = ["ffmpeg", "-y", "-loglevel", "error", "-i", D + "mudo.mp4"]; fl = []
    for i, l in enumerate(lines):
        args += ["-i", f"{D}audio/{l['id']}.mp3"]; ms = int(l["s"] * 1000); fl.append(f"[{i+1}:a]adelay={ms}|{ms}[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(lines)))
    fl.append(f"{mix}amix=inputs={len(lines)}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    args += ["-filter_complex", ";".join(fl), "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", D + "video.mp4"]
    subprocess.run(args, check=True); thumbnail()
    print("ok", round(TOTAL, 1), "s")
