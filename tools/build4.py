# New lighter navy + gold look (Jan 2027 onward)
import asyncio, os, sys
sys.path.insert(0, "/tmp/tlc")
from build import page, NAVY, NAVY2, GOLD, GOLD_L, CREAM, INK, W, H, GW, GH
import plan
from playwright.async_api import async_playwright

P = "file:///tmp/tlc/photos4hd/"
def ph(i): return f"{P}{i}.jpg"
OUT = "/tmp/tlc/out4"
WA = '<svg width="30" height="30" viewBox="0 0 24 24"><path fill="#E6C47E" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l2 .9c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>'

FOILD = 'background:linear-gradient(120deg,#7A4E08,#B8892E 35%,#8F600C 55%,#C79A45 75%,#7A4E08);-webkit-background-clip:text;background-clip:text;color:transparent'
def wordmark(color=GOLD, right=""):
    r = f'<span style="letter-spacing:.2em;font-weight:600;font-size:18px">{right}</span>' if right else ""
    return (f'<div style="position:absolute;top:64px;left:80px;right:80px;display:flex;align-items:center;gap:24px;'
            f'font:800 22px Manrope;letter-spacing:.36em;color:{color}"><span>THE LAUNDRY CLUB</span>'
            f'<span style="flex:1;height:1px;background:{color};opacity:.4"></span>{r}</div>')

def strip():
    return (f'<div style="position:absolute;left:0;right:0;bottom:0;height:112px;background:{NAVY};display:flex;align-items:center;'
            f'justify-content:space-between;padding:0 80px;font:700 27px Manrope;color:{CREAM}">'
            f'<span style="display:flex;align-items:center;gap:14px">{WA} WhatsApp <span class="foil" style="font-weight:800">95877 65765</span> · Free pickup</span>'
            f'<span style="color:{GOLD_L};font-weight:600;font-size:24px">📍 Vidhyadhar Nagar, Jaipur</span></div>')

def label(t):
    return f'<div style="display:inline-block;font:800 21px Manrope;letter-spacing:.28em;color:{GOLD};border:1.5px solid {GOLD};border-radius:999px;padding:10px 22px">{t}</div>'

# ---------- Tip single: photo card on cream ----------
def tip(t, img, pos="center"):
    head, acc, body = t[0], t[1], t[2]
    b = f"""{wordmark()}
    <div style="position:absolute;left:80px;right:80px;top:130px;height:690px;border-radius:34px;overflow:hidden;box-shadow:0 30px 60px rgba(22,35,63,.20)">
      <div style="position:absolute;inset:0;background:url({img}) {pos}/cover no-repeat"></div></div>
    <div style="position:absolute;left:80px;right:80px;top:868px">
      {label("CARE TIP")}
      <div class="serif" style="font-weight:600;font-size:74px;line-height:1.04;color:{INK};margin-top:26px">{head}<br><span style="font-style:italic;{FOILD}">{acc}</span></div>
      <div style="font:500 32px/1.45 Manrope;color:#4A5468;margin-top:22px;max-width:900px">{body}</div>
    </div>{strip()}"""
    return page(W, H, "cream", b, "weave", .06)

# ---------- Hero single: full photo, light cream top ----------
def hero(h, img, pos="center"):
    head, acc, sub = h[0], h[1], h[2]
    ov = f"linear-gradient(180deg, rgba(246,242,233,.98) 0%, rgba(246,242,233,.95) 26%, rgba(246,242,233,.7) 36%, rgba(246,242,233,0) 50%)"
    b = f"""<div style="position:absolute;inset:0 0 112px 0;background:url({img}) {pos}/cover no-repeat"></div>
    <div style="position:absolute;inset:0 0 112px 0;background:{ov}"></div>
    {wordmark()}
    <div style="position:absolute;left:80px;right:80px;top:150px;text-align:center">
      <div class="serif" style="font-weight:600;font-size:96px;line-height:1.02;color:{INK}">{head}<br><span style="font-style:italic;{FOILD}">{acc}</span></div>
      <div style="font:500 32px/1.4 Manrope;color:#3D475C;margin-top:22px">{sub}</div>
    </div>{strip()}"""
    return page(W, H, "cream", b, "grain", .04)

