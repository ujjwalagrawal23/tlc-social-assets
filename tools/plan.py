# -*- coding: utf-8 -*-
"""TLC 6-month content plan: 4 Jan – 4 Jul 2027 (26 weeks).
Weekly slots (Asia/Kolkata):
  Mon 7:30 pm  IG+FB single  — Care tip (stock photo)
  Tue 10:00 am Google post A
  Wed 7:30 pm  IG+FB reel    — Gemini video or manager clip
  Fri 10:00 am Google post B
  Fri 7:30 pm  IG+FB carousel — guide (stock cover + text slides)
  Sun 11:00 am IG+FB single  — Hero (Gemini image; stock fallback)
"""
import datetime as dt

BASE_TAGS = "#JaipurDryCleaner #VidhyadharNagar #DryCleaningJaipur #TheLaundryClubJaipur"
CTA = "📍 Vidhyadhar Nagar, Jaipur\n📲 WhatsApp karein 95877 65765 — free pickup"
G_END = ("Every garment is barcode-tagged and tracked, and your delivery date is committed at pickup. "
         "Free pickup and delivery across Vidhyadhar Nagar and nearby areas — tap Call to book.")
REEL_SUFFIX = (" Vertical 9:16, 8 seconds, photorealistic, cinematic, warm soft light, shallow depth of field, "
               "slow smooth camera movement. Only hands visible — no faces, no logos, no readable text.")
HERO_SUFFIX = (" Photorealistic, premium lifestyle photography, warm natural light, soft cream and navy tones with "
               "gold accents, Indian home setting, 3:4 vertical, plenty of clean empty space at the top for a headline. "
               "No text, no logos.")

W = []  # weeks
def wk(theme, tip, reel, car, hero, g1, g2):
    W.append(dict(theme=theme, tip=tip, reel=reel, car=car, hero=hero, g1=g1, g2=g2))

# tip = (headline, accent, body, hook, tag)
# reel = (title, scene, onscreen_lines, hook, tag)
# car = (title, accent, [(h,b)x4], hook, tag)
# hero = (headline, accent, sub, scene, hook, tag)
# g = (opening sentence, detail sentence)

wk("New year wardrobe reset",
   ("Naye saal ki shuruaat,", "saaf wardrobe se.", "Jo pehna nahi, use donate kijiye. Jo rakhna hai, use dry clean karke rakhiye — fabric saalon chalega.", "2027 ka pehla kaam: wardrobe reset. 🧺", "#WardrobeReset"),
   ("Wardrobe reset", "Hands sorting a messy pile of clothes on a bed into neat stacks, then hanging freshly pressed shirts in a tidy wardrobe.", ["Naya saal,", "naya wardrobe.", "Hum sambhaalenge baaki."], "Naya saal, naya wardrobe — aur saaf bhi! ✨", "#NewYearReset"),
   ("Wardrobe reset in 4 steps", "4 steps", [("Sab bahar nikaaliye", "Ek baar poora wardrobe khaali kijiye — tabhi pata chalega kya hai."), ("3 dher banaiye", "Rakhna, donate karna, aur dry clean karwana."), ("Season ke hisaab se lagaiye", "Sardi ke kapde aage, garmi ke peeche."), ("Saaf karke hi wapas rakhiye", "Maile kapde band karne se daag pakke ho jaate hain.")], "Naye saal mein wardrobe ko bhi fresh start dijiye. Save kijiye! 📌", "#ClosetGoals"),
   ("Naya saal,", "nayi shuruaat.", "Har kapda fresh, har din tayyar.", "A bright Indian bedroom on a winter morning, an open wooden wardrobe with neatly hung freshly pressed clothes in cream, navy and maroon, folded sweaters on a shelf, sunlight through sheer curtains.", "Naya saal, fresh kapde, fresh shuruaat. 🌅", "#HappyNewYear2027"),
   ("Start the new year with a fresh wardrobe at The Laundry Club in Vidhyadhar Nagar, Jaipur.", "Our team dry cleans, steam presses and packs suits, sarees, jackets and woollens so everything you keep is ready to wear."),
   ("Winter dry cleaning for coats, jackets and woollens in Vidhyadhar Nagar, Jaipur.", "Heavy coats, blazers and shawls are cleaned gently with certified products that protect colour, softness and shape."))

wk("Makar Sankranti — Jaipur kite festival",
   ("Chhat par patang,", "kapdon par dhool?", "Sankranti ke baad safed kurte aur shawl seedha dry clean mein dijiye — dhool aur manjhe ke nishaan jaldi nikalte hain.", "Sankranti ki masti ke baad kapdon ki fikar humari. 🪁", "#MakarSankranti"),
   ("Sankranti ready", "Hands steam-pressing a crisp white kurta, then folding a pastel shawl beside a colourful paper kite on a table.", ["Patang aapki,", "kurta humara.", "Sankranti ready!"], "Kurta ready, patang ready — bas aap aaiye chhat par! 🪁", "#JaipurKiteFestival"),
   ("Sankranti outfit checklist", "checklist", [("Safed kurta-pyjama", "Sankranti se 2 din pehle dry clean karwa lijiye."), ("Shawl ya jacket", "Chhat par thand hoti hai — garam kapde ready rakhiye."), ("Dhoop ka chashma, topi", "Aur sunscreen bhi mat bhooliye!"), ("Baad mein: dhool ki safai", "Manjhe aur dhool ke nishaan ragdiye mat — humein dijiye.")], "Sankranti ki taiyaari ki checklist — Jaipur style! 🪁", "#SankrantiJaipur"),
   ("Patang udao,", "befikar.", "Kapdon ki fikar humpe chhod dijiye.", "Colourful paper kites and a spool of manjha on a Jaipur rooftop at golden hour, a neatly folded white kurta and a cream shawl on a cane chair, pink city skyline softly blurred in the background.", "Happy Makar Sankranti, Jaipur! 🪁☀️", "#HappyMakarSankranti"),
   ("Get festival-ready for Makar Sankranti with The Laundry Club, Vidhyadhar Nagar, Jaipur.", "We steam press kurtas, clean shawls and jackets, and remove dust and stains after a day on the rooftop."),
   ("Kurta and ethnic wear dry cleaning in Vidhyadhar Nagar, Jaipur.", "Cotton, silk and embroidered kurtas are cleaned with care and steam-finished so they look crisp for every festival."))

