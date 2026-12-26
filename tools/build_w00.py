import sys, asyncio; sys.path.insert(0,'/tmp/tlc')
import build4 as b, plan
from build import W, H, GW, GH
ph=b.ph
tipd=("Sequin outfit ko", "hanger par nahi.", "Bhaari sequin hanger par khinch jaati hai. Ulta karke tah kijiye, beech mein tissue rakhiye.")
hero=("Naya saal mubarak.", "2027, saaf aur roshan.", "The Laundry Club parivaar ki taraf se shubhkamnayein.")
car=("Naye saal ke 4 kapda resolutions","4 kapda resolutions",[("Ek dry cleaner, ek record","Har baar naya dry cleaner = har baar nayi shuruaat. Ek chuniye, record banne dijiye."),("Daag? 24 ghante mein","Jitna purana daag, utna pakka. Jaldi dijiye, behtar result."),("Label padhiye","Dry clean, hand wash ya machine — label ek nazar mein bata deta hai."),("Season ke baad, saaf karke pack","Maile kapde band karne se daag aur keede dono lagte hain.")])
pages={
 "w00_tip":(b.tip(tipd,ph("6276048"),"center"),W,H),
 "w00_hero":(b.hero(hero,ph("1382177"),"center 70%"),W,H),
 "w00_car1":(b.car_cover(car,ph("6461393"),"center 80%"),W,H),
 "w00_car6":(b.car_cta(),W,H),
 "w00_g1":(b.google(("Party season over?","Refresh it all."),["Party wear & sequins","Suits & sarees","Stains treated first"],ph("6461401"),"center","YEAR-END REFRESH"),GW,GH),
 "w00_g2":(b.google(("Blankets & quilts,","fresh and clean."),["Blankets & quilts","Shawls & throws","Hygienic cleaning"],ph("12440893"),"center","WINTER BEDDING"),GW,GH),
}
for n,s in enumerate(car[2]): pages[f"w00_car{n+2}"]=(b.car_slide(n+1,4,s),W,H)
asyncio.run(b.render(pages)); print(len(pages))
