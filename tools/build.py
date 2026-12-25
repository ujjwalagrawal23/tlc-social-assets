import asyncio, os
from playwright.async_api import async_playwright

F = "file:///tmp/tlc/node_modules/@fontsource"
FONTS = f"""
@font-face{{font-family:Fraunces;font-weight:400;src:url({F}/fraunces/files/fraunces-latin-400-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:400;font-style:italic;src:url({F}/fraunces/files/fraunces-latin-400-italic.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;src:url({F}/fraunces/files/fraunces-latin-600-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;font-style:italic;src:url({F}/fraunces/files/fraunces-latin-600-italic.woff2)}}
@font-face{{font-family:Fraunces;font-weight:700;src:url({F}/fraunces/files/fraunces-latin-700-normal.woff2)}}
@font-face{{font-family:Manrope;font-weight:400;src:url({F}/manrope/files/manrope-latin-400-normal.woff2)}}
@font-face{{font-family:Manrope;font-weight:500;src:url({F}/manrope/files/manrope-latin-500-normal.woff2)}}
@font-face{{font-family:Manrope;font-weight:600;src:url({F}/manrope/files/manrope-latin-600-normal.woff2)}}
@font-face{{font-family:Manrope;font-weight:700;src:url({F}/manrope/files/manrope-latin-700-normal.woff2)}}
@font-face{{font-family:Manrope;font-weight:800;src:url({F}/manrope/files/manrope-latin-800-normal.woff2)}}
"""

NAVY, NAVY2, GOLD, GOLD_L, CREAM, INK = "#16233F", "#0E1830", "#A6700E", "#D9B46A", "#F6F2E9", "#16233F"

# Shared SVG defs: gold foil, fabric weave texture, soft shadow
DEFS = f"""
<svg width="0" height="0" style="position:absolute">
 <defs>
  <linearGradient id="foil" x1="0" y1="0" x2="1" y2="1">
   <stop offset="0" stop-color="#8A5A0B"/><stop offset=".28" stop-color="#E6C47E"/>
   <stop offset=".5" stop-color="#B07A18"/><stop offset=".72" stop-color="#F0D592"/>
   <stop offset="1" stop-color="#8A5A0B"/>
  </linearGradient>
  <linearGradient id="silk" x1="0" y1="0" x2="1" y2="0">
   <stop offset="0" stop-color="#1F5A4E"/><stop offset=".35" stop-color="#2E7A69"/>
   <stop offset=".55" stop-color="#1A4C42"/><stop offset=".8" stop-color="#2A6E5F"/><stop offset="1" stop-color="#14403A"/>
  </linearGradient>
  <linearGradient id="shirt" x1="0" y1="0" x2="1" y2="1">
   <stop offset="0" stop-color="#FFFFFF"/><stop offset=".6" stop-color="#EEF0F4"/><stop offset="1" stop-color="#D9DDE6"/>
  </linearGradient>
  <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
   <feGaussianBlur in="SourceAlpha" stdDeviation="18"/><feOffset dy="22"/>
   <feComponentTransfer><feFuncA type="linear" slope=".35"/></feComponentTransfer>
   <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
   <feGaussianBlur in="SourceAlpha" stdDeviation="8"/><feOffset dy="8"/>
   <feComponentTransfer><feFuncA type="linear" slope=".22"/></feComponentTransfer>
   <feMerge><feMergeNode/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" stitchTiles="stitch"/>
   <feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .55 0"/></filter>
  <filter id="weave"><feTurbulence type="turbulence" baseFrequency=".012 .9" numOctaves="2" seed="4"/>
   <feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 0"/></filter>
 </defs>
</svg>"""

