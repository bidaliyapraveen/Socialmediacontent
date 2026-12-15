"""Third set of Nestique banners (14-19), styled after Praveen's hotel reference set (15 Dec 2026)."""
import asyncio, os
from playwright.async_api import async_playwright
import build as B

FS = B.FS
def ff(fam, pkg, w, style="normal"):
    return f"@font-face{{font-family:{fam};font-weight:{w};font-style:{style};src:url({FS}/{pkg}/files/{pkg}-latin-{w}-{style}.woff2)}}\n"
EXTRA = B.FONTS + ff("Dance", "dancing-script", 700) + ff("Play", "playfair-display", 400) + ff("Play", "playfair-display", 600) \
    + ff("Play", "playfair-display", 400, "italic") + ff("Bod", "bodoni-moda", 500)
RIVER, GOLD = B.RIVER, B.GOLD
ICON = dict(B.ICON)
ICON["wifi"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 9a15 15 0 0 1 20 0"/><circle cx="12" cy="19.5" r="1.1" fill="currentColor"/></svg>'
ICON["mount"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M2 20 9 8l4 6 3-4 6 10z"/><circle cx="17" cy="5" r="2"/></svg>'
ICON["door"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 21V5a1 1 0 0 1 1-1h14a1 1 0 0 1 1 1v16M2 21h20M12 4v17M8 9h.01M16 9h.01"/></svg>'
ICON["pan"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="10" cy="13" r="6"/><path d="M16 13h6M7 4c0 1 1 1 1 2s-1 1-1 2M11 3c0 1 1 1 1 2s-1 1-1 2"/></svg>'
ICON["heart"] = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg>'
ICON["chat"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 12a8.5 8.5 0 0 1-12.6 7.4L3 21l1.6-5.2A8.5 8.5 0 1 1 21 12z"/></svg>'
ICON["send"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M22 3 11 13M22 3l-7 18-4-8-8-4z"/></svg>'
ICON["save"] = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M6 2h12a1 1 0 0 1 1 1v19l-7-5-7 5V3a1 1 0 0 1 1-1z"/></svg>'

def page(css, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{EXTRA}{B.BASE}{css}</style></head><body><div class='post'>{body}</div></body></html>"

img = B.img
P = {}

# 14 — two-tone bold sans over the room (ref: "book the STAYCATION")
P["14-d2-laxman-jhula-book-your-staycation"] = page(f"""
.bg{{background-image:url({img('d2-laxman-jhula/bedroom')});background-position:50% 78%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(22,15,8,.82) 0%,rgba(22,15,8,.55) 24%,rgba(0,0,0,0) 42%,rgba(0,0,0,0) 72%,rgba(14,22,20,.9) 100%)}}
.h{{position:absolute;right:62px;top:170px;text-align:right;line-height:.86}}
.h .a{{font:700 104px/.86 Bric;color:#f6e7b0;letter-spacing:-.035em}}
.h .b{{font:800 132px/.9 Bric;color:#fff;letter-spacing:-.03em}}
.h .c{{font:500 25px/1.3 Mont;color:rgba(255,255,255,.92);margin-top:20px;letter-spacing:.06em}}
.foot{{position:absolute;left:0;right:0;bottom:44px;text-align:center}}
.foot .btn{{background:{GOLD};color:{RIVER};font-size:22px;padding:18px 48px;margin-bottom:26px}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="abs" style="left:60px;top:58px">{B.logo('light', size=.85)}</div>
<div class="h"><div class="a">book your</div><div class="b">STAYCATION</div>
<div class="c">D2 LAXMAN JHULA · 200 M FROM THE BRIDGE</div></div>
<div class="foot"><div class="btn">BOOK NOW</div>{B.contacts(size=23)}</div>""")

# 15 — warm moody photo, bold readable script on the right (ref: "Book a Room Now!")
P["15-tapovan-tranquil-book-a-calm-stay"] = page(f"""
.bg{{background-image:url({img('tapovan-tranquil/bedroom')});background-position:22% 50%;filter:saturate(1.05) brightness(.92)}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,0) 34%,rgba(28,16,7,.72) 58%,rgba(28,16,7,.9) 100%),linear-gradient(180deg,rgba(28,16,7,.35) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,0) 80%,rgba(28,16,7,.6) 100%)}}
.lg{{position:absolute;right:56px;top:60px}}
.h{{position:absolute;right:58px;top:330px;width:470px;text-align:center;color:#fff}}
.h .s{{font:700 112px/.98 Dance;transform:rotate(-5deg);text-shadow:0 4px 20px rgba(0,0,0,.35)}}
.h .t{{font:400 26px/1.45 Mont;margin-top:52px;color:rgba(255,255,255,.92)}}
.h .n{{font:600 19px/1 Mont;letter-spacing:.16em;white-space:nowrap;color:#f3d28c;margin-top:22px}}
.bk{{position:absolute;right:60px;bottom:64px;width:470px;text-align:center}}
.bk .btn{{background:#f3d28c;color:#2a1a0b;font-size:22px;padding:18px 46px;margin-bottom:24px}}
.bk .p{{font:600 27px/1.45 Mont;color:#fff}}
.bk .w{{font:500 23px/1 Mont;color:rgba(255,255,255,.85);margin-top:8px;letter-spacing:.04em}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="lg">{B.logo('light', size=.8)}</div>
<div class="h"><div class="s">Book a<br>calm stay<br>in Tapovan!</div>
<div class="t">Wake up to soft light, a private balcony and the hills of Tapovan.</div>
<div class="n">TAPOVAN TRANQUIL · RISHIKESH</div></div>
<div class="bk"><div class="btn">BOOK NOW</div><div class="p">+91 96540 52393<br>+91 98914 97419</div><div class="w">nestiquestay.com</div></div>""")

# 16 — serif questions + amenity icon row (ref: "A Day? A Week? A Month?")
P["16-doon-vista-a-day-a-week-a-month"] = page(f"""
.bg{{background-image:url({img('doon-vista-studio/bedroom-day')});background-position:40% 100%;background-size:auto 112%}}
.wash{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(250,244,232,.96) 0%,rgba(250,244,232,.9) 38%,rgba(250,244,232,.55) 50%,rgba(250,244,232,0) 60%)}}
.lg{{position:absolute;right:58px;top:58px}}
.ph{{position:absolute;left:66px;top:66px;color:#2b2118;font:600 21px/1.4 Mont}}
.ph b{{display:block;font:700 30px/1.25 Mont}}
.h{{position:absolute;left:66px;top:210px;color:#2b2118}}
.h .q{{font:400 104px/1.02 Play}}
.h .rule{{width:420px;height:1.5px;background:#2b2118;margin:28px 0 22px;position:relative}}
.h .rule:after{{content:"";position:absolute;left:200px;top:-5px;width:10px;height:10px;background:#2b2118;transform:rotate(45deg)}}
.h .t{{font:italic 400 34px/1.2 Play}}
.icons{{position:absolute;left:46px;right:46px;top:700px;display:flex;justify-content:space-between;padding:22px 10px;border-radius:22px;background:rgba(250,244,232,.88);backdrop-filter:blur(6px);color:#2b2118}}
.icons .it{{flex:1;text-align:center;font:500 20px/1.25 Mont;padding:0 6px}}
.icons .it+.it{{border-left:1.5px solid rgba(43,33,24,.3)}}
.icons svg{{width:46px;height:46px;display:block;margin:0 auto 10px;color:#8a6a2e}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:150px;background:{RIVER};display:flex;align-items:center;justify-content:center;gap:34px}}
.bar .btn{{background:{GOLD};color:{RIVER};font-size:21px;padding:17px 40px}}
.bar .c{{color:#fff;font:500 22px/1.55 Mont}}
.bar .c svg{{width:20px;height:20px;vertical-align:-3px;margin-right:8px}}
""", f"""<div class="bg"></div><div class="wash"></div>
<div class="lg">{B.logo('dark', size=.8)}</div>
<div class="h"><div class="q">A Day?<br>A Week?<br>A Month?</div><div class="rule"></div>
<div class="t">Doon Vista Studio has the perfect stay for you…</div></div>
<div class="icons"><div class="it">{ICON['mount']}Mountain<br>views</div><div class="it">{ICON['wifi']}Wi-Fi &amp;<br>workspace</div>
<div class="it">{ICON['door']}Private<br>balcony</div><div class="it">{ICON['pan']}Your own<br>kitchen</div></div>
<div class="bar"><div class="btn">BOOK NOW</div><div class="c">{ICON['phone']}+91 96540 52393 · +91 98914 97419<br>{ICON['globe']}nestiquestay.com · IT Park, Dehradun</div></div>""")

# 17 — white fade, big two-colour sans (ref: "Experience the ultimate in comfort and style")
P["17-doon-square-comfort-and-calm"] = page(f"""
.bg{{background-image:url({img('the-doon-square-suites/bedroom')});background-size:auto 100%;background-position:100% 0;background-repeat:no-repeat;left:300px}}
.fade{{position:absolute;inset:0;background:linear-gradient(90deg,#fff 0%,#fff 32%,rgba(255,255,255,.9) 40%,rgba(255,255,255,.35) 50%,rgba(255,255,255,0) 58%),linear-gradient(180deg,rgba(255,255,255,0) 78%,#fff 92%)}}
.h{{position:absolute;left:64px;top:290px;color:#2a2a2a}}
.h .a{{font:500 46px/1.15 Mont}}
.h .r{{width:110px;height:5px;background:#b9842f;margin:26px 0 24px}}
.h .b{{font:800 116px/.9 Bric;color:#b9842f;letter-spacing:-.04em}}
.h .c{{font:800 116px/.94 Bric;color:#2a2a2a;letter-spacing:-.04em}}
.h .d{{font:600 40px/1.2 Mont;margin-top:18px}} .h .d span{{color:#b9842f}}
.h .e{{font:500 19px/1.6 Mont;letter-spacing:.18em;color:#6b6b6b;margin-top:30px}}
.foot{{position:absolute;left:0;right:0;bottom:48px;display:flex;align-items:center;justify-content:center;gap:30px}}
.foot .btn{{background:{RIVER};color:#fff;font-size:21px;padding:17px 40px}}
""", f"""<div class="bg"></div><div class="fade"></div>
<div class="abs" style="left:64px;top:64px">{B.logo('dark', size=.9)}</div>
<div class="h"><div class="a">Experience<br>the ultimate in</div><div class="r"></div>
<div class="b">comfort</div><div class="c">&amp; calm</div><div class="d">in <span>Dehradun.</span></div>
<div class="e">THE DOON SQUARE SUITES<br>IT PARK, DEHRADUN</div></div>
<div class="foot"><div class="btn">BOOK NOW</div>{B.contacts(color=RIVER, sep='#c9d5cc', size=22)}</div>""")

# 18 — script + serif greeting over the room (ref: "Happy Weekend.")
P["18-spacious-hello-weekend"] = page(f"""
.bg{{background-image:url({img('the-spacious/living-room-bright')});background-position:50% 80%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,20,10,.86) 0%,rgba(30,20,10,.62) 30%,rgba(0,0,0,0) 46%,rgba(0,0,0,0) 64%,rgba(14,20,18,.82) 80%,rgba(14,20,18,.95) 100%)}}
.top{{position:absolute;left:0;right:0;top:56px}}
.h{{position:absolute;left:0;right:0;top:170px;text-align:center;color:#f7e48a}}
.h .s{{font:700 120px/1 Dance;transform:rotate(-6deg);margin:0 260px -36px 0}}
.h .b{{font:600 158px/1 Play;letter-spacing:-.01em}}
.h .t{{font:500 25px/1 Mont;color:#fff;letter-spacing:.2em;margin-top:18px}}
.foot{{position:absolute;left:0;right:0;bottom:44px;text-align:center}}
.foot .n{{font:italic 400 34px/1 Play;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.8);margin-bottom:22px}}
.foot .btn{{background:#f7e48a;color:#2a1d0c;font-size:22px;padding:18px 48px;margin-bottom:24px}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="top">{B.logo('light','center',.85)}</div>
<div class="h"><div class="s">Hello,</div><div class="b">Weekend.</div><div class="t">ROOM FOR THE WHOLE GANG</div></div>
<div class="foot"><div class="n">The Spacious · 2BHK, Rishikesh</div><div class="btn">BOOK NOW</div>{B.contacts(size=23)}</div>""")

# 19 — Instagram-card carousel (ref: "BOOK YOUR STAY" cards)
def card(photo, pos, loc, w, h, cls):
    return f'''<div class="card {cls}" style="width:{w}px">
<div class="ch"><div class="av">N</div><div><b>nestique_stay</b><i>{loc}</i></div></div>
<div class="cp" style="height:{h}px;background-image:url({img(photo)});background-position:{pos}"></div>
<div class="cf"><span class="hr">{ICON['heart']}</span>{ICON['chat']}{ICON['send']}<span style="flex:1"></span>{ICON['save']}</div></div>'''

P["19-pauri-villas-book-your-hill-stay"] = page(f"""
.bg{{background-image:url({img('the-amelie-villa/terrace-mountains')});filter:blur(14px) brightness(.55);transform:scale(1.08)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,24,21,.5) 0%,rgba(10,24,21,.1) 30%,rgba(10,24,21,.85) 78%,rgba(10,24,21,.97) 100%)}}
.lgb{{position:absolute;left:50%;top:0;transform:translateX(-50%);background:{RIVER};padding:34px 40px 30px;box-shadow:0 0 0 2px rgba(227,162,26,.4)}}
.card{{position:absolute;background:#fff;border-radius:26px;overflow:hidden;box-shadow:0 30px 60px rgba(0,0,0,.45)}}
.ch{{display:flex;align-items:center;gap:14px;padding:16px 20px;color:#111}}
.ch .av{{width:46px;height:46px;border-radius:50%;background:{RIVER};color:{GOLD};font:800 26px/46px Bric;text-align:center;flex:none}}
.ch b{{display:block;font:600 22px/1.1 Mont}} .ch i{{display:block;font:400 16px/1.2 Mont;font-style:normal;color:#666;margin-top:3px}}
.cp{{background-size:cover}}
.cf{{display:flex;align-items:center;gap:20px;padding:16px 22px;color:#111}}
.cf svg{{width:32px;height:32px}} .cf .hr{{color:#e0245e;display:flex}}
.side{{transform:scale(.86);opacity:.9}}
.c1{{left:-250px;top:300px}} .c1 .ch{{flex-direction:row-reverse;text-align:right}} .c3{{right:-250px;top:300px}} .c2{{left:240px;top:250px}}
.h{{position:absolute;left:0;right:0;top:1035px;text-align:center;color:#fff}}
.h .a{{font:600 72px/1 Corm;letter-spacing:.06em;color:#f3d28c}}
.h .r{{display:flex;align-items:center;justify-content:center;gap:16px;margin:14px 0 10px;color:#f3d28c}}
.h .r i{{width:120px;height:1.5px;background:currentColor}} .h .r svg{{width:22px}}
.h .b{{font:500 24px/1.3 Mont;letter-spacing:.14em}}
.foot{{position:absolute;left:0;right:0;bottom:44px;display:flex;align-items:center;justify-content:center;gap:28px}}
.foot .btn{{background:{GOLD};color:{RIVER};font-size:20px;padding:16px 36px}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="lgb">{B.logo('light','center',.8)}</div>
{card('the-prakashdeep-villa/terrace-view','50% 60%','The Prakashdeep Villa',600,600,'side c1')}
{card('the-prakashdeep-villa/clouds-valley','50% 50%','Satpuli, Pauri Garhwal',600,600,'side c3')}
{card('the-amelie-villa/terrace-mountains','62% 50%','The Amelie Villa · Isoti',600,560,'c2')}
<div class="h"><div class="a">BOOK YOUR HILL STAY</div><div class="r"><i></i>{ICON['spark']}<i></i></div>
<div class="b">3BHK VILLAS IN PAURI GARHWAL</div></div>
<div class="foot"><div class="btn">BOOK NOW</div>{B.contacts(size=21)}</div>""")


async def main(names=None):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in P.items():
            if names and name[:2] not in names: continue
            f = f"{B.OUT}/{name}.html"; open(f, "w").write(html)
            await pg.goto("file://" + f); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{B.OUT}/{name}.png")
        await b.close()

if __name__ == "__main__":
    import sys
    asyncio.run(main(sys.argv[1:] or None))
    from PIL import Image
    ims = [Image.open(f"{B.OUT}/{n}.png").convert("RGB") for n in P]
    for i in ims: i.thumbnail((540, 675))
    g = Image.new("RGB", (540 * 3, 675 * 2), "white")
    for k, i in enumerate(ims): g.paste(i, ((k % 3) * 540, (k // 3) * 675))
    g.save("/home/claude/work/sheet3.jpg", quality=88)
    print("ok")