wk("Wedding season — bridal & groom wear",
   ("Lehenga ko plastic mein", "band mat kijiye.", "Plastic mein nami fasti hai aur zari kaali padti hai. Cotton ya muslin cover use kijiye.", "Lehenga ki ek galti jo sabse zyada hoti hai… 👗", "#LehengaCare"),
   ("Wedding wear care", "Hands carefully brushing a heavily embroidered maroon lehenga, then sliding it into a breathable cream garment cover on a padded hanger.", ["Shaadi ka joda,", "pura dhyaan.", "Har zari, har kadhai."], "Shaadi ka joda zindagi bhar ki yaad hai — use sahi care dijiye. 💍", "#JaipurWeddings"),
   ("Shaadi ke baad lehenga kaise rakhein", "lehenga", [("Pehle dry clean", "Pasina aur makeup ke daag waqt ke saath pakke ho jaate hain."), ("Cotton cover mein rakhiye", "Plastic mein nami fasti hai — zari kaali pad jaati hai."), ("Fold mein tissue paper", "Kadhai wale hisson ke beech acid-free tissue lagaiye."), ("Har 3–4 mahine hawa", "Nikaal kar halki hawa dijiye, tah badaliye.")], "Shaadi ke baad lehenga ko saalon naya rakhne ke 4 tarike. Save kijiye! 💍", "#BridalCare"),
   ("Aapki shaadi,", "humari zimmedari.", "Lehenga, sherwani — ready on the date we commit.", "An elegant Indian wedding outfit display: a rich maroon and gold embroidered lehenga and an ivory sherwani on padded hangers in a softly lit room with marigold garlands and brass diyas, no people.", "Shaadi season mein aapke joде humari zimmedari. 💛", "#ShaadiSeason"),
   ("Bridal lehenga and sherwani dry cleaning in Vidhyadhar Nagar, Jaipur.", "Heavy embroidery, zari and sequin work are cleaned by hand-checked processes and steam-finished with care."),
   ("Wedding guest outfit dry cleaning in Jaipur.", "Sarees, suits, blazers and gowns are cleaned and pressed so you are ready for every function in the wedding season."))

wk("Formal wear — Republic Day & office",
   ("Suit ko har baar", "dry clean mat karaiye.", "Har 4–5 baar pehenne par dry clean kaafi hai. Beech mein bas steam press — fabric zyada chalega.", "Suit dry clean kab karaayein? Zyaadatar log galti karte hain… 👔", "#SuitCare"),
   ("Crisp formals", "A steam press gliding over a navy suit jacket lapel, then the jacket being buttoned onto a wooden hanger next to crisp white shirts.", ["Pehla impression,", "crisp hona chahiye.", "Formals ready."], "Meeting kal hai? Formals aaj de dijiye. 👔", "#OfficeWear"),
   ("Formal wear ki 4 aadatein", "4 aadatein", [("Do suit, baari-baari", "Ek hi suit roz pehenne se fabric thak jaata hai."), ("Chaude hanger use kijiye", "Kandhe ka shape bana rehta hai."), ("Pocket khaali rakhiye", "Bhaari pocket se fabric latak jaata hai."), ("Steam press beech mein", "Dry clean har 4–5 pehnaai par — beech mein steam.")], "Suit aur blazer zyada chalane ke 4 aasaan tarike. 👔", "#FormalWear"),
   ("Gantantra Diwas", "ki shubhkamnayein.", "Saaf kapde, saaf soch, naya Bharat.", "A crisp white kurta and a neatly folded tricolour stole of saffron, white and green on a wooden table with marigold flowers, soft morning light.", "Happy Republic Day! 🇮🇳 Jai Hind.", "#RepublicDay"),
   ("Suit and blazer dry cleaning in Vidhyadhar Nagar, Jaipur.", "Formal wear is cleaned, steam pressed and returned on hangers so it is ready for office, meetings and events."),
   ("Shirt laundry and steam press service in Jaipur.", "Office shirts are washed, starched to your preference and pressed crisp, with your care instructions saved for every order."))

wk("Stain SOS — wedding food & haldi",
   ("Daag ko ragadiye mat,", "thapthapaiye.", "Ragadne se daag fabric mein aur gehra jaata hai. Saaf kapde se halke se thapthapaiye aur jaldi humein dijiye.", "Kapde par daag lagte hi pehla kaam kya karein? 🤔", "#StainTips"),
   ("Stain SOS", "Close-up of a turmeric-yellow stain on a cream silk kurta being gently dabbed with a white cloth, then the cloth lifting away a cleaner fabric.", ["Haldi ka daag?", "Ghabraiye mat.", "Humein dijiye."], "Haldi, gravy, lipstick — shaadi ke daag humari specialty. ✨", "#StainRemoval"),
   ("Shaadi ke 4 mushkil daag", "4 daag", [("Haldi", "Garam paani mat lagaiye — daag pakka ho jaata hai."), ("Gravy aur tel", "Tissue se tel sokhiye, ragadiye mat."), ("Lipstick", "Paani se phail jaata hai — sukha hi rehne dijiye."), ("Mehendi", "Jitna jaldi dry clean, utna behtar result.")], "Shaadi ke 4 sabse mushkil daag aur unka pehla ilaaj. Save kijiye! 📌", "#StainSOS"),
   ("Daag ki fikar", "chhodiye.", "Masti kijiye — baaki hum sambhaalenge.", "A beautifully set Indian wedding dinner table with brass thalis, colourful dishes and marigolds, a folded silk dupatta resting nearby, warm festive lights, no people.", "Shaadi mein khulke khaaiye — daag ki fikar humari. 🍛", "#ShaadiKhana"),
   ("Expert stain removal for silk, wedding wear and party wear in Vidhyadhar Nagar, Jaipur.", "Food, oil, haldi and makeup stains are treated by type before cleaning, so delicate fabrics stay safe."),
   ("Saree and silk dry cleaning in Jaipur.", "Silk, chiffon and georgette sarees are cleaned gently and pressed by hand to protect colour, zari and drape."))

wk("Vasant Panchami & Valentine's",
   ("Peele kapde", "peele na padein.", "Halke peele aur safed kapde dhoop mein mat sukhaiye — rang udd jaata hai. Chhaon mein sukhaiye.", "Vasant Panchami ke peele kapdon ka khayal kaise rakhein? 🌼", "#VasantPanchami"),
   ("Date night ready", "Hands steam-finishing a deep red dress on a hanger, then placing it in a cover beside a single red rose on a table.", ["Date night?", "Outfit ready.", "Aap bas time pe pahunchiye."], "Valentine's plan ready? Outfit humein de dijiye. ❤️", "#ValentinesDay"),
   ("Party outfit ko kaise sambhaalein", "party outfit", [("Pehenne se pehle steam", "Silvatein ek minute mein gaayab, fabric safe."), ("Perfume pehle lagaiye", "Kapde pehenne se pehle — seedha fabric par nahi."), ("Ghar aakar hawa", "Turant almari mein mat rakhiye."), ("Daag? Jaldi dijiye", "24 ghante ke andar — tabhi best result.")], "Party outfit ko har baar naya dikhane ke 4 tips. ✨", "#PartyWear"),
   ("Pyaar ke rang,", "saaf aur khile.", "Valentine's Day ki shubhkamnayein.", "A romantic still life: a deep red silk saree folded with a single red rose, a small gift box and soft fairy lights on a cream bedsheet.", "Happy Valentine's Day! ❤️", "#LoveIsInTheAir"),
   ("Party wear and dress dry cleaning in Vidhyadhar Nagar, Jaipur.", "Gowns, dresses and sequin outfits are cleaned gently and steam-finished, ready for your celebration."),
   ("Celebrate Vasant Panchami in fresh, bright outfits with The Laundry Club, Jaipur.", "Light-coloured kurtas and sarees are cleaned with colour-safe processes so they stay bright."))

