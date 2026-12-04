"""Build Nestique Instagram post designs (1080x1350) as HTML, render to PNG with Chrome."""
import os, asyncio
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FS = f"file://{HERE}/node_modules/@fontsource"
IMG = "file:///home/claude/design/enh/photos_"
OUT = f"{HERE}/out"
os.makedirs(OUT, exist_ok=True)

def img(path):  # 'stay/name' -> file url
    return IMG + path.replace('/', '_') + '.jpg'

FONTS = ""
for fam, pkg, wts, ital in [("Corm", "cormorant-garamond", [400, 500, 600, 700], True),
                            ("Mont", "montserrat", [300, 400, 500, 600, 700], False),
                            ("Bric", "bricolage-grotesque", [400, 600, 700, 800], False)]:
    for w in wts:
        FONTS += f"@font-face{{font-family:{fam};font-weight:{w};font-style:normal;src:url({FS}/{pkg}/files/{pkg}-latin-{w}-normal.woff2)}}\n"
        if ital:
            FONTS += f"@font-face{{font-family:{fam};font-weight:{w};font-style:italic;src:url({FS}/{pkg}/files/{pkg}-latin-{w}-italic.woff2)}}\n"
FONTS += f"@font-face{{font-family:Pinyon;src:url({FS}/pinyon-script/files/pinyon-script-latin-400-normal.woff2)}}\n"

RIVER, JADE, GOLD, CREAM, MIST = "#173a35", "#3e7a6b", "#e3a21a", "#f6f1e7", "#edf0ea"
PHONES = "+91 96540 52393 &nbsp;|&nbsp; +91 98914 97419"
SITE = "nestiquestay.com"

ICON = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/></svg>',
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 "cup": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M17 8h1a4 4 0 0 1 0 8h-1M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4V8zM6 1v3M10 1v3M14 1v3"/></svg>',
 "fire": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M12 22c4 0 7-2.7 7-7 0-4-3-6.5-4-10-1.5 2-2 3.5-2 5-1.5-1-2.5-3-2.5-5C7 7 5 10.5 5 15c0 4.3 3 7 7 7z"/><path d="M12 22c-1.7 0-3-1.3-3-3 0-2 1.5-3 3-5 1.5 2 3 3 3 5 0 1.7-1.3 3-3 3z"/></svg>',
 "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M3 10.5 12 3l9 7.5V21h-6v-6H9v6H3z"/></svg>',
 "spark": '<svg viewBox="0 0 40 40"><path d="M20 0C21 13 27 19 40 20 27 21 21 27 20 40 19 27 13 21 0 20 13 19 19 13 20 0z" fill="currentColor"/></svg>',
}

def logo(theme="dark", align="left", size=1.0):
    fg = RIVER if theme == "dark" else "#fff"
    sub = "#5f6f68" if theme == "dark" else "rgba(255,255,255,.8)"
    return f'''<div class="logo" style="--s:{size};justify-content:{'center' if align=='center' else 'flex-start'}">
      <div class="mark">N</div>
      <div class="wm"><b style="color:{fg}">NESTIQUE</b><i style="color:{sub}">STAYS · UTTARAKHAND</i></div></div>'''

def contacts(color="#fff", sep="rgba(255,255,255,.35)", size=25):
    return f'''<div class="contacts" style="color:{color};font-size:{size}px">
      <span>{ICON['phone']}{PHONES}</span><span class="dot" style="background:{sep}"></span>
      <span>{ICON['globe']}{SITE}</span></div>'''

