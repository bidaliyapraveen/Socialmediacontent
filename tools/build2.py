"""Second set of Nestique banners (09-12), styled after the user's 2nd reference set."""
import asyncio, os
from playwright.async_api import async_playwright
import build as B

FS = B.FS
EXTRA = B.FONTS + f"""
@font-face{{font-family:Bod;font-weight:400;src:url({FS}/bodoni-moda/files/bodoni-moda-latin-400-normal.woff2)}}
@font-face{{font-family:Bod;font-weight:500;src:url({FS}/bodoni-moda/files/bodoni-moda-latin-500-normal.woff2)}}
@font-face{{font-family:Bod;font-weight:500;font-style:italic;src:url({FS}/bodoni-moda/files/bodoni-moda-latin-500-italic.woff2)}}
@font-face{{font-family:Bod;font-weight:400;font-style:italic;src:url({FS}/bodoni-moda/files/bodoni-moda-latin-400-italic.woff2)}}
@font-face{{font-family:Vibes;src:url({FS}/great-vibes/files/great-vibes-latin-400-normal.woff2)}}
"""
RIVER, GOLD = B.RIVER, B.GOLD
ICON = B.ICON
ICON["wifi"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 9a15 15 0 0 1 20 0"/><circle cx="12" cy="19.5" r="1.2" fill="currentColor"/></svg>'
ICON["sun"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>'

WAVES = """<svg class="waves" viewBox="0 0 200 200" preserveAspectRatio="none" width="100%" height="100%"><defs><pattern id="w" width="40" height="16" patternUnits="userSpaceOnUse">
<path d="M0 8 Q10 0 20 8 T40 8" fill="none" stroke="rgba(255,255,255,.07)" stroke-width="1.2"/></pattern></defs><rect width="200" height="200" fill="url(#w)"/></svg>"""

def page(css, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{EXTRA}{B.BASE}{css}</style></head><body><div class='post'>{body}</div></body></html>"

GLASS_CSS = """
.glass{position:absolute;left:60px;right:60px;display:flex;align-items:center;gap:30px;padding:30px 36px;border-radius:26px;
  background:rgba(20,40,36,.42);backdrop-filter:blur(14px);border:1.5px solid rgba(255,255,255,.28);color:#fff}
.glass .it{flex:1;display:flex;align-items:center;gap:18px;font:500 25px/1.32 Mont}
.glass svg{width:46px;height:46px;flex:none}
.glass .sep{width:1.5px;align-self:stretch;background:rgba(255,255,255,.3)}
.cta{position:absolute;left:0;right:0;bottom:40px;display:flex;align-items:center;justify-content:center;gap:26px}
.cta .btn{background:#e3a21a;color:#173a35;padding:18px 40px;font-size:22px}
"""

def cta(color="#fff"):
    return f'<div class="cta"><div class="btn">BOOK NOW</div>{B.contacts(color=color, size=22)}</div>'

P = {}

# 09 — tall green panel with script + big serif (ref: "Suite Room")
P["09-doon-square-studio-suite"] = page(GLASS_CSS + f"""
.bg{{background-image:url({B.img('the-doon-square-suites/bedroom')});background-position:62% 50%}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 55%,rgba(8,18,16,.55) 78%,rgba(8,18,16,.9) 100%)}}
.panel{{position:absolute;left:430px;top:0;width:560px;height:720px;background:linear-gradient(180deg,#1d4740,{RIVER});box-shadow:0 30px 60px rgba(0,0,0,.35);overflow:hidden}}
.panel .waves{{position:absolute;inset:0}}
.scr{{position:absolute;left:430px;width:560px;top:118px;text-align:center;font:54px/1 Vibes;color:#fff;transform:rotate(-4deg);white-space:nowrap}}
.big{{position:absolute;right:52px;top:232px;text-align:right;color:#fff;font:400 168px/.9 Bod;letter-spacing:-.01em;text-shadow:0 8px 30px rgba(0,0,0,.25)}}
.big i{{font-style:italic;font-weight:400}}
.glass{{bottom:150px}}
""", f"""<div class="bg"></div><div class="dim"></div><div class="panel">{WAVES}</div>
<div class="abs" style="left:56px;top:56px">{B.logo('light', size=0.9)}</div>
<div class="scr">The Doon Square Suites</div>
<div class="big">STUDIO<br>SUITE</div>
<div class="glass"><div class="it">{ICON['wifi']}<span>High-speed Wi-Fi &amp;<br>a dedicated workspace</span></div><div class="sep"></div>
<div class="it">{ICON['pin']}<span>Doon Square, IT Park,<br>Dehradun</span></div></div>{cta()}""")

# 10 — centred green panel, mixed-case display serif (ref: "Royal Suite")
P["10-ganga-serenity-display"] = page(GLASS_CSS + f"""
.bg{{background-image:url({B.img('the-ganga-serenity/bedroom')});background-position:50% 62%;background-size:auto 118%}}
.dim{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 58%,rgba(8,18,16,.55) 80%,rgba(8,18,16,.9) 100%)}}
.panel{{position:absolute;left:190px;top:170px;width:700px;height:640px;background:linear-gradient(180deg,#1d4740,{RIVER});box-shadow:0 30px 70px rgba(0,0,0,.4);overflow:hidden}}
.panel .waves{{position:absolute;inset:0}}
.scr{{position:absolute;left:0;right:0;top:240px;text-align:center;font:58px/1 Vibes;color:#fff;transform:rotate(-3deg)}}
.big{{position:absolute;left:0;right:0;top:316px;text-align:center;font:500 196px/.86 Bod;letter-spacing:-.02em;
  background:linear-gradient(180deg,#ffffff 0%,#ffffff 55%,#d8dcd8 100%);-webkit-background-clip:text;color:transparent}}
.big .s2{{font-size:170px}}
.glass{{bottom:150px}}
""", f"""<div class="bg"></div><div class="dim"></div><div class="panel">{WAVES}</div>
<div class="abs" style="left:0;right:0;top:46px">{B.logo('dark','center',0.85)}</div>
<div class="scr">The Ganga Serenity</div>
<div class="big">Ganga<br><span class="s2">Serenity</span></div>
<div class="glass"><div class="it">{ICON['sun']}<span>Beautiful views right<br>from the balcony</span></div><div class="sep"></div>
<div class="it">{ICON['pin']}<span>85 The Ganges,<br>Rishikesh</span></div></div>{cta()}""")

# 11 — curtain reveal (ref: "Unveiling spaces")
folds = ""
for k, x in enumerate([60, 170, 280, 380, 470, 610, 700, 800, 910, 1020]):
    ybot = 1080 - abs(540 - x) * 0.25
    folds += f'<path d="M540 470 Q {(540 + x) / 2} {ybot - 260} {x} {ybot + 140}" stroke="rgba(120,110,95,{0.10 + 0.05 * (k % 3)})" stroke-width="{18 + 10 * (k % 2)}" fill="none" filter="url(#bl)"/>'
    folds += f'<path d="M540 470 Q {(540 + x) / 2 + 14} {ybot - 250} {x + 26} {ybot + 140}" stroke="rgba(255,255,255,.55)" stroke-width="8" fill="none" filter="url(#bl)"/>'
for k, x in enumerate([90, 300, 780, 990]):   # top vertical folds
    folds += f'<path d="M{x} 0 L {x + (540 - x) * 0.15} 420" stroke="rgba(120,110,95,.08)" stroke-width="30" fill="none" filter="url(#bl)"/>'
P["11-spacious-unveiling-the-hills"] = page(GLASS_CSS + f"""
.bg{{background-image:url({B.img('the-spacious/balcony-sunrise')});background-position:50% 0;background-size:1500px auto}}
.cur{{position:absolute;inset:0}}
.t{{position:absolute;top:300px;color:#1f2321}} .t .a{{font:300 50px/1 Mont;color:#555a56}} .t .b{{font:700 70px/1.05 Mont;letter-spacing:.01em}}
.tl{{left:80px}} .tr{{right:80px;text-align:right}}
.glass{{bottom:150px;background:rgba(15,30,27,.5)}}
.dimb{{position:absolute;left:0;right:0;bottom:0;height:360px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(8,18,16,.85))}}
.thread{{position:absolute;left:539px;top:0;width:2px;height:470px;background:linear-gradient(180deg,rgba(60,55,50,.3),rgba(60,55,50,.85))}}
.knot{{position:absolute;left:526px;top:452px;width:28px;height:28px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#f3d48c,#b8862f);box-shadow:0 4px 10px rgba(0,0,0,.3)}}
""", f"""<div class="bg"></div>
<svg class="cur" viewBox="0 0 1080 1350"><defs>
<linearGradient id="fab" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6f3ee"/><stop offset=".7" stop-color="#efeae2"/><stop offset="1" stop-color="#e4ddd2"/></linearGradient>
<filter id="bl"><feGaussianBlur stdDeviation="9"/></filter><filter id="sh"><feDropShadow dx="0" dy="18" stdDeviation="18" flood-opacity=".35"/></filter>
<clipPath id="cp"><path d="M0 0 H1080 V1060 C 950 1010 700 760 540 470 C 380 760 130 1010 0 1060 Z"/></clipPath></defs>
<path d="M0 0 H1080 V1060 C 950 1010 700 760 540 470 C 380 760 130 1010 0 1060 Z" fill="url(#fab)" filter="url(#sh)"/>
<g clip-path="url(#cp)">{folds}</g>
<path d="M0 1060 C 130 1010 380 760 540 470 C 700 760 950 1010 1080 1060" stroke="rgba(150,140,125,.45)" stroke-width="4" fill="none"/></svg>
<div class="dimb"></div><div class="thread"></div><div class="knot"></div>
<div class="abs" style="right:60px;top:56px">{B.logo('dark', size=0.85)}</div>
<div class="t tl"><div class="a">Unveiling</div><div class="b">MOUNTAIN<br>VIEWS</div></div>
<div class="t tr"><div class="a">Discovering</div><div class="b">YOUR<br>ESCAPE</div></div>
<div class="glass"><div class="it">{ICON['home']}<span>The Spacious · 2BHK with<br>mountain views from the balcony</span></div><div class="sep"></div>
<div class="it">{ICON['pin']}<span>Close to the Ganga,<br>Rishikesh</span></div></div>{cta()}""")

# 12 — editorial promo (ref: "Opening promotion")
P["12-winter-escapes"] = page(f"""
.post{{background:#f4ecdc}}
.photo{{position:absolute;left:0;right:0;top:470px;bottom:0;background:url({B.img('the-spacious/bedroom-mountain-view')}) 50% 55%/cover;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 120px)}}
.dim{{position:absolute;left:0;right:0;bottom:0;height:520px;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(10,16,14,.7) 45%,rgba(10,16,14,.92))}}
.sw{{position:absolute;inset:0}}
.h{{position:absolute;left:0;right:0;top:150px;text-align:center;color:#2d3a3d}}
.h .l1{{font:400 132px/1 Bod;letter-spacing:.02em}} .h .l1 .cap{{font:italic 400 200px/0 Bod;vertical-align:-0.12em;margin-right:-6px;color:#22312f}}
.h .l2{{font:400 112px/1 Bod;letter-spacing:.06em;margin-top:18px}}
.h .l3{{font:52px/1.2 Vibes;color:#3c4a4c;margin-top:14px}} .h .l3 b{{font:italic 500 64px/1 Bod;color:#22312f}}
.bl{{position:absolute;left:52px;bottom:118px;color:#fff;font:500 21px/1.65 Mont}} .bl li{{margin-left:20px}}
.br{{position:absolute;right:52px;bottom:118px;color:#fff;text-align:right;font:500 21px/1.6 Mont}} .br b{{font-weight:600}}
.cta2{{position:absolute;left:0;right:0;bottom:36px;text-align:center}}
.cta2 .btn{{background:{GOLD};color:{RIVER};font-size:22px;padding:18px 48px}}
""", f"""<div class="photo"></div><div class="dim"></div>
<svg class="sw" viewBox="0 0 1080 1350" fill="none">
<path d="M760 0 C 840 60 900 40 1080 150" stroke="#c9a45c" stroke-width="2.5"/><path d="M800 0 C 880 70 950 70 1080 190" stroke="#c9a45c" stroke-width="1.5"/>
<path d="M0 330 C 80 380 70 520 20 640" stroke="#c9a45c" stroke-width="2.5"/><path d="M0 380 C 60 440 50 560 0 640" stroke="#c9a45c" stroke-width="1.5"/></svg>
<div class="abs" style="left:0;right:0;top:44px">{B.logo('dark','center',0.85)}</div>
<div class="h"><div class="l1"><span class="cap">W</span>INTER</div><div class="l2">ESCAPES</div>
<div class="l3">Warm, cozy stays in the hills of <b>Uttarakhand</b></div></div>
<ul class="bl"><li>Stays in Rishikesh, Dehradun &amp; Pauri Garhwal</li><li>Geyser hot water in every stay</li><li>Book direct at nestiquestay.com</li></ul>
<div class="br"><b>Booking information:</b><br>T: +91 96540 52393<br>T: +91 98914 97419<br>E: thenestiquerishikesh@gmail.com</div>
<div class="cta2"><div class="btn">BOOK NOW</div></div>""")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            f = f"{B.OUT}/{name}.html"; open(f, "w").write(html)
            await pg.goto("file://" + f); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{B.OUT}/{name}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
    from PIL import Image
    ims = [Image.open(f"{B.OUT}/{n}.png").convert("RGB") for n in P]
    for i in ims: i.thumbnail((540, 675))
    g = Image.new("RGB", (540 * 4, 675), "white")
    for k, i in enumerate(ims): g.paste(i, (k * 540, 0))
    g.save(f"{B.HERE}/sheet2.jpg", quality=88)
    print("ok")