wk("Wash & fold — weekly family laundry",
   ("Weekend ka aadha din", "kapdon mein?", "Har hafte ke kapde kilo ke hisaab se dijiye — dhule, sookhe, tah kiye hue wapas. Weekend aapka.", "Weekend kapde dhone mein jaata hai? 🧺", "#LaundryDay"),
   ("Wash & fold", "Top-down shot of hands folding fresh white towels and colourful t-shirts into perfect neat stacks on a clean table.", ["Dhule.", "Sookhe.", "Tah kiye hue."], "Hafte bhar ke kapde — dhule, sookhe, tah kiye hue. 🧺", "#WashAndFold"),
   ("Wash & fold kaise kaam karta hai", "kaise", [("WhatsApp par pickup", "Ek message — hum ghar se kapde le jaate hain."), ("Kilo ke hisaab se", "Jitna wazan, utna bill. Koi chhupa charge nahi."), ("Rang alag, care alag", "Safed aur rangeen alag dhulte hain."), ("Tah karke delivery", "Seedha almari mein rakhne layak.")], "Wash & fold service — 4 steps mein samjhiye. 🧺", "#LaundryService"),
   ("Weekend aapka,", "kapde humare.", "Family time zyada, laundry kam.", "A relaxed Indian family weekend morning in a sunlit living room: a basket of neatly folded fresh laundry on a sofa, a cup of chai, children's toys softly blurred in the background, no faces visible.", "Weekend family ke saath bitaiye — laundry humpe chhodiye. ☀️", "#FamilyTime"),
   ("Wash and fold laundry service by the kilo in Vidhyadhar Nagar, Jaipur.", "Everyday clothes, towels and bedsheets are washed, dried and neatly folded, with whites and colours washed separately."),
   ("Bedsheet and towel laundry in Jaipur.", "Household linen is washed hygienically and folded fresh, ready to go straight into your cupboard."))

wk("Silk saree care",
   ("Silk saree ko", "hanger par mat latkaiye.", "Bhaari silk hanger par khinch jaati hai. Tah karke rakhiye aur har 2–3 mahine tah badaliye.", "Silk saree ki sabse common galti… 🥻", "#SilkSaree"),
   ("Silk saree care", "Hands gently unfolding a rich Banarasi silk saree with gold zari border, then refolding it with tissue paper between the folds into a muslin cloth bag.", ["Maa ki saree,", "naani ki saree,", "naye jaisi."], "Kuch sarees sirf kapde nahi, yaadein hoti hain. 🥻", "#BanarasiSaree"),
   ("Silk saree ko saalon naya rakhein", "silk saree", [("Ghar par mat dhoiye", "Silk paani mein sikudti hai aur rang chhodti hai."), ("Muslin mein lapetiye", "Plastic nahi — silk ko saans lene dijiye."), ("Tah badaliye", "Har 2–3 mahine — tah ki lakeer mein zari tootati hai."), ("Itr door rakhiye", "Perfume seedha saree par mat lagaiye.")], "Silk saree ko peedhiyon tak naya rakhne ke 4 tarike. Save kijiye! 🥻", "#SareeCare"),
   ("Peedhiyon ki saree,", "humari care.", "Kyunki kuch kapde yaadein hote hain.", "A stack of folded heirloom silk sarees in jewel tones — maroon, emerald, mustard — with gold zari borders on a carved wooden chest, jasmine flowers and a brass lamp, soft window light.", "Naani ki saree, maa ki saree — ab aapki. 💛", "#Heirloom"),
   ("Silk saree dry cleaning in Vidhyadhar Nagar, Jaipur.", "Banarasi, Kanjivaram and other silk sarees are cleaned gently, pressed by hand and folded with care to protect the zari."),
   ("Delicate fabric care in Jaipur.", "Chiffon, georgette, organza and silk are handled with fabric-specific processes so colour and texture stay intact."))

wk("Eid & Shivratri preparations",
   ("Kurta ka starch,", "apni pasand ka.", "Halka, medium ya kadak — ek baar bataiye, har baar wahi. Aapki pasand humare record mein.", "Kurta kadak chahiye ya halka? Bas ek baar bataiye. 👌", "#KurtaStyle"),
   ("Festive ready", "Hands steam-pressing an ivory embroidered kurta, then hanging it next to a pastel sharara set, soft festive fairy lights in the background.", ["Tyohar aapka,", "taiyaari humari.", "Festive ready."], "Tyohar ki taiyaari mein ek kaam kam. ✨", "#FestiveReady"),
   ("Festive outfit taiyaari", "taiyaari", [("1 hafta pehle dijiye", "Rush se pehle — delivery date pickup par hi commit."), ("Daag pehle bataiye", "Kahaan aur kis cheez ka daag hai — result behtar."), ("Kadhai ko ulta karke", "Ghar par press karein toh kapda ulta karke."), ("Pehenne se pehle steam", "Silvatein gaayab, kadhai safe.")], "Tyohar ke kapde time par ready — 4 aasaan steps. ✨", "#FestivePrep"),
   ("Eid Mubarak.", "Khushiyan saaf aur roshan.", "Aapko aur aapke parivaar ko Eid ki dili mubarakbaad.", "A serene festive still life: a crescent-shaped lantern glowing softly, dates in a brass bowl, a folded ivory embroidered kurta and attar bottle on a cream tablecloth, evening light.", "Eid Mubarak! 🌙 Aapko aur aapke parivaar ko dili mubarakbaad.", "#EidMubarak"),
   ("Get your festive outfits ready with The Laundry Club in Vidhyadhar Nagar, Jaipur.", "Kurtas, sherwanis, sharara sets and sarees are cleaned and steam-finished for Eid and the festive season."),
   ("Ethnic wear and embroidered outfit dry cleaning in Jaipur.", "Embroidery, mirror work and zari are protected with gentle cleaning and careful hand finishing."))