CSS = FONTS + f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:var(--w);height:var(--h);overflow:hidden;font-family:Manrope,sans-serif;-webkit-font-smoothing:antialiased}}
.page{{position:relative;width:var(--w);height:var(--h);overflow:hidden}}
.navy{{background:radial-gradient(120% 80% at 70% 20%, #22335A 0%, {NAVY} 45%, {NAVY2} 100%);color:{CREAM}}}
.cream{{background:radial-gradient(110% 80% at 30% 15%, #FFFDF8 0%, {CREAM} 55%, #EAE2D0 100%);color:{INK}}}
.tex{{position:absolute;inset:0;pointer-events:none}}
.brand{{position:absolute;top:70px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center;
  font:700 22px Manrope;letter-spacing:.38em;text-transform:uppercase}}
.brand .rule{{flex:1;height:1px;margin:0 28px;opacity:.45}}
.navy .brand{{color:{GOLD_L}}} .navy .brand .rule{{background:{GOLD_L}}}
.cream .brand{{color:{GOLD}}} .cream .brand .rule{{background:{GOLD}}}
.foil{{background:linear-gradient(120deg,#8A5A0B,#E6C47E 30%,#B07A18 50%,#F0D592 72%,#8A5A0B);-webkit-background-clip:text;background-clip:text;color:transparent}}
.serif{{font-family:Fraunces,serif}}
.pill{{display:inline-flex;align-items:center;gap:14px;border-radius:999px;padding:20px 34px;font:700 30px Manrope}}
"""

def page(w, h, cls, body, texture="grain", tex_op=.10):
    tex = ""
    if texture == "grain":
        tex = f'<svg class="tex" width="{w}" height="{h}" style="opacity:{tex_op};mix-blend-mode:overlay"><rect width="100%" height="100%" filter="url(#grain)"/></svg>'
    elif texture == "weave":
        tex = (f'<svg class="tex" width="{w}" height="{h}" style="opacity:.05"><rect width="100%" height="100%" filter="url(#weave)"/></svg>'
               f'<svg class="tex" width="{w}" height="{h}" style="opacity:{tex_op};mix-blend-mode:multiply"><rect width="100%" height="100%" filter="url(#grain)"/></svg>')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>:root{{--w:{w}px;--h:{h}px}}{CSS}</style></head>
<body>{DEFS}<div class="page {cls}">{tex}{body}</div></body></html>"""

def brand(right="Vidhyadhar Nagar · Jaipur"):
    return f'<div class="brand"><span>The Laundry Club</span><span class="rule"></span><span style="letter-spacing:.2em;font-weight:600;font-size:18px">{right}</span></div>'

# ---------- illustrations ----------
def hanger(cx, top, w=360, stroke="url(#foil)"):
    hw = w/2
    return f"""<g fill="none" stroke="{stroke}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">
      <path d="M{cx} {top+70} q0 -22 18 -34 q20 -14 14 -36 q-6 -18 -26 -18 q-20 0 -26 18"/>
      <path d="M{cx} {top+70} L{cx-hw} {top+170} q-8 10 6 12 L{cx+hw-6} {top+182} q14 -2 6 -12 Z"/></g>"""

def barcode_tag(x, y, s=1.0, rot=-12, num="2157"):
    bars = ""
    bx = 34
    widths = [4,2,6,2,3,5,2,4,2,6,3,2,5,2,4,3,2,6,2,4]
    for i, wd in enumerate(widths):
        bars += f'<rect x="{bx}" y="118" width="{wd}" height="70" fill="#16233F"/>'
        bx += wd + 3
    return f"""<g transform="translate({x} {y}) rotate({rot}) scale({s})" filter="url(#soft)">
      <path d="M0 40 L60 0 H210 a14 14 0 0 1 14 14 V246 a14 14 0 0 1 -14 14 H14 a14 14 0 0 1 -14 -14 Z" fill="#FFFDF7" stroke="#E2D6BC" stroke-width="2"/>
      <circle cx="44" cy="52" r="11" fill="none" stroke="url(#foil)" stroke-width="5"/>
      <text x="112" y="96" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="20" letter-spacing="4" fill="#A6700E">TLC</text>
      {bars}
      <text x="112" y="222" text-anchor="middle" font-family="Manrope" font-weight="700" font-size="24" letter-spacing="6" fill="#16233F">{num}</text>
    </g>"""

def shirt(cx, top, w=420):
    s = w/420
    return f"""<g transform="translate({cx-210*s} {top}) scale({s})" filter="url(#shadow)">
      <path d="M150 0 L210 40 L270 0 L360 30 L420 150 L360 180 L340 130 L340 470 Q210 490 80 470 L80 130 L60 180 L0 150 L60 30 Z" fill="url(#shirt)"/>
      <path d="M150 0 L210 40 L190 90 L160 30 Z M270 0 L210 40 L230 90 L260 30 Z" fill="#FFFFFF" stroke="#D5D9E2" stroke-width="2"/>
      <line x1="210" y1="45" x2="210" y2="470" stroke="#D5D9E2" stroke-width="3"/>
      {''.join(f'<circle cx="210" cy="{y}" r="6" fill="#C9CED8"/>' for y in (120,190,260,330,400))}
      <path d="M100 160 Q130 300 95 450" stroke="#E3E6EC" stroke-width="10" fill="none" opacity=".7"/>
      <path d="M320 160 Q300 300 325 450" stroke="#D3D8E1" stroke-width="10" fill="none" opacity=".6"/>
    </g>"""

def bandhgala(cx, top, w=440, wrinkled=False):
    s = w/440
    wr = ""
    if wrinkled:
        wr = "".join(f'<path d="M{x} {y} q30 18 60 -4 q30 -20 60 6" stroke="#0E3A32" stroke-width="7" fill="none" opacity=".55"/>' for x, y in [(60,190),(250,240),(90,330),(240,400),(110,450)])
    return f"""<g transform="translate({cx-220*s} {top}) scale({s})" filter="url(#shadow)">
      <path d="M60 34 Q8 60 -14 170 L-46 520 Q-14 536 22 528 L44 210 Z" fill="#1A4C42"/>
      <path d="M380 34 Q432 60 454 170 L486 520 Q454 536 418 528 L396 210 Z" fill="#14403A"/>
      <path d="M-46 506 Q-14 520 22 514" stroke="url(#foil)" stroke-width="5" fill="none"/><path d="M486 506 Q454 520 418 514" stroke="url(#foil)" stroke-width="5" fill="none"/>
      <path d="M160 0 Q220 18 280 0 L380 34 Q420 50 430 110 L440 560 Q300 588 220 584 Q140 588 0 560 L10 110 Q20 50 60 34 Z" fill="url(#silk)"/>
      <path d="M160 0 Q220 18 280 0 L280 26 Q220 44 160 26 Z" fill="#123B34"/>
      <path d="M160 26 Q220 44 280 26" stroke="url(#foil)" stroke-width="4" fill="none"/>
      <line x1="220" y1="42" x2="220" y2="584" stroke="#0F362F" stroke-width="4"/>
      {''.join(f'<circle cx="220" cy="{y}" r="10" fill="url(#foil)"/>' for y in (90,165,240,315,390,465))}
      <path d="M300 150 h70 v14 h-70 z" fill="#123B34"/><path d="M310 140 l14 -18 l10 18 z" fill="url(#foil)" opacity=".9"/>
      <path d="M60 120 Q90 330 50 560" stroke="#3B8D7A" stroke-width="16" fill="none" opacity=".35"/>
      <path d="M380 120 Q350 330 390 560" stroke="#0B2C26" stroke-width="16" fill="none" opacity=".4"/>
      {wr}
    </g>"""

def steam(x, y, n=3):
    return "".join(f'<path d="M{x+i*46} {y} q-22 -40 0 -80 q22 -40 0 -80" stroke="#FFFFFF" stroke-width="6" fill="none" stroke-linecap="round" opacity="{.5-i*.1}"/>' for i in range(n))

def sparkle(x, y, r=26, fill="url(#foil)"):
    return f'<path d="M{x} {y-r} Q{x+r*.18} {y-r*.18} {x+r} {y} Q{x+r*.18} {y+r*.18} {x} {y+r} Q{x-r*.18} {y+r*.18} {x-r} {y} Q{x-r*.18} {y-r*.18} {x} {y-r} Z" fill="{fill}"/>'

# ---------- icon scenes for carousel benefit slides (drawn in a 600x520 box) ----------
def scene_tag():
    return f"""{shirt(250, 40, 360)}{barcode_tag(330, 150, 1.05, -10)}"""

def scene_note():
    lines = [("Papa ki shirts", "halka starch"), ("Silk saree", "no steam on zari"), ("Bacchon ki uniform", "extra press")]
    rows = ""
    for i, (a, b) in enumerate(lines):
        y = 150 + i*104
        rows += f"""<g><circle cx="150" cy="{y}" r="22" fill="url(#foil)"/><path d="M139 {y} l8 9 l16 -18" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
          <text x="190" y="{y-6}" font-family="Fraunces" font-weight="600" font-size="34" fill="#16233F">{a}</text>
          <text x="190" y="{y+30}" font-family="Manrope" font-weight="500" font-size="26" fill="#6B6253">{b}</text></g>"""
    return f"""<g filter="url(#shadow)"><rect x="90" y="40" width="440" height="440" rx="22" fill="#FFFDF7" stroke="#E6DCC6" stroke-width="2"/></g>
      <rect x="90" y="40" width="440" height="70" rx="22" fill="#16233F"/><rect x="90" y="88" width="440" height="22" fill="#16233F"/>
      <text x="310" y="86" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="22" letter-spacing="5" fill="#D9B46A">CARE NOTES · SAVED</text>{rows}"""

def scene_family():
    def mini(cx, col, h):
        return f"""<g filter="url(#soft)"><path d="M{cx} 150 q0 -14 11 -21 q12 -8 8 -21 q-4 -11 -16 -11 q-12 0 -16 11" stroke="url(#foil)" stroke-width="6" fill="none" stroke-linecap="round"/>
          <path d="M{cx-70} 190 L{cx} 150 L{cx+70} 190 L{cx+80} {190+h} Q{cx} {200+h} {cx-80} {190+h} Z" fill="{col}"/></g>"""
    return f"""<rect x="60" y="120" width="500" height="10" rx="5" fill="url(#foil)"/>
      {mini(160, '#7A2333', 250)}{mini(310, '#F2EEE6', 300)}{mini(460, '#2E4A7A', 210)}
      <g filter="url(#shadow)"><rect x="120" y="430" width="380" height="76" rx="38" fill="#16233F"/></g>
      <text x="310" y="478" text-anchor="middle" font-family="Manrope" font-weight="800" font-size="24" letter-spacing="4" fill="#D9B46A">1 FAMILY · 1 ACCOUNT</text>"""

def scene_stack():
    cols = ["#7A2333", "#2E4A7A", "#F2EEE6", "#1F5A4E", "#C9A15A"]
    st = ""
    for i, c in enumerate(cols):
        y = 380 - i*62
        w = 380 - (i % 2)*30
        st += f'<g filter="url(#soft)"><rect x="{310-w/2}" y="{y}" width="{w}" height="58" rx="14" fill="{c}"/><rect x="{310-w/2}" y="{y+40}" width="{w}" height="18" rx="9" fill="#000" opacity=".12"/></g>'
    return st + sparkle(500, 120, 34) + sparkle(130, 170, 22) + sparkle(470, 220, 16)

def scene_rewash():
    return f"""{shirt(310, 90, 300)}
      <g fill="none" stroke="url(#foil)" stroke-width="12" stroke-linecap="round">
        <path d="M110 300 A200 200 0 0 1 400 110"/><path d="M510 220 A200 200 0 0 1 220 410"/></g>
      <path d="M386 84 l40 26 l-44 18 z" fill="#C99A3E"/><path d="M234 436 l-40 -26 l44 -18 z" fill="#C99A3E"/>"""

# ---------- pages ----------
W, H = 1080, 1440

def cover():
    body = f"""{brand()}
    <svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">
      <circle cx="790" cy="820" r="300" fill="#22335A" opacity=".55"/>
      {hanger(790, 520, 340)}
      {shirt(790, 640, 380)}
      {barcode_tag(860, 780, .92, -14)}
      {sparkle(600, 600, 20)}{sparkle(990, 640, 16)}
    </svg>
    <div style="position:absolute;left:90px;top:200px;width:900px">
      <div style="font:700 24px Manrope;letter-spacing:.3em;color:{GOLD_L};margin-bottom:26px">EK HI DRY CLEANER</div>
      <div class="serif" style="font-weight:600;font-size:110px;line-height:1;color:{CREAM}">5 fayde <span class="foil" style="font-style:italic">jo</span><br><span class="foil" style="font-style:italic">badal dete hain</span></div>
    </div>
    <div style="position:absolute;left:90px;right:90px;bottom:150px">
      <div class="serif" style="font-size:44px;line-height:1.25;color:{CREAM};font-weight:400;max-width:560px">Har baar naya dry cleaner =<br><i>har baar nayi shuruaat.</i></div>
    </div>
    <div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font:600 24px Manrope;color:{GOLD_L};letter-spacing:.12em">
      <span>Aapke parivaar ka apna dry cleaner</span><span style="font-weight:800">SWIPE &nbsp;→</span></div>"""
    return page(W, H, "navy", body)

def benefit(n, title, desc, scene):
    body = f"""{brand(f"{n} / 5")}
    <div style="position:absolute;left:90px;top:170px;display:flex;align-items:flex-start;gap:30px">
      <div class="serif foil" style="font-weight:700;font-size:250px;line-height:.85">{n}</div>
    </div>
    <svg style="position:absolute;left:{W-90-600}px;top:180px" width="600" height="520" viewBox="0 0 620 520">{scene}</svg>
    <div style="position:absolute;left:90px;right:90px;top:760px">
      <div style="width:90px;height:4px;background:linear-gradient(90deg,#A6700E,#E6C47E);margin-bottom:40px"></div>
      <div class="serif" style="font-weight:600;font-size:84px;line-height:1.05;color:{INK}">{title}</div>
      <div style="font:500 38px/1.45 Manrope;color:#4A5468;margin-top:36px;max-width:860px">{desc}</div>
    </div>
    <div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;font:700 22px Manrope;letter-spacing:.18em;color:{GOLD}">
      <span>THE LAUNDRY CLUB</span><span>{'SWIPE  →' if n < 5 else ''}</span></div>"""
    return page(W, H, "cream", body, "weave", .08)

def cta():
    body = f"""{brand()}
    <svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">
      <g opacity=".9">{hanger(540, 250, 300)}</g>
      {sparkle(300, 330, 20)}{sparkle(790, 300, 14)}
    </svg>
    <div style="position:absolute;left:90px;right:90px;top:520px;text-align:center">
      <div style="font:700 24px Manrope;letter-spacing:.3em;color:{GOLD_L}">4 SAAL · JAIPUR KI FAMILIES KA BHAROSA</div>
      <div class="serif" style="font-weight:600;font-size:96px;line-height:1.05;margin-top:40px;color:{CREAM}">Aapke parivaar ka<br><span class="foil" style="font-style:italic">apna dry cleaner.</span></div>
      <div style="font:500 34px/1.5 Manrope;color:#C9CFDB;margin-top:44px">Barcode-tagged garments · Saved care instructions<br>One family account · Free rewash, bina behes</div>
      <div class="pill" style="margin-top:70px;background:linear-gradient(120deg,#B07A18,#E6C47E 45%,#B07A18);color:{NAVY}">
        <svg width="34" height="34" viewBox="0 0 24 24"><path fill="#16233F" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 .9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>
        WhatsApp 95877 65765 · Free pickup</div>
      <div style="font:600 26px Manrope;color:{GOLD_L};margin-top:34px;letter-spacing:.08em">📍 Vidhyadhar Nagar, Jaipur</div>
    </div>
    <div style="position:absolute;left:0;right:0;bottom:70px;text-align:center;font:700 22px Manrope;letter-spacing:.24em;color:#8D97AD">SAVE KIJIYE · PARIVAAR KE SAATH SHARE KIJIYE</div>"""
    return page(W, H, "navy", body)

def advance():
    tiers = [("3", "mahine", "30%"), ("6", "mahine", "35%"), ("12", "mahine", "40%")]
    cards = ""
    for i, (n, u, p) in enumerate(tiers):
        hi = i == 2
        bg = "linear-gradient(160deg,#FFFDF7,#F1E7D2)" if not hi else "linear-gradient(160deg,#B07A18,#E6C47E 50%,#B07A18)"
        col = NAVY
        badge = '<div style="position:absolute;top:-22px;left:50%;transform:translateX(-50%);background:#16233F;color:#E6C47E;font:800 18px Manrope;letter-spacing:.2em;padding:10px 20px;border-radius:999px;white-space:nowrap">SABSE ZYADA BACHAT</div>' if hi else ""
        cards += f"""<div style="position:relative;flex:1;border-radius:28px;padding:50px 20px 44px;background:{bg};text-align:center;box-shadow:0 26px 50px rgba(0,0,0,.35)">{badge}
          <div class="serif" style="font-weight:700;font-size:84px;line-height:1;color:{col}">{n}</div>
          <div style="font:700 24px Manrope;letter-spacing:.2em;color:{col};opacity:.75;margin-top:6px">{u.upper()}</div>
          <div style="height:2px;background:{col};opacity:.18;margin:30px 24px"></div>
          <div class="serif" style="font-weight:700;font-size:92px;line-height:1;color:{col}">{p}</div>
          <div style="font:700 24px Manrope;color:{col};opacity:.8;margin-top:8px">bachat</div></div>"""
    body = f"""{brand()}
    <svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">{sparkle(930, 260, 26)}{sparkle(860, 330, 14)}</svg>
    <div style="position:absolute;left:90px;right:90px;top:190px">
      <div style="font:700 24px Manrope;letter-spacing:.3em;color:{GOLD_L}">TLC ADVANCE PLAN</div>
      <div class="serif" style="font-weight:600;font-size:104px;line-height:1.02;margin-top:30px;color:{CREAM}">Pehle se plan.<br><span class="foil" style="font-style:italic">Har baar bachat.</span></div>
      <div style="font:500 34px/1.45 Manrope;color:#C9CFDB;margin-top:34px;max-width:820px">Advance dijiye, poora parivaar use kare — har order par price-list se seedhi bachat.</div>
    </div>
    <div style="position:absolute;left:90px;right:90px;top:700px;display:flex;gap:30px">{cards}</div>
    <div style="position:absolute;left:90px;right:90px;bottom:180px;font:500 24px/1.45 Manrope;color:#8D97AD">Bachat price-list rates par. Rates starting prices hain — kapde aur kaam ke hisaab se badal sakte hain.</div>
    <div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center">
      <div style="font:800 32px Manrope;color:{CREAM}">WhatsApp <span class="foil">95877 65765</span></div>
      <div style="font:600 24px Manrope;color:{GOLD_L}">Free pickup · Vidhyadhar Nagar</div></div>"""
    return page(W, H, "navy", body)

def sherwani():
    body = f"""{brand()}
    <svg style="position:absolute;left:0;top:0" width="{W}" height="{H}">
      <circle cx="540" cy="760" r="400" fill="#22335A" opacity=".5"/>
      {hanger(540, 300, 330)}
      {bandhgala(540, 420, 430)}
      {steam(360, 520)}{steam(700, 600, 2)}
      {sparkle(820, 470, 24)}{sparkle(250, 760, 16)}{sparkle(860, 900, 12)}
    </svg>
    <div style="position:absolute;left:90px;right:90px;top:170px">
      <div style="font:700 24px Manrope;letter-spacing:.3em;color:{GOLD_L}">SHAADI SEASON · STEAM FINISH</div>
    </div>
    <div style="position:absolute;left:0;right:0;bottom:0;height:470px;background:linear-gradient(0deg,{NAVY2} 55%,rgba(14,24,48,0))"></div>
    <div style="position:absolute;left:90px;right:90px;bottom:190px">
      <div class="serif" style="font-weight:600;font-size:92px;line-height:1.02;color:{CREAM}">Crumpled se <span class="foil" style="font-style:italic">sharp.</span></div>
      <div style="font:500 32px/1.45 Manrope;color:#C9CFDB;margin-top:22px">Sherwani · Blazer · Bandhgala — shaadi-ready.<br>Delivery date pickup par commit, usi din ghar par.</div>
    </div>
    <div style="position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center">
      <div style="font:800 30px Manrope;color:{CREAM}">WhatsApp <span class="foil">95877 65765</span></div>
      <div style="font:600 24px Manrope;color:{GOLD_L}">Free pickup · Vidhyadhar Nagar</div></div>"""
    return page(W, H, "navy", body)

# Google images: 1200x900, NO contact details
GW, GH = 1200, 900
def g_families():
    pts = ["Every garment barcode-tagged", "Your care instructions saved", "One account for the whole family", "Free rewash if you're not happy"]
    li = "".join(f'<div style="display:flex;align-items:center;gap:18px;margin-top:22px"><svg width="34" height="34"><circle cx="17" cy="17" r="16" fill="url(#foil)"/><path d="M10 17 l5 5 l10 -11" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg><span style="font:600 30px Manrope;color:#2B3550">{p}</span></div>' for p in pts)
    body = f"""<div class="brand" style="top:56px;left:70px;right:70px"><span>The Laundry Club</span><span class="rule"></span><span style="letter-spacing:.2em;font-weight:600;font-size:18px">Vidhyadhar Nagar · Jaipur</span></div>
    <svg style="position:absolute;left:700px;top:150px" width="460" height="640" viewBox="0 0 620 700">
      <circle cx="310" cy="380" r="280" fill="#E9DFC9"/>{hanger(310, 60, 320)}{shirt(290, 180, 380)}{barcode_tag(330, 340, .95, -12)}</svg>
    <div style="position:absolute;left:70px;top:160px;width:620px">
      <div class="serif" style="font-weight:600;font-size:66px;line-height:1.06;color:{INK}">Why Jaipur families stay with <span class="foil" style="font-style:italic">one dry cleaner</span></div>
      <div style="margin-top:26px">{li}</div>
    </div>
    <div style="position:absolute;left:70px;bottom:56px;font:700 22px Manrope;letter-spacing:.2em;color:{GOLD}">DRY CLEANING · LAUNDRY · STEAM PRESS · FREE PICKUP</div>"""
    return page(GW, GH, "cream", body, "weave", .08)

def g_wedding():
    body = f"""<div class="brand" style="top:56px;left:70px;right:70px"><span>The Laundry Club</span><span class="rule"></span><span style="letter-spacing:.2em;font-weight:600;font-size:18px">Vidhyadhar Nagar · Jaipur</span></div>
    <svg style="position:absolute;left:0;top:0" width="{GW}" height="{GH}">
      <circle cx="880" cy="470" r="300" fill="#22335A" opacity=".55"/>
      {hanger(880, 150, 240)}{bandhgala(880, 245, 300)}{steam(690, 380)}{sparkle(1090, 260, 22)}{sparkle(660, 700, 14)}
    </svg>
    <div style="position:absolute;left:70px;top:180px;width:600px">
      <div style="font:700 22px Manrope;letter-spacing:.3em;color:{GOLD_L}">WEDDING SEASON</div>
      <div class="serif" style="font-weight:600;font-size:74px;line-height:1.04;margin-top:24px;color:{CREAM}">Wedding wear,<br><span class="foil" style="font-style:italic">ready on the date we commit.</span></div>
      <div style="font:500 28px/1.5 Manrope;color:#C9CFDB;margin-top:30px">Lehengas · Sarees · Sherwanis · Blazers<br>Cleaned, steam-finished and packed with care.</div>
    </div>
    <div style="position:absolute;left:70px;bottom:56px;font:700 22px Manrope;letter-spacing:.2em;color:{GOLD_L}">FREE PICKUP &amp; DELIVERY · VIDHYADHAR NAGAR</div>"""
    return page(GW, GH, "navy", body)

PAGES = {
 "c1_cover": (cover(), W, H),
 "c2": (benefit(1, "Har kapde ka<br>apna record", "Pickup par har kapde par barcode tag. Kya aaya, kab aaya, kya kaam hua — sab record mein, delivery tak.", scene_tag()), W, H),
 "c3": (benefit(2, "Aapki instructions<br>yaad rehti hain", "“Papa ki shirt mein halka starch.” Ek baar bataiye — har baar wahi follow hota hai.", scene_note()), W, H),
 "c4": (benefit(3, "Poore parivaar ka<br>ek account", "Sabke orders, advance aur bills — ek hi jagah. Koi parchi, koi confusion nahi.", scene_family()), W, H),
 "c5": (benefit(4, "Kapde zyada<br>chalte hain", "Har baar wahi process, wahi certified products. Rang, fabric aur finish surakshit.", scene_stack()), W, H),
 "c6": (benefit(5, "Free rewash,<br>bina behes", "Kaam pasand na aaye? Kapda wapas dijiye — free rewash. Koi sawaal, koi behes nahi.", scene_rewash()), W, H),
 "c7_cta": (cta(), W, H),
 "advance_plan": (advance(), W, H),
 "sherwani": (sherwani(), W, H),
 "google_families": (g_families(), GW, GH),
 "google_wedding": (g_wedding(), GW, GH),
}

async def main():
    os.makedirs("/tmp/tlc/out", exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        for name, (html, w, h) in PAGES.items():
            pg = await b.new_page(viewport={"width": w, "height": h})
            path = f"/tmp/tlc/out/{name}.html"
            open(path, "w").write(html)
            await pg.goto("file://" + path)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=f"/tmp/tlc/out/{name}.png")
            await pg.close()
        await b.close()

if __name__=="__main__":
    asyncio.run(main())
    print("ok")
