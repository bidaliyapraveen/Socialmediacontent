"""Build a 1080x1920 Instagram Reel from enhanced stay photos with Ken Burns motion and branded text."""
import os, asyncio, subprocess, math
import numpy as np, cv2
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FS = f"file://{HERE}/node_modules/@fontsource"
W, H, FPS, XF = 1080, 1920, 30, 0.45
import json, sys
CFG = json.load(open(sys.argv[1])) if len(sys.argv) > 1 else None
ENH = f"{HERE}/enh/photos_{CFG['slug']}_" if CFG else f"{HERE}/enh/photos_the-amelie-villa_"
OUT = f"{HERE}/reel/{CFG['slug']}" if CFG else f"{HERE}/reel"; os.makedirs(OUT, exist_ok=True)
MP4 = CFG["out"] if CFG else f"{OUT}/amelie-villa-reel.mp4"

# (image, seconds, motion, title, subtitle)
SCENES = [
    ("porch-mist",        3.0, "zoomin",  "POV:", "You wake up here"),
    ("terrace-mountains", 2.6, "panR",    "A huge terrace", "with mountains on every side"),
    ("living-room-view",  2.6, "panL",    "A living room", "that opens out to the hills"),
    ("bedroom",           2.6, "panR",    "Spacious bedrooms", "with attached bathrooms"),
    ("garden-swing",      2.6, "zoomout", "A garden porch", "made for slow chai mornings"),
    ("hills-sunset",      2.6, "panL",    "Sunsets over", "the Garhwal hills"),
    ("villa-night",       2.8, "zoomin",  "Quiet village nights", "under a sky full of stars"),
    ("END",               3.6, "none",    "", ""),
]
if CFG:
    SCENES = [tuple(x) for x in CFG["scenes"]] + [("END", 3.6, "none", "", "")]

FONTS = f"""
@font-face{{font-family:Corm;font-weight:600;src:url({FS}/cormorant-garamond/files/cormorant-garamond-latin-600-normal.woff2)}}
@font-face{{font-family:Corm;font-weight:500;font-style:italic;src:url({FS}/cormorant-garamond/files/cormorant-garamond-latin-500-italic.woff2)}}
@font-face{{font-family:Mont;font-weight:500;src:url({FS}/montserrat/files/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:600;src:url({FS}/montserrat/files/montserrat-latin-600-normal.woff2)}}
@font-face{{font-family:Bric;font-weight:800;src:url({FS}/bricolage-grotesque/files/bricolage-grotesque-latin-800-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:{W}px;height:{H}px;background:transparent;overflow:hidden}}
.mark{{width:58px;height:58px;border-radius:14px;background:#173a35;color:#e3a21a;font:800 38px/1 Bric;display:grid;place-items:center;box-shadow:0 0 0 2px rgba(227,162,26,.6)}}
.logo{{position:absolute;left:72px;top:130px;display:flex;align-items:center;gap:14px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.4)}}
.logo b{{font:600 32px/1 Corm;letter-spacing:.24em}}
"""

def scene_html(title, sub):
    big = title == "POV:"
    return f"""<html><head><style>{FONTS}
.shade{{position:absolute;left:0;right:0;bottom:0;height:1050px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(8,16,14,.72) 55%,rgba(8,16,14,.85))}}
.top{{position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,0))}}
.t{{position:absolute;left:80px;right:140px;top:1180px;color:#fff;text-shadow:0 3px 22px rgba(0,0,0,.45)}}
.t .a{{font:{'500 italic 64px' if big else '600 96px'}/1.02 Corm;{'color:#f4d9a0;' if big else ''}}}
.t .b{{font:{'600 104px/1 Corm' if big else '500 40px/1.3 Mont'};margin-top:{'6px' if big else '18px'};{'color:#fff' if big else 'color:rgba(255,255,255,.92)'}}}
.t .r{{width:120px;height:3px;background:#e3a21a;margin-top:30px}}
</style></head><body><div class="top"></div><div class="shade"></div>
<div class="logo"><div class="mark">N</div><b>NESTIQUE</b></div>
<div class="t"><div class="a">{title}</div><div class="b">{sub}</div><div class="r"></div></div></body></html>"""