wk("Women's Day — a little time back",
   ("Laundry list mein", "ek kaam kam.", "Women's Day par ghar ki sabse busy insaan ko ek tohfa — laundry ki chinta se chhutti.", "Ghar ki CEO ke liye ek chhota sa tohfa. 💐", "#WomensDay"),
   ("Time back", "Hands placing a neatly folded stack of fresh laundry into a basket, then a cup of tea and an open book on a sunny windowsill.", ["Laundry humari,", "time aapka.", "Happy Women's Day."], "Is Women's Day, unhe thoda waqt wapas dijiye. 💐", "#HappyWomensDay"),
   ("Ek hafte mein laundry par kitna time?", "kitna time", [("Chhaantna", "Safed, rangeen, nazuk — 30 minute."), ("Dhona aur sukhana", "Kam se kam 3–4 ghante."), ("Press karna", "Ek shirt = 5 minute. Pure parivaar ka?"), ("Ya phir — humein dijiye", "Ek WhatsApp, free pickup. Time aapka.")], "Laundry mein hafte ke kitne ghante jaate hain? Hisaab lagaiye! ⏱️", "#TimeSaver"),
   ("Unke liye,", "jo sabka khayal rakhti hain.", "Happy Women's Day.", "A calm sunlit Indian home corner: a woman's hands holding a cup of chai, a book and a small vase of fresh flowers on a windowsill, folded laundry neatly stacked beside, face not visible.", "Happy Women's Day to every woman who keeps the home running. 💐", "#InternationalWomensDay"),
   ("Save time on household laundry with The Laundry Club in Vidhyadhar Nagar, Jaipur.", "Wash and fold, dry cleaning and steam press are handled for the whole family with one account."),
   ("Family laundry and dry cleaning service in Jaipur.", "One family account keeps every member's orders, preferences and care instructions in one place."))

wk("Holi preparation",
   ("Holi se pehle", "kapdon par tel.", "Purane kapde pehniye aur halka sa coconut oil laga lijiye — rang kam chipakta hai aur aasaani se nikalta hai.", "Holi se pehle yeh ek trick zaroor aazmaaiye! 🎨", "#HoliTips"),
   ("Holi prep", "Colourful gulal powders in brass bowls on a white cloth, hands folding a white kurta and placing it safely into a cotton bag.", ["Holi ka rang,", "chadhne dijiye.", "Utaarenge hum."], "Holi khulke kheliye — rang utaarna humara kaam. 🎨", "#Holi2027"),
   ("Holi ke liye 4 kapda tips", "4 tips", [("Cotton pehniye", "Synthetic mein rang zyada chipakta hai."), ("Tel lagaiye", "Kapdon aur baalon dono par — rang kam chipakega."), ("Achhe kapde door", "Silk aur kadhai wale kapde band almari mein."), ("Baad mein garam paani nahi", "Thanda paani — garam se rang pakka ho jaata hai.")], "Holi se pehle yeh 4 kapda tips save kar lijiye! 🎨", "#HoliHacks"),
   ("Rang barse,", "fikar nahi.", "Holi ki rang bhari shubhkamnayein.", "Vibrant Holi still life: bowls of pink, yellow, green and blue gulal on a white cotton cloth, marigold petals, a brass pichkari, bright spring daylight, no people.", "Holi hai! 🎨 Rang bhari shubhkamnayein.", "#HappyHoli"),
   ("Prepare for Holi with The Laundry Club, Vidhyadhar Nagar, Jaipur.", "Get your festive clothes cleaned and stored safely before Holi, and bring colour-stained clothes to us after the celebrations."),
   ("Colour stain removal service in Jaipur.", "Holi colours are treated quickly by fabric type to give your clothes the best chance of coming back clean."))

wk("After Holi — colour stain removal",
   ("Holi ka rang?", "24 ghante ke andar.", "Rang jitna purana, utna pakka. Holi ke agle din hi kapde dijiye — result sabse achha.", "Holi ke rang nikalne ka sabse zaroori rule… ⏰", "#AfterHoli"),
   ("Colour gone", "Split-style shot: a white kurta splashed with pink and green Holi colour, then the same kurta clean and bright being folded by hands.", ["Holi ke baad,", "kapde wapas safed.", "Humein dijiye."], "Holi ke rang humein dijiye, safed kurta wapas lijiye. 🤍", "#HoliStains"),
   ("Holi ke baad kya karein, kya nahi", "kya karein", [("Kya karein: jhaadiye", "Sukha gulal pehle jhaad dijiye."), ("Kya karein: thanda paani", "Thande paani mein alag bhigoiye."), ("Kya nahi: bleach", "Rangeen kapdon par bleach kabhi nahi."), ("Kya nahi: dhoop", "Rang wale kapde dhoop mein mat sukhaiye.")], "Holi ke baad kapdon ke liye kya karein, kya nahi. 🎨", "#StainCare"),
   ("Masti ho gayi,", "ab safai humari.", "Holi ke kapde humein dijiye.", "A peaceful after-Holi scene: a wicker basket of colour-splashed white kurtas on a sunlit terrace, traces of pink and green gulal on the floor, soft morning light, no people.", "Holi ke baad ka sabse achha plan: kapde humein dijiye. 😄", "#HoliAftermath"),
   ("Holi colour stain removal in Vidhyadhar Nagar, Jaipur.", "Bring colour-stained clothes within a day or two; each piece is treated by fabric and stain type before cleaning."),
   ("Dry cleaning for whites and delicate fabrics in Jaipur.", "White kurtas, shirts and sarees are cleaned with colour-safe processes to restore brightness."))

wk("Pack away winter wear",
   ("Sardi ke kapde", "maile mat rakhiye.", "Pasina aur khane ke halke daag 8 mahine mein pakke ho jaate hain aur keede lagte hain. Saaf karke hi pack kijiye.", "Sardi ke kapde pack karne se pehle yeh zaroor padhiye! 🧥", "#WinterStorage"),
   ("Pack winter wear", "Hands folding a clean grey wool coat and cream sweaters into a cotton storage box with neem leaves and cedar blocks, lid closing.", ["Sardi gayi.", "Saaf karke pack.", "Agle saal naye jaise."], "Sardi ke kapde agle saal tak naye jaise. 🧥", "#StoreRight"),
   ("Winter wear storage guide", "storage", [("Pehle dry clean", "Maile kapdon mein keede aur daag dono."), ("Cotton box ya bag", "Plastic nahi — wool ko hawa chahiye."), ("Neem ya cedar", "Naphthalene se behtar, kapde mehekte bhi nahi."), ("Coat hanger par", "Bhaari coat chaude hanger par — tah nahi.")], "Sardi ke kapde sahi tarike se pack karne ki guide. Save kijiye! 📌", "#WoolCare"),
   ("Alvida sardi,", "phir milenge.", "Saaf karke pack kijiye, naye jaise paaiye.", "A neat cotton storage box filled with folded cream and grey sweaters and a wool shawl, dried neem leaves and a cedar block on top, soft spring light in a tidy bedroom.", "Sardi ko alvida — kapdon ko sahi tarike se. 🧥", "#GoodbyeWinter"),
   ("Winter wear dry cleaning before storage in Vidhyadhar Nagar, Jaipur.", "Clean coats, jackets, shawls and sweaters before you store them to prevent set-in stains and moth damage."),
   ("Blanket and quilt dry cleaning in Jaipur.", "Winter blankets and quilts are cleaned hygienically before you pack them away for summer."))