# ---------- Carousel ----------
def car_cover(c, img, pos="center", n=6):
    ov = f"linear-gradient(180deg, rgba(246,242,233,.97) 0%, rgba(246,242,233,.9) 30%, rgba(246,242,233,.4) 46%, rgba(246,242,233,0) 60%)"
    b = f"""<div style="position:absolute;inset:0;background:url({img}) {pos}/cover no-repeat"></div>
    <div style="position:absolute;inset:0;background:{ov}"></div>
    {wordmark()}
    <div style="position:absolute;left:80px;right:80px;top:150px">
      {label("SAVE KIJIYE · GUIDE")}
      <div class="serif" style="font-weight:600;font-size:92px;line-height:1.02;color:{INK};margin-top:26px">{c[0].replace(c[1], f'<span style="font-style:italic;{FOILD}">{c[1]}</span>')}</div>
    </div>
    <div style="position:absolute;right:80px;bottom:70px;background:{NAVY};color:{CREAM};font:800 24px Manrope;letter-spacing:.2em;padding:18px 30px;border-radius:999px">SWIPE  →</div>"""
    return page(W, H, "cream", b, "grain", .04)

def car_slide(i, total, s):
    h, body = s
    b = f"""{wordmark(right=f"{i} / {total}")}
    <div class="serif" style="position:absolute;left:62px;top:170px;font-weight:700;font-size:460px;line-height:1;color:{GOLD};opacity:.13">{i}</div>
    <div style="position:absolute;left:80px;right:80px;top:640px">
      <div style="width:110px;height:5px;background:linear-gradient(90deg,#A6700E,#E6C47E);margin-bottom:42px"></div>
      <div class="serif" style="font-weight:600;font-size:96px;line-height:1.04;color:{INK}">{h}</div>
      <div style="font:500 44px/1.5 Manrope;color:#4A5468;margin-top:34px;max-width:900px">{body}</div>
    </div>
    <div style="position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;font:800 22px Manrope;letter-spacing:.2em;color:{GOLD}">
      <span>THE LAUNDRY CLUB</span><span>SWIPE  →</span></div>"""
    return page(W, H, "cream", b, "weave", .06)

def car_cta():
    b = f"""{wordmark(GOLD_L)}
    <div style="position:absolute;left:80px;right:80px;top:330px;text-align:center">
      <div style="font:800 24px Manrope;letter-spacing:.3em;color:{GOLD_L}">4 SAAL · JAIPUR KI FAMILIES KA BHAROSA</div>
      <div class="serif" style="font-weight:600;font-size:100px;line-height:1.04;margin-top:40px;color:{CREAM}">Aapke parivaar ka<br><span class="foil" style="font-style:italic">apna dry cleaner.</span></div>
      <div style="font:500 34px/1.6 Manrope;color:#D3D8E2;margin-top:44px">Har kapda barcode-tagged · Care instructions saved<br>Delivery date pickup par commit · Free rewash</div>
      <div class="pill" style="margin-top:64px;background:linear-gradient(120deg,#B07A18,#E6C47E 45%,#B07A18);color:{NAVY}">WhatsApp 95877 65765 · Free pickup</div>
      <div style="font:600 27px Manrope;color:{GOLD_L};margin-top:34px">📍 Vidhyadhar Nagar, Jaipur</div>
    </div>"""
    return page(W, H, "navy", b, "grain", .05)

# ---------- Google 1200x900, no contact details ----------
def google(title, sub_pts, img, pos="center", kicker=""):
    li = "".join(f'<div style="display:flex;align-items:center;gap:18px;margin-top:22px"><svg width="30" height="30"><circle cx="15" cy="15" r="14" fill="url(#foil)"/><path d="M8 15 l5 5 l9 -10" stroke="#fff" stroke-width="3.2" fill="none" stroke-linecap="round"/></svg><span style="font:600 32px Manrope;color:#2B3550">{p}</span></div>' for p in sub_pts)
    t1, t2 = title
    b = f"""<div style="position:absolute;right:0;top:0;bottom:0;width:560px;background:url({img}) {pos}/cover no-repeat"></div>
    <div style="position:absolute;right:0;top:0;bottom:0;width:560px;background:linear-gradient(90deg,{CREAM} 0%,rgba(246,242,233,.55) 14%,rgba(246,242,233,0) 40%)"></div>
    <div style="position:absolute;top:56px;left:70px;font:800 20px Manrope;letter-spacing:.36em;color:{GOLD}">THE LAUNDRY CLUB</div>
    <div style="position:absolute;left:70px;top:150px;width:590px">
      <div style="font:800 20px Manrope;letter-spacing:.28em;color:{GOLD}">{kicker}</div>
      <div class="serif" style="font-weight:600;font-size:74px;line-height:1.05;color:{INK};margin-top:18px">{t1} <span style="font-style:italic;{FOILD}">{t2}</span></div>
      <div style="margin-top:14px">{li}</div>
    </div>
    <div style="position:absolute;left:70px;bottom:52px;font:800 19px Manrope;letter-spacing:.2em;color:{GOLD}">VIDHYADHAR NAGAR · JAIPUR</div>"""
    return page(GW, GH, "cream", b, "weave", .06)