END_HTML = f"""<html><head><style>{FONTS}
body{{background:radial-gradient(ellipse at 50% 35%,#24524b 0%,#173a35 55%,#0f2724 100%)}}
.c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#f6f1e7;text-align:center;padding-bottom:180px}}
.big{{width:150px;height:150px;border-radius:34px;background:#173a35;color:#e3a21a;font:800 104px/1 Bric;display:grid;place-items:center;box-shadow:0 0 0 4px rgba(227,162,26,.7),0 20px 50px rgba(0,0,0,.35)}}
.wm{{font:600 70px/1 Corm;letter-spacing:.24em;margin-top:40px;padding-left:.24em}}
.tg{{font:500 22px/1 Mont;letter-spacing:.42em;color:rgba(246,241,231,.7);margin-top:16px;padding-left:.42em}}
.ln{{width:90px;height:2px;background:#e3a21a;margin:56px 0 44px}}
.st{{font:600 76px/1.05 Corm}} .pl{{font:500 italic 42px/1.3 Corm;color:#f4d9a0;margin-top:12px}}
.btn{{margin-top:56px;background:#e3a21a;color:#173a35;font:600 38px/1 Mont;letter-spacing:.2em;padding:30px 74px;border-radius:999px}}
.web{{font:600 40px/1 Mont;margin-top:40px;letter-spacing:.03em}}
.ph{{font:500 32px/1.6 Mont;color:rgba(246,241,231,.85);margin-top:22px}}
.ig{{font:500 30px/1 Mont;color:rgba(246,241,231,.7);margin-top:18px}}
</style></head><body><div class="c"><div class="big">N</div><div class="wm">NESTIQUE</div><div class="tg">STAYS · UTTARAKHAND</div>
<div class="ln"></div><div class="st">__ST__</div><div class="pl">__PL__</div>
<div class="btn">BOOK NOW</div><div class="web">nestiquestay.com</div>
<div class="ph">📞 +91 96540 52393 · +91 98914 97419</div><div class="ig">@nestique_stay</div></div></body></html>"""

async def render_overlays():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": W, "height": H})
        for i, (img, dur, mot, t, s) in enumerate(SCENES):
            html = (END_HTML.replace("__ST__", CFG["end_title"] if CFG else "The Amelie Villa").replace("__PL__", CFG["end_line"] if CFG else "3BHK farm stay · Isoti, Pauri Garhwal")) if img == "END" else scene_html(t, s)
            f = f"{OUT}/ov{i}.html"; open(f, "w").write(html)
            await pg.goto("file://" + f); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(250)
            await pg.screenshot(path=f"{OUT}/ov{i}.png", omit_background=(img != "END"))
        await b.close()

def ease(x): return 0.5 - 0.5 * math.cos(math.pi * min(max(x, 0), 1))

def rect_for(img_shape, mot, u):
    ih, iw = img_shape[:2]
    # largest 9:16 crop
    if iw / ih > W / H: ch, cw = ih, ih * W / H
    else: cw, ch = iw, iw * H / W
    cx, cy = iw / 2, ih / 2
    if mot in ("panR", "panL"):
        span = (iw - cw) / 2 * 0.85
        k = (u * 2 - 1) * (1 if mot == "panR" else -1)
        cx = iw / 2 + k * span; z = 1.04
    elif mot == "zoomin": z = 1.0 + 0.13 * u
    elif mot == "zoomout": z = 1.13 - 0.13 * u
    else: z = 1.0
    cw2, ch2 = cw / z, ch / z
    return cx - cw2 / 2, cy - ch2 / 2, cw2, ch2

def frame_of(i, t, cache):
    img, dur, mot, _, _ = SCENES[i]
    ov = cache[f"ov{i}"]
    if img == "END":
        base = ov[..., :3].astype(np.float32)
        a_in = ease(t / 0.6)
        return base, a_in
    src = cache[img]
    u = ease(t / dur) * 0.85 + (t / dur) * 0.15
    x, y, cw, ch = rect_for(src.shape, mot, u)
    M = np.float32([[W / cw, 0, -x * W / cw], [0, H / ch, -y * H / ch]])
    fr = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    # overlay: shades always on; text fades/slides in from 0.25s
    a = ov[..., 3:4].astype(np.float32) / 255
    ta = ease((t - 0.25) / 0.55)
    shift = int(36 * (1 - ta))
    ovs = np.roll(ov, shift, axis=0); a_s = np.roll(a, shift, axis=0)
    # text alpha only below the top shade band & above: use full mask, scaled
    mix = a_s * ta
    sh = cache[f"sh{i}"]                       # shade-only layer (always visible)
    fr = fr * (1 - sh[..., 3:4] / 255) + sh[..., :3] * (sh[..., 3:4] / 255)
    fr = fr * (1 - mix) + ovs[..., :3].astype(np.float32) * mix
    return fr, 1.0