wk("Gangaur — Rajasthani festive wear",
   ("Lehariya ka rang", "bana rahe.", "Bandhej aur lehariya pehli baar alag dhoiye ya dry clean karaiye — kachcha rang doosre kapdon par chadh sakta hai.", "Lehariya aur bandhej ka rang kaise bachaayein? 🌸", "#Lehariya"),
   ("Gangaur ready", "Hands draping a bright pink and orange lehariya saree over a padded hanger, then smoothing the pallu, with brass diyas and flowers nearby.", ["Gangaur ki taiyaari,", "rang barkaraar.", "Jaipur ki shaan."], "Gangaur ki sawaari, aur aapka outfit — dono shaandaar! 🌸", "#Gangaur"),
   ("Rajasthani outfits ki care", "Rajasthani", [("Lehariya, bandhej", "Pehli 2–3 dhulaai alag ya dry clean."), ("Gota patti", "Press seedha nahi — kapda ulta karke."), ("Poshak", "Bhaari poshak tah karke, muslin mein."), ("Kundan, kadhai", "Dry clean hi — paani se kaala padta hai.")], "Rajasthani poshak aur sarees ki care — 4 zaroori baatein. 🌸", "#RajasthaniPoshak"),
   ("Gangaur ki", "hardik shubhkamnayein.", "Jaipur ke rang, aapke saath.", "A festive Rajasthani still life: a vibrant pink and orange lehariya saree with gota patti border, brass diyas, marigold and rose petals, a carved jharokha window with warm light, no people.", "Gangaur ki hardik shubhkamnayein, Jaipur! 🌸", "#GangaurFestival"),
   ("Rajasthani ethnic wear dry cleaning in Vidhyadhar Nagar, Jaipur.", "Lehariya, bandhej, gota patti and poshak are cleaned with colour-safe methods and finished by hand."),
   ("Navratri and festive outfit cleaning in Jaipur.", "Get your festive sarees, suits and lehengas cleaned and steam-finished before the celebrations."))

wk("Summer cottons & linens",
   ("Cotton ko", "ulta karke sukhaiye.", "Seedhi dhoop mein rang udd jaata hai. Ulta karke chhaon mein sukhaiye — rang aur fabric dono bache rehenge.", "Garmi mein cotton kapdon ka rang kaise bachaayein? ☀️", "#SummerCare"),
   ("Summer crisp", "Hands steam-pressing a pale blue linen shirt, steam rising, then hanging it beside white cotton kurtas in bright summer light.", ["Garmi aayi,", "cotton crisp.", "Fresh har din."], "Garmi mein bhi crisp aur fresh — cotton humein dijiye. ☀️", "#CottonLove"),
   ("Cotton aur linen care", "cotton", [("Thanda paani", "Garam paani se cotton sikudta hai."), ("Halka starch", "Garmi mein kadak starch chubhta hai — halka rakhiye."), ("Linen ki silvat", "Natural hai — steam press sabse achha."), ("Chhaon mein sukhaiye", "Rang 2 guna zyada chalega.")], "Garmi mein cotton aur linen ki sahi care. Save kijiye! ☀️", "#LinenLove"),
   ("Garmi mein bhi,", "fresh aur crisp.", "Halke kapde, saaf care.", "Bright summer still life: crisp white and pastel cotton kurtas and a linen shirt on wooden hangers by a sunlit window with sheer curtains, a glass of lemonade with mint on a side table.", "Garmi ka swagat, fresh cotton ke saath. ☀️", "#SummerVibes"),
   ("Cotton and linen laundry in Vidhyadhar Nagar, Jaipur.", "Summer cottons and linens are washed in cool water, lightly starched to your preference and pressed crisp."),
   ("Steam press and ironing service in Jaipur.", "Shirts, kurtas and sarees are steam pressed for a crisp finish without damaging delicate fibres."))

wk("Wedding season round two — Akha Teej",
   ("Shaadi se 7 din pehle", "outfit de dijiye.", "Rush mein daag ya fitting ki problem pakad mein nahi aati. Ek hafta pehle dijiye — delivery date pickup par commit.", "Shaadi ke outfit ka sahi time kya hai? 📅", "#WeddingPrep"),
   ("Sherwani ready", "Hands buttoning an ivory sherwani with gold embroidery onto a padded hanger, then adding a maroon stole, warm festive light.", ["Dulhe ka look,", "perfect.", "Har button, har kadhai."], "Dulhe ka look perfect ho — sherwani humein dijiye. 🤵", "#GroomWear"),
   ("Wedding countdown checklist", "countdown", [("15 din pehle", "Saare outfit nikaal kar check kijiye."), ("7 din pehle", "Dry clean ke liye de dijiye."), ("2 din pehle", "Delivery — try karke dekhiye."), ("Shaadi ke baad", "Daag ke saath almari mein nahi — humein dijiye.")], "Shaadi ke outfits ka countdown — 4 steps. Save kijiye! 💍", "#ShaadiCountdown"),
   ("Muhurat aapka,", "taiyaari humari.", "Shaadi ke saare kapde, time par ready.", "An Indian wedding preparation scene: an ivory sherwani, a red bridal lehenga and a pink saree on padded hangers in a bright room decorated with marigold strings and mango leaves, no people.", "Shaadi ka muhurat tay? Kapdon ki taiyaari humari. 💛", "#AkhaTeej"),
   ("Wedding outfit dry cleaning for the Akshaya Tritiya season in Vidhyadhar Nagar, Jaipur.", "Book your sherwani, lehenga and saree cleaning early; your delivery date is fixed at pickup."),
   ("Sherwani and groom wear dry cleaning in Jaipur.", "Sherwanis, bandhgalas and Jodhpuri suits are cleaned and steam-finished with careful attention to embroidery."))

wk("Summer office wear",
   ("Pasine ke peele daag?", "Deodorant check kijiye.", "Aluminium wale deodorant safed shirt par peele daag chhodte hain. Lagaakar sookhne dijiye, phir shirt pehniye.", "Safed shirt ke underarm peele kyun padte hain? 🤔", "#WhiteShirt"),
   ("Fresh formals", "A row of crisp white and light blue office shirts on hangers, hands smoothing a collar with a steam press, bright clean light.", ["Garmi mein bhi,", "office crisp.", "Har din."], "Garmi mein bhi office mein crisp dikhiye. 👔", "#OfficeLook"),
   ("Garmi mein formal wear", "formal wear", [("Breathable fabric", "Cotton aur linen blend chuniye."), ("Har baar dhulaai", "Garmi mein shirt ek baar pehenkar dhoiye."), ("Collar par dhyaan", "Pasine ki lakeer jaldi saaf karaiye."), ("Hafte ka plan", "Ek baar pickup — 5 din ki shirts ready.")], "Garmi mein formals fresh rakhne ke 4 tarike. 👔", "#SummerFormals"),
   ("Monday ka mood,", "crisp shirt se.", "Hafte bhar ki shirts, ek baar mein ready.", "Five crisp pressed office shirts in white, sky blue and pale pink hanging in a neat row on wooden hangers, a leather watch and a coffee cup on a desk in morning light.", "Hafte bhar ki shirts ready — Monday ab aasaan. ☕", "#MondayMotivation"),
   ("Weekly shirt laundry and pressing in Vidhyadhar Nagar, Jaipur.", "Give us your week's office shirts in one pickup; they come back washed, starched to your preference and pressed."),
   ("Collar and sweat stain treatment in Jaipur.", "Yellowing on collars and underarms is treated before washing to keep white shirts bright."))

