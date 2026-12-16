# Teaser — 5-Day Paste Plan (free tier, ~5 clips/day)

22 shots over 5 days. Shots grouped by character each day so you lock ONE
look/seed per session and reuse it — this is the #1 fix for face drift on
free tools. Paste the prompt, generate, download as `veo/clips/<ID>.mp4`.
Prompts are the SHORT versions (full table: `ep01-teaser-short.md`).

Style tag if room: `cinematic, Baja coast, warm golden light, 35mm, photoreal`

---

## DAY 1 — Mara (lock her look first, reuse all week)
Set her once: `woman early 30s, dark wavy hair tied back, athletic`.

- **S01** Close-up, nurse woman, ER at night, blood on gloves, eyes snap up, slow push-in — VO: "I kept strangers alive..."
- **S02** Hoodie attacker lunges with knife in hospital hall; she steps in front, fearless, handheld — "This is my ER. You go through me."
- **S03** She blocks the knife with a tray, trips the attacker, pins him, fast and precise — SFX: tray clang, thud
- **S12** Same woman in a black gala dress scans a ballroom crowd, earpiece, calm and alert — low: "Everyone has a secret."
- **S13** She runs down a backstage corridor toward a door, urgent — "Dressing room, now!"

## DAY 2 — Mara + Inés + Esteban
Keep Mara's look from Day 1. Lock Inés: `woman 40s, silver hair in bun, blazer`. Lock Esteban: `man early 30s, linen suit, stubble`.

- **S14** Mara disarms a knife attacker in a dressing room, cuffs him, grounded fight — "You're safe."
- **S04** Inés watches across the ER, slow approving smile — "You didn't freeze."
- **S05** Night ambulance bay, Inés hands Mara a business card, neon on wet asphalt, sea behind — "We protect people the police won't."
- **S10** Esteban and Mara collide in a hotel hall, papers fly, close charged look — "You're not a guest." / "You're not subtle."
- **S15** Rooftop night, string lights, Esteban bandages Mara's forearm, faces close, almost a kiss — "I'm right about this one too."

## DAY 3 — The team
Lock Diego: `man mid-20s, curls, glasses`. Sol: `woman mid-20s, short hair, tactical gear`. Carmen: `woman 50s, apron`.

- **S07** Diego flies a small drone in a bright beach office, grinning — "Three exits clear."
- **S08** Sol doing pull-ups, determined grin — laughter
- **S09** Carmen sets down a tray of empanadas, warm scolding look — "Eat. Heroes faint too."
- **S16** Team laughing around a rooftop dinner table with lights, a drone drops fairy lights, wide — "To Mara."
- **S21** Golden-hour salt flats, Esteban takes Mara's hand, both smiling, sea behind — "Ask me again at the gala."

## DAY 4 — Narco + big establishing shots
Lock El Tigre: `tough man late 30s, beard, tiger forearm tattoo`. La Patrona: `elegant woman 50s, cream-gold suit`.

- **S17** Night, El Tigre lowers a gun, torn look — deep: "Not a child."
- **S18** La Patrona beside a bald man in black, luxury room, cold menace — silk: "Find him."
- **S20** Mara and El Tigre back-to-back on white salt flats at dusk, both armed — "Give me one reason." / "I gave up everything."
- **S06** Drone pulls back over a sunny coastal town, salt flats, old hotel, marina, golden hour — VO: "I was built for it."
- **S11** Glamorous gala ballroom, chandeliers, crowd, singer on stage, sweeping crane — gala music

## DAY 5 — Title cards (cheap, fast)
- **S19** Black screen, salt crystals glint, title text: MAREA BRAVA — music hit
- **S22** Wide, team silhouetted on a rooftop against sunset sea, text: Coming soon — VO: "I'm staying a long time."

---

## After each day
Drop the day's files in `ai-production/veo/clips/` named `S01.mp4` …
Check progress anytime:
```
ls ai-production/veo/clips
```
When all 22 are in (or whenever you want a rough cut):
```
cd ai-production/veo && ./assemble.sh
```
`assemble.sh` stitches whatever clips exist, in order, and warns about any
still missing — so you can watch a partial teaser grow day by day.
