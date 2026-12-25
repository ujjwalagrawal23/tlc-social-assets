# TLC design tools (used by the Friday content task)

Setup in a fresh session:
    mkdir -p /tmp/tlc && cp tools/*.py tools/package.json /tmp/tlc/ && cd /tmp/tlc && npm i @fontsource/fraunces @fontsource/manrope && pip install playwright --break-system-packages
Chrome: /usr/bin/google-chrome (render with --allow-file-access-from-files).

- plan.py — the 6-month content plan (4 Jan – 4 Jul 2027): `plan.W` (26 weeks) and `plan.rows()` (156 posts with date, time, channel, format, headline, caption, Gemini prompt). Week N starts Monday 2027-01-04 + (N-1) weeks.
- build4.py — the lighter navy + gold templates (tip, hero, 6-slide carousel, Google 1200x900). Photos go in /tmp/tlc/photos4hd/<pexels id>.jpg, downloaded at FULL resolution: https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?cs=srgb&fm=jpg&w=3200 (never the small tinysrgb/w=1800 version — it looks blurred). Check sharpness: no soft-focus photos; landscape photos need height >= 1800 px for full-bleed portrait posts. build4 renders at 2x and downsizes for sharp text.. Add the week's photo choices to the JAN dict (same shape), then `python3 build4.py <week numbers>` → /tmp/tlc/out4/wNN_*.jpg.
- Weeks 1–4 (Jan 2027) are already designed in folders 2027-01-04, 2027-01-11, 2027-01-18, 2027-01-25.