def main():
    asyncio.run(render_overlays())
    cache = {}
    for i, (img, *_ ) in enumerate(SCENES):
        ov = cv2.cvtColor(cv2.imread(f"{OUT}/ov{i}.png", cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA)
        cache[f"ov{i}"] = ov
        if img != "END":
            cache[img] = cv2.cvtColor(cv2.imread(ENH + img + ".jpg"), cv2.COLOR_BGR2RGB)
            # shade layer = overlay pixels that are pure dark gradient (low saturation, dark) -> approximate by rendering again w/o text
    # render shade-only layers
    async def shades():
        async with async_playwright() as p:
            b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
            pg = await b.new_page(viewport={"width": W, "height": H})
            html = scene_html("", "").replace('<div class="r"></div>', '')
            f = f"{OUT}/shade.html"; open(f, "w").write(html.replace('<div class="logo"><div class="mark">N</div><b>NESTIQUE</b></div>', ''))
            await pg.goto("file://" + f); await pg.wait_for_timeout(200)
            await pg.screenshot(path=f"{OUT}/shade.png", omit_background=True); await b.close()
    asyncio.run(shades())
    sh = cv2.cvtColor(cv2.imread(f"{OUT}/shade.png", cv2.IMREAD_UNCHANGED), cv2.COLOR_BGRA2RGBA).astype(np.float32)
    for i, (img, *_ ) in enumerate(SCENES):
        cache[f"sh{i}"] = sh
        if img != "END":   # text layer = full overlay minus shade: keep overlay, it already contains shade; avoid double-shading
            ov = cache[f"ov{i}"].astype(np.float32)
            # remove shade contribution from overlay alpha so text layer is text-only
            a, s = ov[..., 3] / 255, sh[..., 3] / 255
            text_a = np.clip((a - s) / np.maximum(1 - s, 1e-3), 0, 1)
            cache[f"ov{i}"] = np.dstack([ov[..., :3], text_a * 255]).astype(np.uint8)

    starts, t0 = [], 0.0
    for img, dur, *_ in SCENES: starts.append(t0); t0 += dur - XF
    total = starts[-1] + SCENES[-1][1]
    n = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", MP4 + ".silent.mp4"], stdin=subprocess.PIPE)
    for k in range(n):
        t = k / FPS
        act = [i for i, s in enumerate(starts) if s <= t < s + SCENES[i][1]]
        frames = []
        for i in act:
            fr, _ = frame_of(i, t - starts[i], cache)
            frames.append((i, fr))
        if len(frames) == 1: out = frames[0][1]
        else:
            (i1, f1), (i2, f2) = frames[0], frames[-1]
            w = ease((t - starts[i2]) / XF)
            out = f1 * (1 - w) + f2 * w
        out = np.clip(out, 0, 255).astype(np.uint8)
        ff.stdin.write(out.tobytes())
        if k in (int(1.5 * FPS), int(starts[3] * FPS + 40), n - 20):
            cv2.imwrite(f"{OUT}/check_{k}.jpg", cv2.cvtColor(out, cv2.COLOR_RGB2BGR))
    ff.stdin.close(); ff.wait()
    mus = CFG.get("music", [0, 76, 7]) if CFG else [0, 76, 7]
    subprocess.run(["python3", f"{HERE}/music.py", f"{OUT}/music.wav", str(total), *map(str, mus)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", MP4 + ".silent.mp4", "-i", f"{OUT}/music.wav", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", MP4], check=True)
    os.remove(MP4 + ".silent.mp4")
    print("frames", n, "seconds", round(total, 1), MP4)

main()
