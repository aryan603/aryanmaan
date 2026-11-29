# Rebuilds the 4 case-study thumbnails in assets/thumbs/ from real project numbers.
# Run from anywhere:  pip install playwright pillow && playwright install chromium
#                     python3 _dev/thumbs/build.py
# Accent colour per project (ACC below): Zomato Gold = Zomato red, every other project its own non-red colour.
import os, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT=pathlib.Path(__file__).resolve().parents[2]
FONTS=str(ROOT/'assets'/'fonts')
OUT=ROOT/'_dev'/'thumbs'/'out'; OUT.mkdir(exist_ok=True)
BASE=f"""<!doctype html><html><head><meta charset=utf-8><style>
@font-face{{font-family:Mona;src:url(file://{FONTS}/mona-sans.woff2) format('woff2');font-weight:200 900}}
@font-face{{font-family:Jak;src:url(file://{FONTS}/plus-jakarta-sans.woff2) format('woff2');font-weight:200 800}}
*{{box-sizing:border-box;margin:0}}
body{{width:1280px;height:800px;background:#f5f3ea;font-family:Jak;color:#252525;padding:64px 72px;position:relative;overflow:hidden;
 background-image:linear-gradient(#25252510 1px,transparent 1px),linear-gradient(90deg,#25252510 1px,transparent 1px);background-size:40px 40px}}
.k{{font:600 24px/1 Jak;color:#5f5f5f}}
h1{{font:800 56px/1.02 Mona;letter-spacing:-.03em;margin:16px 0 0;max-width:1000px}}
.big{{font:850 120px/1 Mona;letter-spacing:-.05em;font-variant-numeric:tabular-nums}}
.mute{{color:#7a7a7a}}
.pin{{position:absolute;display:flex;align-items:center;gap:10px;font:700 22px/1 Jak;color:#fff;background:var(--acc);padding:10px 16px 10px 12px;border-radius:10px;box-shadow:0 8px 20px -8px #0005;white-space:nowrap}}
.pin::before{{content:"";width:12px;height:12px;border-radius:50%;background:#fff}}
.pin.inl{{position:relative;display:inline-flex;margin-left:16px;vertical-align:middle}}.pin.inl::after{{display:none}}
.pin::after{{content:"";position:absolute;left:22px;bottom:-9px;border:9px solid transparent;border-bottom:0;border-top-color:var(--acc)}}
</style></head><body style="--acc:{{acc}}">{{body}}</body></html>"""

T={}
ACC={'digihaat':'#0e9f6e','zomato-gold':'#e23744','spraykart':'#5b45e0','banas-dairy':'#2563eb'}
# DigiHaat: 10-user live audit bars
rows=[("₹51.75 became ₹147.28 at payment",9),("Refused a first order without COD",8),("Hit a 7-day date for groceries",8),("Missed the Food tab, 10th in the nav",10)]
bars=''.join(f'''<div style="display:grid;grid-template-columns:1fr 120px;align-items:center;gap:24px;margin-top:40px">
<div><div style="font:600 26px/1.2 Jak;margin-bottom:14px">{t}{' <span class="pin inl">Drop-off</span>' if i==0 else ''}</div>
<div style="height:32px;background:#25252514;border-radius:6px;position:relative"><div style="position:absolute;inset:0 auto 0 0;width:{n*10}%;background:{'var(--acc)' if i==0 else '#252525'};border-radius:6px"></div></div></div>
<div style="font:850 56px/1 Mona;letter-spacing:-.04em;text-align:right">{n}<span class=mute style="font-size:30px">/10</span></div></div>''' for i,(t,n) in enumerate(rows))
T['digihaat']=f'''<div class=k>DigiHaat (ONDC) · live audit with 10 users in Dwarka</div>
<h1>Where first orders died</h1>{bars}
'''