wk("Mother's Day & Akshaya Tritiya",
   ("Maa ki saree,", "aapki yaad.", "Purani sarees mein nami se daag aur keede lagte hain. Saal mein ek baar dry clean aur nayi tah — saree peedhiyon chalegi.", "Maa ki purani saree ko naya jaisa rakhne ka tarika. 💛", "#MothersDay"),
   ("For Maa", "Hands gently unfolding an old cream silk saree with a faded gold border, then refolding it neatly and tying it in a soft muslin cloth with a jasmine flower.", ["Maa ki saree,", "humari care.", "Yaadein naye jaisi."], "Kuch sarees mein maa ki khushboo hoti hai. 💛", "#HappyMothersDay"),
   ("Maa ke liye 4 chhote tohfe", "tohfe", [("Ek din ki chhutti", "Ghar ka koi kaam unhe mat karne dijiye."), ("Unki pasandeeda saree", "Dry clean karwa kar surprise dijiye."), ("Saath mein chai", "Bina phone ke, sirf baatein."), ("Laundry humpe", "Is hafte ki laundry ka zimma humara.")], "Mother's Day par maa ke liye 4 chhote par khaas tohfe. 💐", "#MaaKeLiye"),
   ("Maa,", "aap hi hamari shaan.", "Happy Mother's Day.", "A tender still life: an old folded cream silk saree with a gold border, a pair of reading glasses, a cup of chai and a small bunch of jasmine on a wooden table in soft morning light, no people.", "Happy Mother's Day, Maa. 💛", "#MothersDay2027"),
   ("Gift your mother a fresh start this Mother's Day with The Laundry Club, Vidhyadhar Nagar, Jaipur.", "Her favourite sarees and suits can be cleaned, pressed and returned folded with care."),
   ("Akshaya Tritiya wedding season dry cleaning in Jaipur.", "Book early for lehengas, sarees and sherwanis; delivery dates are committed at pickup."))

wk("Eid al-Adha & summer travel",
   ("Safar ke liye", "kapde roll kijiye.", "Fold ki jagah roll karne se silvatein kam padti hain aur bag mein jagah bachti hai.", "Travel packing ka yeh hack try kiya hai? 🧳", "#TravelHacks"),
   ("Travel ready", "Hands rolling pressed shirts and kurtas and packing them neatly into an open suitcase, a passport and sunglasses on top.", ["Chhuttiyan aapki,", "packing aasaan.", "Kapde ready."], "Vacation se pehle kapde humein dijiye — packing ready. 🧳", "#VacationMode"),
   ("Vacation packing guide", "packing", [("Pehle dry clean", "Achhe kapde saaf aur press karwa ke le jaaiye."), ("Roll, fold nahi", "Silvatein kam, jagah zyada."), ("Laundry bag alag", "Maile kapde saaf kapdon se door."), ("Wapas aakar", "Poora bag humein dijiye — sab saaf.")], "Vacation packing ki smart guide. Save kijiye! 🧳", "#PackingTips"),
   ("Eid-ul-Adha", "Mubarak.", "Aapko aur aapke parivaar ko dili mubarakbaad.", "A serene festive still life: a softly glowing lantern, a brass tray with sweets and dates, a folded white embroidered kurta and a prayer cap on a cream cloth, warm evening light, no people.", "Eid-ul-Adha Mubarak! 🌙", "#EidAlAdha"),
   ("Pre-travel and post-trip laundry in Vidhyadhar Nagar, Jaipur.", "Get your holiday outfits cleaned and pressed before you leave, and hand us the whole bag when you are back."),
   ("Eid outfit dry cleaning in Jaipur.", "Kurtas, sherwanis and festive outfits are cleaned and steam-finished for Eid-ul-Adha."))

wk("Vacation home — post-trip laundry",
   ("Chhuttiyon ke baad", "bag mat rakhiye.", "Bag mein band maile kapdon se badboo aur fungus lagti hai. Wapas aate hi kapde alag kijiye.", "Vacation se lautkar sabse pehla kaam kya? 🧳", "#BackFromVacation"),
   ("Post-trip", "An open suitcase full of crumpled holiday clothes, hands lifting them into a laundry bag, then a neat stack of fresh folded clothes on a bed.", ["Trip khatam,", "laundry ka pahaad?", "Humein dijiye."], "Trip ki yaadein rakhiye, laundry ka pahaad humein dijiye. 🏔️", "#TravelLaundry"),
   ("Trip ke baad laundry plan", "plan", [("Sab nikaaliye", "Bag mein kuch bhi band mat chhodiye."), ("Daag alag", "Daag wale kapde pehle alag kijiye."), ("Swimwear jaldi", "Chlorine aur namak fabric khaate hain."), ("Baaki humein", "Ek WhatsApp — free pickup.")], "Trip ke baad laundry ka aasaan plan. 🧳", "#LaundryPlan"),
   ("Yaadein aapki,", "laundry humari.", "Chhuttiyon ke baad ki thakaan, humpe chhodiye.", "A sunlit Indian bedroom after a holiday: an open suitcase, a straw hat, seashells and a camera on the bed beside a neat stack of fresh folded clothes, bright cheerful light, no people.", "Chhuttiyon ki yaadein aapki, laundry humari. ☀️", "#HolidayMemories"),
   ("Post-vacation laundry service in Vidhyadhar Nagar, Jaipur.", "Hand over your whole travel bag; clothes are sorted, washed or dry cleaned and returned folded."),
   ("Wash and fold by the kilo in Jaipur.", "Holiday clothes, towels and swimwear are washed with care, dried and neatly folded."))