# ---------- January assignments ----------
JAN = {
 1: dict(tip=("40475239","center 55%"), car=("35009501","center 60%"), hero=("8893908","center 70%"),
         g1=("12945027","center", "NEW YEAR", ("Start fresh,", "wardrobe ready."), ["Suits & blazers", "Sarees & ethnic wear", "Coats & woollens"]),
         g2=("16008693","center", "WINTER CARE", ("Coats & jackets,", "cleaned gently."), ["Coats & overcoats", "Blazers & jackets", "Shawls & stoles"])),
 2: dict(tip=("40341347","center 75%"), car=("3942545","center 40%"), hero=("36588081","center"),
         g1=("41335345","center", "MAKAR SANKRANTI", ("Festival-ready", "for the rooftop."), ["Kurtas steam pressed", "Shawls & jackets cleaned", "Dust & stains removed"]),
         g2=("4440572","center", "ETHNIC WEAR", ("Kurtas, crisp", "every time."), ["Cotton & silk kurtas", "Embroidered pieces", "Starch as you like"])),
 3: dict(tip=("33101418","center"), car=("6387638","center"), hero=("40954387","center 40%"),
         g1=("37396070","center 35%", "WEDDING SEASON", ("Bridal wear,", "handled with care."), ["Lehengas & sarees", "Sherwanis", "Zari & embroidery safe"]),
         g2=("39820649","center", "WEDDING GUESTS", ("Every function,", "outfit ready."), ["Sarees & suits", "Blazers & gowns", "Delivery date committed"])),
 4: dict(tip=("40479985","center 40%"), car=("31492553","center"), hero=("12699777","30% center"),
         g1=("13160289","center 55%", "FORMAL WEAR", ("Suits that look", "sharp."), ["Suits & blazers", "Steam pressed", "Returned on hangers"]),
         g2=("8306364","center", "OFFICE SHIRTS", ("Crisp shirts,", "every week."), ["Washed & pressed", "Starch as you like", "Preferences saved"])),
}

def pages_for(week):
    w = plan.W[week-1]; a = JAN[week]; k = f"w{week:02d}"
    out = {
      f"{k}_tip": (tip(w["tip"], ph(a["tip"][0]), a["tip"][1]), W, H),
      f"{k}_hero": (hero(w["hero"], ph(a["hero"][0]), a["hero"][1]), W, H),
      f"{k}_car1": (car_cover(w["car"], ph(a["car"][0]), a["car"][1]), W, H),
      f"{k}_car6": (car_cta(), W, H),
    }
    for n, s in enumerate(w["car"][2]):
        out[f"{k}_car{n+2}"] = (car_slide(n+1, 4, s), W, H)
    for g in ("g1", "g2"):
        img, pos, kick, title, pts = a[g]
        out[f"{k}_{g}"] = (google(title, pts, ph(img), pos, kick), GW, GH)
    return out

async def render(pages):
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        for name, (html, w, h) in pages.items():
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=2)
            path = f"{OUT}/{name}.html"; open(path, "w").write(html)
            await pg.goto("file://" + path); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
            await pg.screenshot(path=f"{OUT}/{name}@2x.png", type="png"); await pg.close()
            from PIL import Image
            im = Image.open(f"{OUT}/{name}@2x.png").convert("RGB").resize((w, h), Image.LANCZOS)
            im.save(f"{OUT}/{name}.jpg", quality=95, subsampling=0); os.remove(f"{OUT}/{name}@2x.png")
        await b.close()

if __name__ == "__main__":
    weeks = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4]
    allp = {}
    for wkn in weeks: allp.update(pages_for(wkn))
    asyncio.run(render(allp)); print("rendered", len(allp))