# Spraykart: abandonment by device
def vbar(label,val,hl,x):
    h=val*4
    return f'''<div style="position:absolute;left:{x}px;bottom:96px;width:200px;text-align:center">
<div style="font:850 64px/1 Mona;letter-spacing:-.04em;margin-bottom:14px">{val}%</div>
<div style="height:{h}px;background:{'var(--acc)' if hl else '#252525'};border-radius:10px 10px 4px 4px"></div>
<div style="font:600 26px/1 Jak;margin-top:18px">{label}</div></div>'''
T['spraykart']=f'''<div class=k>Spraykart · 2,261 cart sessions</div>
<h1>73% of carts never checked out</h1>
<div style="position:absolute;left:72px;right:72px;bottom:95px;height:1px;background:#25252533"></div>
{vbar('Mobile',75.9,True,96)}{vbar('Desktop',62.7,False,356)}
<div style="position:absolute;right:72px;top:230px;width:440px;background:#fff;border-radius:14px;padding:30px 32px;box-shadow:0 20px 40px -24px #0004,0 0 0 1px #0000000f">
<div style="font:850 72px/1 Mona;letter-spacing:-.04em">30%</div><div style="font:600 26px/1.35 Jak;margin-top:12px">of abandoners named shipping time as the reason</div>
<div style="height:1px;background:#0000001a;margin:26px 0"></div>
<div style="font:850 72px/1 Mona;letter-spacing:-.04em">10.1%</div><div style="font:600 26px/1.35 Jak;margin-top:12px">RTO on COD orders, 0% on prepaid</div></div>
<div class=pin style="left:96px;top:214px">Drop-off</div>'''

# Zomato Gold: journey break-points + retention target
steps=[('Choose','10–15 min lost scrolling'),('Wait','Same ETA as free users'),('Day 90','A ₹45 discount to remember')]
st=''.join(f'''<div style="position:relative;flex:1"><div style="width:30px;height:30px;border-radius:50%;background:{'var(--acc)' if i==2 else '#252525'};border:6px solid #f5f3ea;box-shadow:0 0 0 2px {'var(--acc)' if i==2 else '#252525'};margin:0 auto"></div>
<div style="text-align:center;margin-top:22px;font:800 34px/1 Mona;letter-spacing:-.02em">{a}</div><div class=mute style="text-align:center;font:600 22px/1.3 Jak;margin-top:10px">{b}</div></div>''' for i,(a,b) in enumerate(steps))
T['zomato-gold']=f'''<div class=k>Zomato Gold · 71-user survey, 10 interviews</div>
<h1>Three moments where Gold stops feeling worth it</h1>
<div style="position:absolute;left:72px;right:72px;top:372px"><div style="position:absolute;left:12%;right:12%;top:14px;height:3px;background:#25252533"></div><div style="display:flex">{st}</div></div>
<div style="position:absolute;left:72px;right:72px;bottom:56px;display:flex;align-items:baseline;gap:22px;border-top:1px solid #0000001a;padding-top:28px">
<div style="font:850 76px/1 Mona;letter-spacing:-.04em">18% <span class=mute>→</span> 38%</div><div style="font:600 26px/1.3 Jak" class=mute>Day-90 retention, today vs target</div></div>
<div class=pin style="left:952px;top:300px">Drop-off</div>'''

# Banas Dairy: revenue concentration
T['banas-dairy']=f'''<div class=k>Banas Dairy · 56 stores · 1.06M+ transactions</div>
<h1>A 30x gap between the best and worst stores</h1>
<div style="position:absolute;left:72px;right:72px;top:300px">
<div style="font:600 24px/1 Jak;margin-bottom:14px">Share of ₹28.17 Cr revenue</div>
<div style="display:flex;height:64px;border-radius:10px;overflow:hidden"><div style="width:49%;background:#252525;color:#fff;display:flex;align-items:center;padding-left:22px;font:800 28px/1 Mona">Top 10 stores · 49%</div><div style="flex:1;background:#25252522;display:flex;align-items:center;padding-left:22px;font:800 28px/1 Mona">Other 46 stores · 51%</div></div>
<div style="display:flex;justify-content:space-between;align-items:baseline;margin:48px 0 18px"><div style="font:600 24px/1 Jak">Average revenue per store</div><div style="font:850 56px/1 Mona;letter-spacing:-.04em">30x gap</div></div>
<div style="display:grid;grid-template-columns:210px 1fr;gap:16px 20px;align-items:center;font:600 24px/1 Jak">
<span>Top 10 stores</span><div style="height:30px;background:#252525;border-radius:6px"></div>
<span>Bottom 10 stores</span><div style="display:flex;align-items:center"><div style="height:30px;width:3.33%;min-width:12px;background:var(--acc);border-radius:6px"></div><span class="pin inl">Drop-off</span></div></div>
</div>'''

with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    pg=b.new_page(viewport={'width':1280,'height':800})
    for name,body in T.items():
        html=BASE.replace('{body}',body).replace('{acc}',ACC[name])
        (OUT/f'{name}.html').write_text(html)
        pg.goto((OUT/f'{name}.html').as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(OUT/f'{name}.png'))
        Image.open(OUT/f'{name}.png').convert('RGB').save(ROOT/'assets'/'thumbs'/f'{name}.jpg',quality=86,optimize=True,progressive=True)
    b.close()
print('ok')