BASE = FONTS + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1350px;overflow:hidden}}
.post{{position:relative;width:1080px;height:1350px;overflow:hidden;font-family:Mont;color:#fff}}
.bg{{position:absolute;inset:0;background-size:cover;background-position:center}}
.abs{{position:absolute}}
.logo{{display:flex;align-items:center;gap:calc(16px*var(--s))}}
.logo .mark{{width:calc(64px*var(--s));height:calc(64px*var(--s));border-radius:calc(15px*var(--s));background:{RIVER};color:{GOLD};
  font:800 calc(42px*var(--s))/1 Bric;display:grid;place-items:center;box-shadow:0 0 0 calc(2px*var(--s)) rgba(227,162,26,.55)}}
.logo .wm{{display:flex;flex-direction:column;gap:calc(5px*var(--s))}}
.logo .wm b{{font:600 calc(34px*var(--s))/1 Corm;letter-spacing:.24em}}
.logo .wm i{{font:500 calc(11.5px*var(--s))/1 Mont;font-style:normal;letter-spacing:.32em}}
.contacts{{display:flex;align-items:center;justify-content:center;gap:22px;font-weight:500;letter-spacing:.02em;white-space:nowrap}}
.contacts span{{display:flex;align-items:center;gap:10px}}
.contacts svg{{width:1.1em;height:1.1em;flex:none}}
.contacts .dot{{width:6px;height:6px;border-radius:50%;padding:0}}
.btn{{display:inline-block;font:600 26px/1 Mont;letter-spacing:.22em;padding:22px 52px;border-radius:999px}}
"""

def page(css, body):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{BASE}{css}</style></head><body><div class='post'>{body}</div></body></html>"

POSTS = {}

# 1 — minimal light, headline on the wall (ref: "A pause from the ordinary")
POSTS["01-amelie-slower-kind-of-beautiful"] = page(f"""
.bg{{background-image:url({img('the-amelie-villa/bedroom-2')});background-position:58% 100%;background-size:auto 112%}}
.wash{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(250,247,240,.97) 0%,rgba(250,247,240,.9) 34%,rgba(250,247,240,.25) 52%,rgba(0,0,0,0) 62%,rgba(0,0,0,0) 80%,rgba(12,30,27,.78) 100%)}}
.top{{position:absolute;top:70px;left:0;right:0;text-align:center;color:{RIVER}}}
.k1{{font:500 30px/1 Mont;letter-spacing:.2em;margin-top:58px;color:#4b4036}}
.k2{{font:600 150px/1 Corm;color:#8b6a3e;margin:10px 0 4px;letter-spacing:.01em}}
.k3{{font:400 30px/1 Mont;letter-spacing:.42em;color:#4b4036}}
.btn{{margin-top:44px;border:2px solid #4b4036;color:#4b4036;font-size:22px;padding:18px 46px}}
.foot{{position:absolute;bottom:48px;left:0;right:0;text-align:center}}
.foot .stay{{font:italic 500 34px/1 Corm;letter-spacing:.04em;margin-bottom:20px}}
""", f"""<div class="bg"></div><div class="wash"></div>
<div class="top">{logo('dark','center',0.95)}
 <div class="k1">LIFE IN THE HILLS IS</div><div class="k2">A SLOWER</div><div class="k3">KIND OF BEAUTIFUL</div>
 <div class="btn">BOOK NOW</div></div>
<div class="foot"><div class="stay">The Amelie Villa &nbsp;·&nbsp; Isoti, Pauri Garhwal</div>{contacts(size=24)}</div>""")

# 2 — script + sans over full photo, sparkle & arcs (ref: "Let elegance define your home")
POSTS["02-cozy-tapovan-find-your-cozy-corner"] = page(f"""
.bg{{background-image:url({img('cozy-tapovan/living-nook')});background-position:50% 60%}}
.shade{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(15,25,22,.62) 0%,rgba(15,25,22,.25) 48%,rgba(0,0,0,0) 70%),linear-gradient(180deg,rgba(10,20,18,.45) 0%,rgba(0,0,0,0) 18%,rgba(0,0,0,0) 72%,rgba(10,20,18,.85) 100%)}}
.arcs{{position:absolute;inset:0}}
.h{{position:absolute;left:78px;top:430px;text-shadow:0 2px 24px rgba(0,0,0,.35)}}
.h .a{{font:400 52px/1 Mont;letter-spacing:.01em}}
.h .s{{font:140px/1 Pinyon;color:#f4d9a0;margin:6px 0 -6px -6px}}
.h .b{{font:600 78px/1.02 Mont;letter-spacing:-.01em}}
.h .c{{font:400 24px/1.5 Mont;color:rgba(255,255,255,.88);margin-top:26px;max-width:470px}}
.btn{{margin-top:34px;background:{GOLD};color:{RIVER}}}
.sp{{position:absolute;color:#fff}}
.foot{{position:absolute;bottom:42px;left:0;right:0}}
""", f"""<div class="bg"></div><div class="shade"></div>
<svg class="arcs" viewBox="0 0 1080 1350"><path d="M-40 360 C 300 120, 720 110, 1120 300" stroke="rgba(255,255,255,.55)" stroke-width="2" fill="none"/>
<path d="M-60 1180 C 380 1300, 760 1010, 1140 1150" stroke="rgba(255,255,255,.4)" stroke-width="2" fill="none"/></svg>
<div class="sp" style="left:560px;top:150px;width:64px">{ICON['spark']}</div>
<div class="sp" style="left:940px;top:1040px;width:40px;opacity:.85">{ICON['spark']}</div>
<div class="abs" style="left:64px;top:60px">{logo('light')}</div>
<div class="h"><div class="a">Find Your</div><div class="s">Cozy</div><div class="b">Corner in<br>Tapovan</div>
<div class="c">A plant-filled 1BHK with a canopy reading nook, steps from Rishikesh's cafés &amp; yoga schools.</div>
<div class="btn">BOOK NOW</div></div>
<div class="foot">{contacts(size=24)}</div>""")

# 3 — dark luxe with three feature columns (ref: "Stay peaceful")
POSTS["03-prakashdeep-come-home-to-the-hills"] = page(f"""
.bg{{background-image:url({img('the-prakashdeep-villa/entrance-night')});background-position:50% 40%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,14,12,.92) 0%,rgba(8,14,12,.78) 30%,rgba(8,14,12,.15) 50%,rgba(8,14,12,.55) 70%,rgba(8,14,12,.95) 100%)}}
.h{{position:absolute;left:72px;top:200px}}
.h .a{{font:600 112px/.95 Corm;letter-spacing:.01em}}
.h .b{{font:600 112px/.95 Corm;color:{GOLD};letter-spacing:.01em}}
.h .c{{font:italic 400 34px/1.35 Corm;color:rgba(255,255,255,.9);margin-top:22px;max-width:560px}}
.curve{{position:absolute;left:40px;top:150px;width:700px;height:460px;border:1.5px solid rgba(227,162,26,.55);border-radius:0 0 340px 0;border-left:none;border-top:none}}
.feat{{position:absolute;left:60px;right:60px;bottom:190px;display:grid;grid-template-columns:1fr 1fr 1fr}}
.feat>div{{text-align:center;padding:0 18px;border-left:1.5px solid rgba(227,162,26,.6)}}
.feat>div:first-child{{border-left:none}}
.feat svg{{width:58px;height:58px;color:{GOLD};margin-bottom:14px}}
.feat b{{display:block;font:600 34px/1.1 Corm;letter-spacing:.02em}}
.feat i{{display:block;font:400 19px/1.4 Mont;font-style:normal;color:rgba(255,255,255,.75);margin-top:8px}}
.foot{{position:absolute;left:0;right:0;bottom:46px;display:flex;flex-direction:column;align-items:center;gap:24px}}
.btn{{background:{GOLD};color:{RIVER};padding:20px 56px;font-size:24px}}
""", f"""<div class="bg"></div><div class="shade"></div><div class="curve"></div>
<div class="abs" style="right:64px;top:60px">{logo('light')}</div>
<div class="h"><div class="a">COME HOME</div><div class="b">TO THE HILLS</div>
<div class="c">The Prakashdeep Villa — a peaceful 3BHK near Satpuli, Pauri Garhwal.</div></div>
<div class="feat">
 <div>{ICON['cup']}<b>Breakfast Included</b><i>Start every hill morning right.</i></div>
 <div>{ICON['fire']}<b>Fire-Pit Evenings</b><i>Stories under a sky full of stars.</i></div>
 <div>{ICON['home']}<b>Room for Family</b><i>Three bedrooms, one big welcome.</i></div></div>
<div class="foot"><div class="btn">BOOK NOW</div>{contacts(size=23)}</div>""")

# 4 — door-hanger card (ref: Hôtel de la Paix)
POSTS["04-doon-vista-do-not-disturb"] = page(f"""
.bg{{background-image:url({img('doon-vista-studio/bedroom-mountain-view')});background-position:30% 50%;filter:saturate(1.02)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.42) 0%,rgba(0,0,0,.08) 22%,rgba(0,0,0,.08) 78%,rgba(0,0,0,.6) 100%)}}
.eyebrow{{position:absolute;top:70px;left:0;right:0;text-align:center;font:500 30px/1 Corm;letter-spacing:.32em}}
.card{{position:absolute;left:300px;top:170px;width:480px;height:930px;background:{CREAM};border-radius:240px 240px 40px 40px;
  box-shadow:0 40px 90px rgba(0,0,0,.4);color:{RIVER};text-align:center;padding:330px 46px 0}}
.hole{{position:absolute;left:150px;top:70px;width:180px;height:180px;border-radius:50%;background:url({img('doon-vista-studio/bedroom-mountain-view')});
  background-size:1080px 1350px;background-position:-450px -240px;box-shadow:inset 0 6px 18px rgba(0,0,0,.35)}}
.knob{{position:absolute;left:474px;top:264px;width:132px;height:132px;border-radius:50%;
  background:radial-gradient(circle at 38% 32%,#f1d9a4,#b98a3f 45%,#6d4b1c 100%);box-shadow:0 14px 28px rgba(0,0,0,.45)}}
.lever{{position:absolute;left:540px;top:304px;width:440px;height:52px;border-radius:26px;
  background:linear-gradient(180deg,#f0d49a 0%,#c3954b 40%,#7a5521 100%);box-shadow:0 18px 30px rgba(0,0,0,.4)}}
.card .m{{display:flex;justify-content:center;margin-bottom:22px}}
.card h1{{font:600 74px/.98 Corm;letter-spacing:.06em}}
.card .it{{font:italic 500 32px/1.25 Corm;color:#8b6a3e;margin:16px 0 22px}}
.card p{{font:400 19px/1.55 Mont;color:#33423e}}
.card .bk{{font:700 25px/1 Mont;letter-spacing:.2em;margin:34px 0 24px}}
.card .pill{{display:inline-block;background:{MIST};border:1px solid #cbd6cf;border-radius:999px;padding:16px 30px;font:500 19px/1.3 Mont}}
.foot{{position:absolute;bottom:44px;left:0;right:0}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="eyebrow">EXPERIENCE NESTIQUE</div>
<div class="card"><div class="hole"></div>
 <div class="m">{logo('dark','center',0.8)}</div>
 <h1>DO NOT<br>DISTURB</h1><div class="it">Mountain views in progress.</div>
 <p>A stylish studio with a private balcony and mountain views, a minute's walk from IT Park.</p>
 <div class="bk">BOOK NOW</div><div class="pill">Doon Vista Studio<br>Dehradun, Uttarakhand</div></div>
<div class="lever"></div><div class="knob"></div>
<div class="foot">{contacts(size=24)}</div>""")

# 5 — glowing arched panels collage (ref: Rockooty)
panels = [("the-spacious/bedroom-towels", "Rishikesh", "50% 50%"), ("cozy-tapovan/balcony-night", "Rishikesh", "50% 60%"),
          ("the-amelie-villa/porch-mist", "Pauri Garhwal", "40% 50%"), ("doon-vista-studio/balcony-evening", "Dehradun", "50% 55%"),
          ("the-prakashdeep-villa/porch-night", "Pauri Garhwal", "50% 45%")]
pan = ""
for i, (p, lbl, pos) in enumerate(panels):
    pan += f'<div class="pn p{i}"><div class="ph" style="background-image:url({img(p)});background-position:{pos}"></div><span>{lbl}</span></div>'
POSTS["05-collection-pack-your-bags"] = page(f"""
.post{{background:radial-gradient(ellipse at 50% 62%,#fffaf0 0%,#f3eadb 45%,#e4d6bf 100%);color:{RIVER}}}
.top{{position:absolute;top:64px;left:0;right:0;text-align:center}}
.h1{{font:600 92px/1 Corm;margin-top:40px;color:#2c2a26}}
.h2{{font:italic 600 76px/1.05 Corm;color:#b07b16}}
.rule{{display:flex;align-items:center;justify-content:center;gap:16px;margin:22px 0 0;color:#8b6a3e}}
.rule i{{width:120px;height:1px;background:#b79a6e}}
.sub{{font:400 23px/1.4 Mont;color:#4b4036;margin-top:14px}}
.row{{position:absolute;top:560px;left:0;right:0;height:560px;perspective:1400px}}
.pn{{position:absolute;top:40px;width:178px;height:430px;border-radius:24px;padding:6px;
  background:linear-gradient(160deg,#f3d48c,#b8862f);box-shadow:0 0 50px rgba(227,162,26,.45),0 24px 40px rgba(60,40,10,.3)}}
.pn .ph{{width:100%;height:100%;border-radius:19px;background-size:cover}}
.pn span{{position:absolute;bottom:-46px;left:0;right:0;text-align:center;font:600 17px/1 Mont;letter-spacing:.16em;text-transform:uppercase;color:#6b5332}}
.p0{{left:52px;transform:rotateY(32deg)}} .p1{{left:248px;transform:rotateY(18deg);top:14px;height:470px}}
.p2{{left:440px;width:200px;top:0;height:500px}} .p3{{left:654px;transform:rotateY(-18deg);top:14px;height:470px}}
.p4{{left:850px;transform:rotateY(-32deg)}}
.foot{{position:absolute;bottom:46px;left:0;right:0;display:flex;flex-direction:column;align-items:center;gap:22px}}
.btn{{background:{RIVER};color:{GOLD};padding:20px 58px;font-size:24px}}
""", f"""<div class="top">{logo('dark','center',0.95)}
<div class="h1">Pack Your Bags.</div><div class="h2">We'll Keep the Hills Ready.</div>
<div class="rule"><i></i>✦<i></i></div>
<div class="sub">Handpicked stays across Rishikesh, Dehradun &amp; Pauri Garhwal.</div></div>
<div class="row">{pan}</div>
<div class="foot"><div class="btn">BOOK NOW</div>{contacts(color=RIVER, sep='#b79a6e', size=23)}</div>""")

# 6 — story-style bold hashtag (ref: "#Feels like home")
POSTS["06-cozy-tapovan-evenings-like-these"] = page(f"""
.bg{{background-image:url({img('cozy-tapovan/balcony-night')});background-position:50% 55%}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 20%,rgba(0,0,0,.05) 45%,rgba(0,0,0,.72) 75%,rgba(0,0,0,.85) 100%)}}
.blk{{position:absolute;left:150px;top:760px}}
.dots{{font:800 34px/1 Bric;letter-spacing:.1em;margin-bottom:6px}}
.chip{{display:inline-flex;align-items:center;gap:10px;background:rgba(255,255,255,.18);backdrop-filter:blur(6px);border:1px solid rgba(255,255,255,.3);
  padding:10px 18px;border-radius:8px;font:600 20px/1 Mont;letter-spacing:.06em}}
.chip svg{{width:20px;height:20px}}
.big{{font:800 104px/.92 Bric;letter-spacing:-.01em;margin-top:22px;text-transform:uppercase}}
.big em{{font-style:normal;color:{GOLD};margin-left:-72px;margin-right:14px}}
.by{{font:600 25px/1.3 Mont;margin-top:16px}}
.by u{{text-underline-offset:5px}}
.ln{{width:330px;height:3px;background:#fff;margin:30px 0 18px}}
.mono{{font:500 24px/1 'Courier New',monospace;letter-spacing:.08em}}
.foot{{position:absolute;bottom:40px;left:0;right:0}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="abs" style="left:64px;top:60px">{logo('light',size=0.9)}</div>
<div class="blk"><div class="dots">•••</div>
<div class="chip">{ICON['pin']}COZY TAPOVAN, RISHIKESH</div>
<div class="big"><em>#</em>Evenings<br>like these</div>
<div class="by">on a balcony strung with fairy lights · <u>@nestique_stay</u></div>
<div class="ln"></div><div class="mono">BOOK NOW → CALL / DM</div></div>
<div class="foot">{contacts(size=24)}</div>""")

# 7 — diagonal colour-block (ref: "Summer getaway")
POSTS["07-the-spacious-weekend-escape"] = page(f"""
.post{{background:linear-gradient(160deg,{JADE} 0%,{RIVER} 75%)}}
.photo{{position:absolute;inset:0 0 110px 0;clip-path:polygon(0 0,74% 0,46% 100%,0 100%);
  background:url({img('the-spacious/living-room-bright')}) 40% 50%/cover}}
.edge{{position:absolute;inset:0 0 110px 0;clip-path:polygon(74% 0,75.2% 0,47.2% 100%,46% 100%);background:{GOLD}}}
.badge{{position:absolute;right:56px;top:56px;width:230px;height:230px;border-radius:50%;background:{CREAM};
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;box-shadow:0 0 0 8px rgba(255,255,255,.15)}}
.badge .mark{{width:74px;height:74px;border-radius:17px;background:{RIVER};color:{GOLD};font:800 50px/1 Bric;display:grid;place-items:center}}
.badge b{{font:600 30px/1 Corm;letter-spacing:.2em;color:{RIVER}}}
.badge i{{font:500 10.5px/1 Mont;font-style:normal;letter-spacing:.3em;color:#5f6f68}}
.txt{{position:absolute;right:52px;bottom:150px;text-align:right;width:470px}}
.txt .a{{font:800 italic 70px/.9 Bric;letter-spacing:.01em;color:#fff;transform:skewX(-8deg)}}
.txt .b{{font:800 108px/.86 Bric;color:#f6d98b;transform:skewX(-8deg);letter-spacing:-.01em}}
.txt .s{{font:52px/1.1 Pinyon;margin:16px 0 18px}}
.txt .r{{height:1.5px;background:rgba(255,255,255,.55);margin:0 0 20px 40px}}
.txt .c{{font:600 21px/1.3 Mont;letter-spacing:.12em}}
.txt .d{{font:700 24px/1 Mont;letter-spacing:.2em;color:{GOLD};margin-top:12px}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:110px;background:#fff;display:flex;align-items:center;justify-content:center}}
""", f"""<div class="photo"></div><div class="edge"></div>
<div class="badge"><div class="mark">N</div><b>NESTIQUE</b><i>STAYS · UTTARAKHAND</i></div>
<div class="txt"><div class="a">WEEKEND</div><div class="b">ESCAPE</div><div class="s">Mountains. Ganga. You.</div>
<div class="r"></div><div class="c">THE SPACIOUS · 2BHK, RISHIKESH</div><div class="d">BOOK YOUR STAY NOW</div></div>
<div class="bar">{contacts(color=RIVER, sep='#c9d5cc', size=25)}</div>""")

# 8 — warm golden editorial (ref: Myhna)
POSTS["08-ganga-serenity-mornings-begin-with-the-ganga"] = page(f"""
.bg{{background-image:url({img('the-ganga-serenity/ganga-sunrise')});background-position:50% 55%;filter:saturate(1.15) contrast(1.04)}}
.shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(25,14,6,.82) 0%,rgba(25,14,6,.45) 26%,rgba(0,0,0,0) 45%,rgba(0,0,0,0) 62%,rgba(25,14,6,.85) 100%)}}
.h{{position:absolute;left:64px;top:76px;width:700px}}
.h .a{{font:500 50px/1.05 Corm}} .h .a b{{font-weight:600;letter-spacing:.03em}}
.h .b{{font:600 104px/.95 Corm;letter-spacing:.04em;color:#f7d79a;margin-top:6px}}
.h .dash{{display:inline-block;width:60px;height:2px;background:#f7d79a;vertical-align:middle;margin:0 18px 10px 0}}
.vl{{position:absolute;right:150px;top:230px;width:1.5px;height:380px;background:rgba(255,255,255,.55)}}
.lg{{position:absolute;right:56px;top:70px}}
.lg .logo{{flex-direction:column;gap:12px}} .lg .wm{{align-items:center}}
.mid{{position:absolute;left:0;right:0;bottom:200px;text-align:center}}
.mid .t{{font:italic 500 38px/1.3 Corm;color:#fff}}
.mid .btn{{margin-top:26px;background:#f7d79a;color:#2b1a0c}}
.web{{position:absolute;left:60px;right:60px;bottom:118px;display:flex;align-items:center;gap:22px;font:500 26px/1 Mont;letter-spacing:.04em}}
.web i{{flex:1;height:1.5px;background:rgba(255,255,255,.6)}}
.foot{{position:absolute;left:0;right:0;bottom:48px;display:flex;justify-content:center;gap:12px;align-items:center;font:500 23px/1 Mont;color:rgba(255,255,255,.92)}}
.foot svg{{width:24px;height:24px}}
""", f"""<div class="bg"></div><div class="shade"></div>
<div class="h"><div class="a"><b>FIND THE PLACE</b> where every<br>morning begins with the</div><div class="b"><span class="dash"></span>GANGA</div></div>
<div class="lg">{logo('light','center',0.85)}</div><div class="vl"></div>
<div class="mid"><div class="t">The Ganga Serenity · a 1BHK with balcony views in Rishikesh</div><div class="btn">BOOK NOW</div></div>
<div class="web"><i></i>{SITE}<i></i></div>
<div class="foot">{ICON['phone']}{PHONES}</div>""")


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        for name, html in POSTS.items():
            f = f"{OUT}/{name}.html"
            open(f, "w").write(html)
            await pg.goto("file://" + f)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=f"{OUT}/{name}.png")
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
    print("done", sorted(os.listdir(OUT)))
