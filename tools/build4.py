"""Fourth set of Nestique banners (20-25): chai note, bauble, split day/night, auto-reply, magazine cover, 2027."""
import asyncio, os, sys, random
from playwright.async_api import async_playwright
import build as B
H=B.HERE; FS=B.FS
def ff(f,p,w,s="normal"): return f"@font-face{{font-family:{f};font-weight:{w};font-style:{s};src:url({FS}/{p}/files/{p}-latin-{w}-{s}.woff2)}}\n"
EX=ff("Play","playfair-display",500)+ff("Play","playfair-display",700)+ff("Play","playfair-display",500,"italic")+ff("DMS","dm-serif-display",400)+ff("Arch","archivo-black",400)+ff("Fr","fraunces",600)
img=lambda p:f"file://{H}/enh/{p.replace('/','_')}.jpg"
RIVER,GOLD,CREAM=B.RIVER,B.GOLD,B.CREAM
def page(css,body): return f"<!doctype html><meta charset='utf-8'><style>{B.BASE}{EX}.btn{{font-size:22px;padding:18px 44px}}{css}</style><div class='post'>{body}</div>"
P={}
# 20 chai checklist
tick='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg>'
P["20-doon-vista-chai-first"]=page(f"""
.ph{{position:absolute;left:0;right:0;top:0;height:1215px;background:url({img('doon-vista-studio/tea-tray')}) 50% 100%/cover}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(23,30,28,.35),rgba(0,0,0,0) 18%)}}
.note{{position:absolute;left:64px;top:170px;width:600px;background:#fffdf7;color:#22302c;border-radius:10px;padding:44px 48px 46px;transform:rotate(-2.2deg);box-shadow:0 26px 60px rgba(20,20,10,.35)}}
.note:before{{content:"";position:absolute;left:220px;top:-24px;width:160px;height:48px;background:rgba(227,162,26,.75);transform:rotate(1.5deg)}}
.k{{font:600 20px/1 Mont;letter-spacing:.2em;color:#8a6a2e}}
.it{{display:flex;align-items:center;gap:26px;font:700 72px/1 Bric;letter-spacing:-.03em;margin-top:28px}}
.bx{{width:58px;height:58px;border-radius:14px;border:4px solid #c6c2b4;flex:none;display:grid;place-items:center}} .bx svg{{width:42px;height:42px;display:block}} .on{{background:{RIVER};border-color:{RIVER}}}
.l .t{{color:#9b998f}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:176px;background:{RIVER};display:flex;flex-direction:column;justify-content:center;gap:0}}
.r{{display:flex;align-items:center;justify-content:space-between;padding:0 60px}} .r .n{{font:600 40px/1.1 Corm}} .r .n i{{display:block;font:500 20px/1.3 Mont;color:#cfdad4;margin-top:4px}}
.btn{{background:{GOLD};color:{RIVER}}}
.c{{margin-top:16px}}
""",f"""<div class=ph></div><div class=sh></div>
<div class=abs style="left:60px;top:54px;background:rgba(255,253,247,.92);padding:14px 22px;border-radius:14px">{B.logo('dark',size=.72)}</div>
<div class=note><div class=k>TODAY'S PLAN</div>
<div class=it><span class="bx on">{tick}</span><span>Chai first</span></div><div class="it l"><span class=bx></span><span class=t>Plans later</span></div></div>
<div class=foot><div class=r><div class=n>Doon Vista Studio<i>IT Park, Dehradun</i></div><div class=btn>BOOK NOW</div></div><div class=c>{B.contacts(size=21)}</div></div>""")
# 21 bauble
random.seed(4)
snow="".join(f"<i style='left:{random.randint(0,1080)}px;top:{random.randint(0,915)}px;width:{(r:=random.choice([4,5,7,9]))}px;height:{r}px;opacity:{random.uniform(.25,.7):.2f}'></i>" for _ in range(70))
P["21-spacious-all-is-cozy"]=page(f"""
.post{{background:radial-gradient(circle at 50% 38%,#235047,#0f2a26 75%)}}
.sn i{{position:absolute;border-radius:50%;background:#fff}}
.st{{position:absolute;left:538.5px;top:0;width:3px;height:150px;background:{GOLD}}}
.cap{{position:absolute;left:490px;top:146px;width:100px;height:58px;border-radius:12px 12px 4px 4px;background:linear-gradient(90deg,#a8741a,#f6d27a 45%,#b9801c)}}
.ring{{position:absolute;left:518px;top:112px;width:44px;height:44px;border:5px solid {GOLD};border-radius:50%}}
.ball{{position:absolute;left:180px;top:192px;width:720px;height:720px;border-radius:50%;background:url({img('the-spacious/canopy-nook')}) 50% 88%/cover;box-shadow:0 0 0 7px {GOLD},0 0 110px rgba(246,190,90,.45)}}
.ball:after{{content:"";position:absolute;inset:0;border-radius:50%;background:radial-gradient(circle at 28% 20%,rgba(255,255,255,.34),rgba(255,255,255,0) 24%),radial-gradient(circle at 50% 50%,rgba(0,0,0,0) 62%,rgba(10,20,15,.45) 100%)}}
.lg{{position:absolute;left:54px;top:54px}}
.h{{position:absolute;left:0;right:0;top:950px;text-align:center;font:400 92px/1.02 DMS}} .h span{{color:#f6cf77}}
.t{{position:absolute;left:0;right:0;top:1152px;text-align:center;font:500 25px/1 Mont;letter-spacing:.04em}}
.f{{position:absolute;left:0;right:0;bottom:42px;text-align:center}} .btn{{background:{GOLD};color:{RIVER};margin-bottom:20px;padding:16px 42px}}
""",f"""<div class=sn>{snow}</div><div class=st></div><div class=ring></div><div class=ball></div><div class=cap></div>
<div class=lg>{B.logo('light',size=.72)}</div>
<div class=h>All is calm,<br><span>all is cozy.</span></div><div class=t>Christmas at The Spacious · 2BHK, Rishikesh</div>
<div class=f><div class=btn>BOOK NOW</div>{B.contacts(size=22)}</div>""")
# 22 split
P["22-d1-raft-by-day-rest-by-night"]=page(f"""
.a,.b{{position:absolute;left:0;right:0;background-size:cover}}
.a{{top:0;height:640px;background-image:linear-gradient(180deg,rgba(6,30,45,.55),rgba(6,30,45,0) 38%),url({img('d1-laxman-jhula/ganga-rafting')});background-position:0 0,50% 58%}}
.b{{top:640px;height:560px;background-image:linear-gradient(90deg,rgba(30,17,6,.35),rgba(30,17,6,0) 60%),url({img('d1-laxman-jhula/living-evening')});background-position:0 0,50% 72%}}
.w{{position:absolute;left:0;right:0;text-align:center;font:400 150px/1 Arch;letter-spacing:-.03em;text-transform:uppercase}}
.band{{position:absolute;left:0;right:0;top:545px;height:190px;background:{CREAM};color:{RIVER};display:flex;align-items:center;justify-content:space-between;padding:0 54px}}
.band b{{font:400 66px/.98 Arch;letter-spacing:-.03em}} .band .y{{color:#b87a10;text-align:right}}
.band .m{{width:3px;height:110px;background:{RIVER};opacity:.25}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:170px;background:{RIVER};padding:24px 54px 0}}
.r{{display:flex;justify-content:space-between;align-items:center;font:600 25px/1.3 Mont;margin-bottom:18px}} .btn{{background:{GOLD};color:{RIVER}}}
""",f"""<div class=a></div><div class=b></div><div class=abs style="left:54px;top:50px">{B.logo('light',size=.85)}</div>
<div class=band><b>Raft<br>by day.</b><span class=m></span><b class=y>Rest<br>by night.</b></div>
<div class=foot><div class=r><div>D1 Laxman Jhula · 1BHK<br><span style="font-weight:400">Rishikesh</span></div><div class=btn>BOOK NOW</div></div>{B.contacts(size=22)}</div>""")
# 23 auto reply
P["23-prakashdeep-out-of-office"]=page(f"""
.bg{{background-image:linear-gradient(180deg,rgba(12,24,34,.35),rgba(0,0,0,0) 22%,rgba(0,0,0,0) 66%,rgba(8,20,22,.88) 92%),url({img('the-prakashdeep-villa/clouds-valley')});background-position:0 0,40% 50%}}
.m{{position:absolute;left:80px;right:80px;top:170px;background:rgba(255,255,255,.96);border-radius:30px;color:#1c2b2a;box-shadow:0 40px 90px rgba(5,15,25,.45);overflow:hidden}}
.hd{{display:flex;align-items:center;gap:20px;padding:30px 40px;border-bottom:2px solid #e8ebe8}} .av{{width:66px;height:66px;border-radius:50%;background:{RIVER};color:{GOLD};font:800 34px/66px Bric;text-align:center}}
.hd b{{display:block;font:600 27px/1.2 Mont}} .hd i{{font:400 21px/1.3 Mont;color:#6a7774}} .hd em{{margin-left:auto;font:500 21px/1 Mont;color:#6a7774}}
.bd{{padding:36px 40px 42px}} .s{{font:600 23px/1 Mont;color:#a8700d}} .h{{font:700 88px/.98 Bric;letter-spacing:-.04em;margin:20px 0 22px}} .p{{font:400 28px/1.45 Mont;color:#42504d}}
.f{{position:absolute;left:0;right:0;bottom:44px;text-align:center}} .n{{font:600 44px/1.1 Corm}} .q{{font:500 22px/1 Mont;margin:10px 0 24px}} .btn{{background:{GOLD};color:{RIVER};margin-bottom:24px}}
""",f"""<div class=bg></div><div class=abs style="left:80px;top:60px">{B.logo('light',size=.85)}</div>
<div class=m><div class=hd><div class=av>N</div><div><b>You</b><i>to everyone at work</i></div><em>now</em></div>
<div class=bd><div class=s>Automatic reply: Out of office</div><div class=h>I'm above<br>the clouds.</div><div class=p>Replies may be slow. The valley view is not helping.</div></div></div>
<div class=f><div class=n>The Prakashdeep Villa</div><div class=q>3BHK · near Satpuli, Pauri Garhwal · breakfast included</div><div class=btn>BOOK NOW</div>{B.contacts(size=23)}</div>""")
# 24 magazine
P["24-amelie-smell-the-roses"]=page(f"""
.post{{background:#fff}}
.bg{{inset:26px;background-image:linear-gradient(180deg,rgba(30,30,48,.72),rgba(30,30,48,.45) 18%,rgba(0,0,0,0) 32%),linear-gradient(90deg,rgba(15,25,18,.62),rgba(0,0,0,0) 52%),linear-gradient(0deg,rgba(12,22,18,.93) 6%,rgba(12,22,18,.55) 20%,rgba(0,0,0,0) 34%),url({img('the-amelie-villa/garden-roses')});background-position:0 0,0 0,0 0,50% 60%}}
.mh{{position:absolute;left:0;right:0;top:62px;text-align:center;font:700 158px/1 Play;letter-spacing:.005em}}
.is{{position:absolute;left:66px;right:66px;top:236px;display:flex;justify-content:space-between;font:600 19px/1 Mont;letter-spacing:.12em;border-top:2px solid rgba(255,255,255,.7);padding-top:18px}}
.h{{position:absolute;left:66px;top:470px;font:700 88px/1 Play;text-shadow:0 3px 24px rgba(20,20,15,.65)}} .h em{{font-weight:500}}
.f{{position:absolute;left:66px;right:66px;bottom:62px}} .r{{display:flex;justify-content:space-between;align-items:center;margin-bottom:26px}} .n{{font:500 42px/1.1 Play}} .n i{{display:block;font:500 21px/1.4 Mont;margin-top:8px}} .btn{{background:#fff;color:{RIVER}}} .contacts{{justify-content:flex-start}}
""",f"""<div class=bg></div><div class=mh>NESTIQUE</div><div class=is><span>THE SLOW ISSUE</span><span>STAYS · UTTARAKHAND</span></div>
<div class=h>Stop.<br>Smell<br>the roses.</div>
<div class=f><div class=r><div style='display:flex;align-items:center;gap:20px'><div class=logo style='--s:1.1'><div class=mark>N</div></div><div class=n>The Amelie Villa<i>3BHK farm stay with a garden · Isoti village</i></div></div><div class=btn>BOOK NOW</div></div>{B.contacts(size=22)}</div>""")
# 25 2027
P["25-new-year-new-view"]=page(f"""
.bg{{background-image:linear-gradient(180deg,rgba(9,22,48,.6),rgba(9,22,48,.12) 45%,rgba(0,0,0,0) 60%,rgba(18,12,8,.9) 96%),url({img('the-amelie-villa/hills-sunset')});background-position:0 0,42% 50%}}
.y{{position:absolute;left:0;right:0;top:170px;text-align:center;font:400 400px/1 Arch;letter-spacing:-.06em;text-indent:-.06em;background:linear-gradient(180deg,#fff 20%,rgba(255,224,150,.95) 62%,rgba(255,200,90,.15) 92%);-webkit-background-clip:text;color:transparent}}
.f{{position:absolute;left:0;right:0;bottom:46px;text-align:center}} .h{{font:700 90px/1 Bric;letter-spacing:-.035em}} .h span{{color:#f8c65a}} .t{{font:500 26px/1.45 Mont;margin:20px 0 28px}} .btn{{background:{GOLD};color:{RIVER};margin-bottom:26px}}
""",f"""<div class=bg></div><div class=abs style="left:0;right:0;top:58px">{B.logo('light','center',.9)}</div><div class=y>2027</div>
<div class=f><div class=h>New year. <span>New view.</span></div><div class=t>Start it in the hills of Pauri Garhwal · The Amelie Villa, 3BHK</div><div class=btn>BOOK NOW</div>{B.contacts(size=23)}</div>""")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]); g=await b.new_page(viewport={"width":1080,"height":1350})
        for n,h in P.items():
            f=f"{B.OUT}/{n}.html"; open(f,"w").write(h); await g.goto("file://"+f); await g.evaluate("document.fonts.ready"); await g.wait_for_timeout(300)
            await g.screenshot(path=f"{B.OUT}/{n}.jpg",type="jpeg",quality=93)
        await b.close()
if __name__=="__main__":
    asyncio.run(main())
    from PIL import Image
    s=Image.new("RGB",(1980,1650),"white")
    for k,n in enumerate(P): s.paste(Image.open(f"{B.OUT}/{n}.jpg").resize((660,825)),((k%3)*660,(k//3)*825))
    s.save(f"{H}/sheet4.jpg",quality=90)