wk("Summer whites & sweat care",
   ("Safed kapde", "safed kaise rahein?", "Safed kapde rangeen ke saath kabhi mat dhoiye, aur pasina sookhne se pehle dhoiye — peelapan nahi aayega.", "Safed kapde peele kyun padte hain? Jawab yahan hai. 🤍", "#WhitesCare"),
   ("Bright whites", "Hands lifting a bright white kurta from a stack of pristine white shirts and linens, sunlight making them glow.", ["Safed matlab,", "ekdum safed.", "Garmi mein bhi."], "Safed kapde, ekdum safed — garmi mein bhi. 🤍", "#BrightWhites"),
   ("Safed kapdon ke 4 dushman", "4 dushman", [("Pasina", "Sookhne se pehle dhoiye."), ("Rangeen kapde", "Saath dhone se halka neela-gulaabi rang."), ("Zyada detergent", "Fabric mein reh kar peela padta hai."), ("Kadi dhoop", "Lagaataar dhoop se fabric kamzor.")], "Safed kapdon ke 4 dushman — aur unse bachne ke tarike. 🤍", "#WhiteClothes"),
   ("Garmi ki dhoop,", "safed kapdon ki chamak.", "Har safed kapda, ekdum fresh.", "Crisp white cotton kurtas, shirts and a white linen saree on wooden hangers in a bright airy room with white curtains moving in a summer breeze, a potted green plant.", "Garmi mein safed ki chamak barkaraar. 🤍", "#SummerWhites"),
   ("White clothes cleaning and brightening in Vidhyadhar Nagar, Jaipur.", "Whites are washed separately with fabric-safe processes to remove sweat marks and yellowing."),
   ("Kurta pyjama laundry and pressing in Jaipur.", "Cotton kurtas and pyjamas are washed, lightly starched and pressed crisp for summer."))

wk("Dry clean vs wash — fabric guide",
   ("Care label", "padhna seekhiye.", "Hath wala nishaan = haath se dhoiye. Gola = dry clean. Cross wala gola = dry clean bhi nahi. Ek nazar, kapda safe.", "Kapde ke label ke nishaan ka matlab jaante hain? 🏷️", "#CareLabel"),
   ("Label decoded", "Close-up of hands turning a garment's care label towards the camera, then sorting clothes into two baskets marked by colour, one for washing and one for dry cleaning.", ["Wash karein", "ya dry clean?", "Hum bataayenge."], "Wash karein ya dry clean? Confusion khatam. 🏷️", "#FabricGuide"),
   ("Kaunsa kapda kaise saaf karein", "kaise", [("Ghar par wash", "Cotton t-shirt, towel, bedsheet, jeans."), ("Dry clean", "Silk, wool, suit, kadhai wale kapde."), ("Dono ho sakte", "Linen, polyester blend — label dekhiye."), ("Shak ho toh", "Humse poochhiye — WhatsApp par photo bhejiye.")], "Kaunsa kapda wash, kaunsa dry clean — poori guide. Save kijiye! 📌", "#LaundryGuide"),
   ("Har kapde ki", "apni zaroorat.", "Hum jaante hain kaunse kapde ko kya chahiye.", "An organised flat-lay of different fabrics — silk saree, wool blazer, cotton shirt, denim and linen — neatly arranged on a cream table with care labels visible but unreadable, soft daylight.", "Har fabric ki apni zubaan — hum samajhte hain. 🧵", "#FabricCare"),
   ("Expert fabric care advice and dry cleaning in Vidhyadhar Nagar, Jaipur.", "Not sure whether to wash or dry clean? Our team checks every garment's fabric and label before choosing the process."),
   ("Dry cleaning and laundry in one place in Jaipur.", "Dry cleaning, wash and fold and steam press are all handled together with one pickup."))

wk("Summer party wear — silk & chiffon",
   ("Chiffon ko", "kabhi nichodiye mat.", "Nichodne se chiffon aur georgette ke dhaage khinch jaate hain. Dry clean sabse safe.", "Chiffon saree ki care mein sabse badi galti… 🥻", "#ChiffonCare"),
   ("Party ready", "Hands steam-finishing a flowing pastel chiffon saree on a mannequin-free hanger, the fabric floating gently, evening fairy lights behind.", ["Party aaj raat?", "Outfit ready.", "Bas aap aaiye."], "Summer party ka outfit humein dijiye — ready by evening plan. ✨", "#SummerParty"),
   ("Nazuk fabrics ki care", "nazuk", [("Chiffon, georgette", "Nichodiye mat — dry clean safe."), ("Organza", "Press karte waqt kapda beech mein."), ("Sequin", "Ulta karke rakhiye, hanger nahi."), ("Net", "Tah mein tissue — atakta nahi.")], "Nazuk fabrics ki care — 4 zaroori tips. ✨", "#DelicateFabrics"),
   ("Shaam ki party,", "outfit perfect.", "Nazuk kapdon ko nazuk care.", "An elegant evening still life: a pastel chiffon saree and a sequin dupatta draped over a velvet chair, a small clutch and jhumkas on a side table, warm golden fairy lights, no people.", "Shaam ki party, aur aapka outfit — dono perfect. ✨", "#PartyNight"),
   ("Party wear and delicate fabric dry cleaning in Vidhyadhar Nagar, Jaipur.", "Chiffon, georgette, organza and sequin outfits are cleaned gently and finished by hand."),
   ("Designer wear dry cleaning in Jaipur.", "Designer outfits are inspected before cleaning and treated with methods suited to their fabric and embellishment."))

wk("Father's Day",
   ("Papa ki shirt,", "unka starch.", "Papa ko kadak starch pasand hai? Ek baar bataiye — har baar wahi. Unki pasand humare record mein.", "Papa ki shirt bilkul unke style mein. 👔", "#FathersDay"),
   ("For Papa", "Hands carefully pressing a crisp white shirt collar, then placing it on a hanger next to a folded handkerchief and a classic wristwatch.", ["Papa ka style,", "humari care.", "Happy Father's Day."], "Papa ka style, bilkul waisa jaisa unhe pasand hai. 👔", "#HappyFathersDay"),
   ("Papa ke liye 4 chhote tohfe", "tohfe", [("Unki pasandeeda shirt", "Press karwa kar surprise."), ("Purana blazer", "Dry clean karwa kar phir se naya."), ("Ek shaam saath", "Unki pasand ki jagah, unki pasand ka khana."), ("Laundry ki chinta khatam", "Unke kapde ab humari zimmedari.")], "Father's Day par papa ke liye 4 chhote tohfe. 💙", "#PapaKeLiye"),
   ("Papa,", "aapka style, aapki pehchaan.", "Happy Father's Day.", "A warm still life: a crisp white shirt on a wooden hanger, a classic leather wristwatch, reading glasses and a folded newspaper next to a cup of tea on a wooden table, morning light, no people.", "Happy Father's Day, Papa. 💙", "#FathersDay2027"),
   ("Father's Day gift idea from The Laundry Club, Vidhyadhar Nagar, Jaipur.", "Get Papa's favourite shirts, suits and kurtas cleaned and pressed exactly the way he likes them."),
   ("Men's formal and ethnic wear dry cleaning in Jaipur.", "Shirts, suits, kurtas and bandhgalas are cleaned and pressed with your saved preferences."))

wk("Monsoon prep",
   ("Baarish mein badboo?", "Kapde poore sukhaiye.", "Aadhe sookhe kapde almari mein rakhne se fungus aur badboo aati hai. Pankhe mein poora sukhaiye.", "Baarish mein kapdon ki badboo se kaise bachein? 🌧️", "#MonsoonCare"),
   ("Monsoon ready", "Rain falling outside a window, hands placing fresh dry folded clothes with small cloth sachets of camphor into a wardrobe shelf.", ["Baarish aayi,", "kapde sukhe.", "Fresh har din."], "Baarish mein bhi kapde sukhe aur fresh. 🌧️", "#Monsoon2027"),
   ("Monsoon wardrobe guide", "monsoon", [("Kapoor ya silica", "Almari mein nami sokhne ke liye."), ("Leather alag", "Nami se fungus — hawa wali jagah."), ("Silk aur wool", "Monsoon se pehle dry clean karke pack."), ("Geele kapde nahi", "Almari mein kabhi aadhe sookhe kapde nahi.")], "Monsoon mein wardrobe ko fungus se bachaane ki guide. 🌧️", "#WardrobeCare"),
   ("Baarish ka mausam,", "kapde befikar.", "Monsoon mein bhi fresh, sukhe, saaf.", "A cosy monsoon scene: rain streaking a window, a neat open wardrobe with fresh folded clothes and small cloth camphor sachets, a cup of chai and a lit candle on the sill, soft grey light.", "Monsoon aaya — kapdon ki fikar humari. 🌧️", "#MonsoonVibes"),
   ("Monsoon laundry and dry cleaning in Vidhyadhar Nagar, Jaipur.", "When clothes will not dry at home, we wash, dry and fold them fresh, and clean silks and woollens before storage."),
   ("Mould and musty smell treatment for clothes in Jaipur.", "Damp-smelling clothes are cleaned and dried properly to remove odour and protect the fabric."))

wk("School reopening — uniforms",
   ("Naya session,", "uniform crisp.", "Uniform hafte mein 2 set rakhiye — ek dhulaai mein, ek pehenne mein. Kadak press, achhi shuruaat.", "School khulne wale hain — uniform ready? 🎒", "#BackToSchool"),
   ("Uniform ready", "Hands pressing a white school shirt and navy pleated skirt, then folding a tie and placing it beside a school bag and shoes.", ["School ka pehla din,", "uniform perfect.", "Taiyaari humari."], "School ka pehla din — uniform ekdum crisp. 🎒", "#SchoolUniform"),
   ("Uniform care ke 4 tips", "uniform", [("2 set zaroori", "Ek dhulaai mein, ek pehenne mein."), ("Safed shirt alag", "Rangeen kapdon ke saath nahi."), ("Kadak collar", "Halka starch — din bhar crisp."), ("Hafte ka pickup", "Har Somvaar uniform ready.")], "School uniform ko saal bhar naya rakhne ke 4 tips. 🎒", "#ParentHacks"),
   ("Naya saal,", "nayi class.", "Bachchon ki taiyaari, humari zimmedari.", "A bright back-to-school still life: a neatly pressed white school shirt and navy uniform on a hanger, a new school bag, polished black shoes, books and colour pencils on a wooden desk, morning light, no people.", "Naye session ki shubhkamnayein! 🎒", "#NewSession"),
   ("School uniform laundry and pressing in Vidhyadhar Nagar, Jaipur.", "Uniforms are washed, starched to your preference and pressed crisp, with weekly pickup for busy families."),
   ("Monsoon-ready family laundry service in Jaipur.", "Wash and fold, dry cleaning and steam press for the whole family, handled with one pickup."))

assert len(W) == 26, len(W)

START = dt.date(2027, 1, 4)  # Monday
ADV = ("TLC Advance Plan: 3 mahine 30%, 6 mahine 35%, 12 mahine 40% bachat price-list rates par. "
       "Poore parivaar ke orders ek account mein.")

def ig_caption(hook, body, tag):
    return f"{hook}\n\n{body}\n\n{CTA}\n\n{BASE_TAGS} {tag}"

def g_text(g):
    return f"{g[0]} {g[1]} {G_END}"

def rows():
    out = []
    for i, w in enumerate(W):
        mon = START + dt.timedelta(weeks=i)
        d = lambda n: mon + dt.timedelta(days=n)
        t = w["tip"]; r = w["reel"]; c = w["car"]; h = w["hero"]
        car_body = "\n".join(f"{n+1}️⃣ {s[0]} — {s[1]}" for n, s in enumerate(c[2]))
        if i % 4 == 3:  # once a month: Advance Plan line in the carousel caption
            car_body += "\n\n💡 " + ADV
        out += [
            dict(week=i+1, date=d(0), time="7:30 pm", channel="Instagram + Facebook", format="Single (tip)", pillar="Expert care",
                 theme=w["theme"], headline=f"{t[0]} {t[1]}", caption=ig_caption(t[3], t[2], t[4]), image="Stock photo (Pexels)", prompt="", key=f"w{i+1:02d}_tip"),
            dict(week=i+1, date=d(1), time="10:00 am", channel="Google Business", format="Update + Call button", pillar="Local search",
                 theme=w["theme"], headline=w["g1"][0], caption=g_text(w["g1"]), image="Stock photo, no contact details", prompt="", key=f"w{i+1:02d}_g1"),
            dict(week=i+1, date=d(2), time="7:30 pm", channel="Instagram + Facebook", format="Reel (15 s)", pillar="Behind the process",
                 theme=w["theme"], headline=" / ".join(r[2]), caption=ig_caption(r[3], "Har kapda barcode-tagged · Delivery date pickup par commit · Pasand na aaye? Free rewash", r[4]),
                 image="Gemini video (or manager clip) + design tool", prompt=r[1] + REEL_SUFFIX, key=f"w{i+1:02d}_reel"),
            dict(week=i+1, date=d(4), time="10:00 am", channel="Google Business", format="Update + Call button", pillar="Local search",
                 theme=w["theme"], headline=w["g2"][0], caption=g_text(w["g2"]), image="Stock photo, no contact details", prompt="", key=f"w{i+1:02d}_g2"),
            dict(week=i+1, date=d(4), time="7:30 pm", channel="Instagram + Facebook", format="Carousel (6 slides)", pillar="Expert care",
                 theme=w["theme"], headline=c[0], caption=ig_caption(c[3], car_body, c[4]), image="Stock cover + designed slides", prompt="", key=f"w{i+1:02d}_car"),
            dict(week=i+1, date=d(6), time="11:00 am", channel="Instagram + Facebook", format="Single (hero)", pillar="Jaipur life & seasons",
                 theme=w["theme"], headline=f"{h[0]} {h[1]}", caption=ig_caption(h[4], h[2], h[5]), image="Gemini image (stock fallback)", prompt=h[3] + HERO_SUFFIX, key=f"w{i+1:02d}_hero"),
        ]
    return out

if __name__ == "__main__":
    rs = rows()
    print(len(rs), rs[0]["date"], rs[-1]["date"])
    import collections
    # hashtag check
    for r in rs:
        if "Instagram" in r["channel"]:
            assert r["caption"].count("#") == 5, r["key"]
        else:
            assert "#" not in r["caption"] and "95877" not in r["caption"], r["key"]
    print("checks ok")
