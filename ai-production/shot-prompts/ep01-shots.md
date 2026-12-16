# Marea Brava — Ep 1 "Brave Tide" — Veo 3 Shot-Prompt Package

Source teleplay: `../../scripts/ep01-brave-tide.md`
Canonical looks/voices/style: `../character-sheets.md`

---

## How to use this package

1. **Generate character reference stills FIRST** (Midjourney v6 / Flux) using the
   "Still prompt" for each character in `../character-sheets.md`. Pick the best,
   save the URL + seed into the consistency table there. Do NOT start video until
   every character in Ep 1 has a locked reference image.
2. **Keep seeds.** Reuse the SAME reference image + the SAME seed for every shot a
   character appears in. This is the only reliable defense against face drift.
3. **One character = one voice.** Clone each voice once in ElevenLabs
   (Mexican-Spanish), save the voice ID, reuse it everywhere. Use Veo 3 native
   audio for ambience/SFX and lip-synced on-camera dialogue; use ElevenLabs for
   V.O. and any line where Veo 3 lip-sync looks off, then replace in the edit.
4. **Clip length.** Each shot is written to run 5–8 s, Veo 3's clip ceiling.
   Longer scenes are split into multiple shots that cut together.
5. **Global style string** to append to EVERY prompt (keeps the look consistent):
   `modern Baja California, 35mm lens, shallow depth of field, golden/teal color
   grade, cinematic telenovela gloss, 16:9, 24fps, photoreal`.
6. **Stitch in DaVinci Resolve.** Assemble shots per scene on the timeline, match
   grade across clips (teal/gold LUT), lay the Suno/Udio cue under each scene,
   drop ElevenLabs V.O. and replacement dialogue, add SFX. Crossfade ambience
   across cuts so the room tone is continuous.
7. **Characters field** in each shot tells you which reference image(s) to load.
8. **AI-hard flags** call out shots that will fight you (crowds, fast fights, face
   consistency) with a concrete workaround.

Ep 1 cast needing refs: Mara, Esteban, Inés, Diego, Sol, Carmen, Lazo, plus
one-off guests: Luz (pop star), Benítez (tour manager), ER Patient, ER Attacker,
Security Guard. Generate a locked still for the one-offs too (treat Luz as a
recurring guest — she returns in Scene 9).

---

## SCENE 1 — INT. ER — NIGHT (Cold Open)

**Music cue (Suno/Udio):** Tense pulse, low synth drone + ticking percussion,
no melody. "ER cold open, rising dread, 95 bpm, sudden cut to silence on the
pin." ~35 s.

### S01-SH01 — 6s — Mara, Patient
- **Prompt:** Medium close handheld, slight push-in, 35mm. Fluorescent ER trauma
  bay, night, harsh overhead light, teal-green cast on white tile. Mara (scrubs,
  hair tied back) works fast over a bleeding young male patient on a gurney, calm
  eyes, hands pressing a wound. Mood: controlled urgency.
- **Dialogue/audio:**
  - PATIENT: "He's coming. He said he'd finish it. Please—"
  - MARA: "Nobody's finishing anything on my shift. Pressure here. Breathe."
  - SFX: heart monitor beep, distant gurney clatter, overhead PA murmur.

### S01-SH02 — 5s — Attacker, staff
- **Prompt:** Wide low-angle, static then fast whip as doors hit. ER corridor
  mouth. Double doors BANG open; a man in a dark hoodie, knife held low at his
  side, scans the room. Staff scatter out of frame. Cold fluorescent, hard
  shadows. Mood: shock, threat enters.
- **Dialogue/audio:** SFX: doors slam, metal tray drop, panicked gasps, chairs
  scrape. No dialogue.

### S01-SH03 — 6s — Mara, Attacker
- **Prompt:** Medium two-shot, static, slight handheld tension, 35mm. Mara steps
  between the attacker and the bed, squared stance, unflinching. Teal fluorescent
  key, patient blurred behind her. Mood: defiant calm.
- **Dialogue/audio:**
  - MARA: "This is my ER. You want him, you go through me, and I promise you — I
    know exactly where everything that bleeds is."
  - SFX: low room tone, monitor beep under.

### S01-SH04 — 7s — Mara, Attacker, Security Guard
- **Prompt:** Wider full-body, handheld, fast follow + one snap-zoom on the pin.
  The attacker lunges; Mara deflects the knife arm with a steel tray, hooks his
  leg, drops him, pins the wrist with a knee on his back. A security guard rushes
  in to cuff. Motion-blur on strikes. Mood: brutal precision, over fast.
- **Dialogue/audio:** SFX: tray clang, body hit floor, grunts, cuffs ratchet.
- **AI-HARD:** Fast choreographed fight — Veo 3 will mangle limbs and the knife.
  Workaround: generate 2–3 short beats (deflect / takedown / pin) as separate
  3–4 s clips, keep the knife out of frame at the moment of contact, pick the
  cleanest generation of each, cut on motion. Image-reference Mara every clip for
  face lock. Consider a slight speed-ramp in Resolve to hide artifacts.

### S01-SH05 — 6s — Inés
- **Prompt:** Slow push-in medium, 35mm, shallow focus. Across the ER, Inés
  (40s, tight bun, structured blazer, eyebrow scar) stands quiet guard beside a
  VIP patient, having watched everything. A slow, impressed smile. Warm key
  isolates her from the cold room. Mood: intrigue.
- **Dialogue/audio:**
  - INÉS (to herself): "...Huh."
  - SFX: room tone settles, distant commotion fades.
- **Note:** End scene on SMASH TO TITLE **MAREA BRAVA** — build title card in
  Resolve over this beat.

---

## SCENE 2 — EXT. AMBULANCE BAY — NIGHT (Act One)

**Music cue:** Warm acoustic guitar + soft cello, hopeful, intimate. "Night
seaside recruitment, tender, 70 bpm, Latin acoustic." ~45 s.

### S02-SH01 — 6s — Mara
- **Prompt:** Medium, low, static, 35mm. Mara sits on a curb at the ambulance
  bay, coffee cup in hand, adrenaline draining from her face. Night; red
  ambulance running lights + warm sodium glow, distant teal of the sea. Mood:
  exhaustion, quiet.
- **Dialogue/audio:** SFX: idling ambulance, distant waves, cup sip. No dialogue.

### S02-SH02 — 7s — Mara, Inés
- **Prompt:** Two-shot, Inés enters frame and crouches, static, shallow focus.
  Inés offers a business card ("MAREA — Personal Security," small wave logo).
  Night bay, warm/teal mix. Mood: a pitch beginning.
- **Dialogue/audio:**
  - INÉS: "You read that room before you moved. You didn't freeze, you didn't
    show off. You protected the one who couldn't protect himself."
  - MARA: "I'm a nurse."
  - SFX: ambient bay, sea.
- **AI-HARD:** Legible text on the card ("MAREA — Personal Security"). Veo 3
  garbles small text. Workaround: shoot the card out-of-focus / angled, add a
  clean insert of the card as a separate still (Flux or a real graphic) composited
  in Resolve if a readable beat is wanted.

### S02-SH03 — 8s — Mara, Inés
- **Prompt:** Favor Inés, slow drift, 35mm shallow. Inés delivers the recruitment
  speech; Mara listens, glances at the card then the sea. Night, warm rim light,
  teal background. Mood: persuasion, respect.
- **Dialogue/audio:**
  - INÉS: "You're a bodyguard who hasn't been paid yet. I run an agency on the
    beach. All women, mostly. We protect people the police won't bother with and
    the rich can't live without."
  - INÉS: "You saved a life with a knife three inches from you and your hands
    aren't even shaking. Mine would be."
  - SFX: waves, faint gulls.
- **Note:** Long speech — may need to split into two 5s clips on Inés if lip-sync
  drifts; cut away to Mara's reaction (SH04) to cover the seam.

### S02-SH04 — 6s — Mara, Inés
- **Prompt:** Close on Mara, static, then a flick of her eyes to the sea, 35mm.
  She looks at the card, the sea, almost laughs, pockets it. Warm key. Mood: a
  decision, a dry spark of humor.
- **Dialogue/audio:**
  - MARA: "...They pay more than the ER?"
  - INÉS (off): "Everyone pays more than the ER."
  - SFX: sea, a short exhale/laugh.

---

## SCENE 3 — INT. WAR ROOM — DAY (Act One)

**Music cue:** Breezy, playful surf-Latin groove, nylon guitar + light percussion,
ensemble intro energy. "Beach agency HQ, warm comedic, 100 bpm." ~55 s.

### S03-SH01 — 6s — Diego, Sol (establisher)
- **Prompt:** Wide establishing, slow lateral dolly, 35mm. Bright beachfront war
  room: surfboards by the door, wall of monitors, sea through windows. Diego
  (headphones, glasses) flies a small drone around the room for fun; Sol does
  pull-ups in a doorframe mid-briefing. Golden daylight, teal sea backdrop. Mood:
  lively, lived-in.
- **Dialogue/audio:** SFX: drone whir, monitor hum, surf outside, pull-up bar
  creak. No dialogue.
- **AI-HARD:** Multiple distinct characters + moving drone in one frame risks
  identity blending and drone warping. Workaround: keep this a wide where faces
  are small, reference Diego + Sol; handle their lines in tighter single shots
  below.

### S03-SH02 — 7s — Carmen, Mara
- **Prompt:** Two-shot, static, warm, 35mm. Carmen (50s, apron, greying low bun,
  glasses on a chain) sets down a tray of empanadas, delighted-scolding at Mara.
  Warm kitchen-corner light. Mood: affectionate nagging.
- **Dialogue/audio:**
  - CARMEN: "So the hospital wasn't dangerous enough. My daughter wants to stand
    in front of knives for strangers professionally now."
  - MARA: "Mamá, you work here?"
  - SFX: tray set down, ambient room.

### S03-SH03 — 7s — Carmen
- **Prompt:** Medium on Carmen, slight push, 35mm shallow. She wipes hands on
  apron, wise and funny. Warm key. Mood: maternal truth.
- **Dialogue/audio:**
  - CARMEN: "Someone has to feed these children and make sure they come home.
    Inés pays me to run the desk. I pay myself in worry."
  - SFX: kitchen ambient, distant drone.

### S03-SH04 — 6s — Esteban (entrance)
- **Prompt:** Medium tracking, follows Esteban in, 35mm. Esteban (light linen
  suit, open collar) enters with a folio, phone to ear, mid-negotiation, sees
  Mara, lowers phone. Warm daylight, sea behind. Mood: smooth, charming arrival.
- **Dialogue/audio:**
  - ESTEBAN (into phone): "...no ransom, we don't pay ransoms, we recover. I'll
    call you back."
  - ESTEBAN (sees Mara): "New blood?"
  - SFX: phone click, footsteps.

### S03-SH05 — 6s — Inés, Esteban, Mara
- **Prompt:** Three-shot, static, shallow rack from Inés to the handshake, 35mm.
  Inés introduces; Esteban offers a hand, a beat too charmed. Warm room. Mood:
  intro, first flirt.
- **Dialogue/audio:**
  - INÉS: "Mara Reyes. Mara — Esteban, our lawyer. He talks people out of doing
    stupid things. Occasionally including us."
  - ESTEBAN: "I mostly fail at the 'us' part."
  - SFX: room tone.

### S03-SH06 — 6s — Mara, Esteban, Inés
- **Prompt:** Tight two-shot on the handshake, static, 35mm shallow; Inés soft
  focus behind rolling her eyes fondly. Warm key. Mood: spark + dry.
- **Dialogue/audio:**
  - MARA (shaking his hand): "Good to know my lawyer's honest about losing."
  - INÉS: "Save the flirting. We have a client. Tonight. The gala."
  - SFX: room tone.

---

## SCENE 4 — INT. WAR ROOM — CONTINUOUS (Act One)

**Music cue:** Groove tightens, adds low tension pad under the playfulness.
"Briefing, mission reveal, 100 bpm turning ominous on the mirror photo." ~40 s.

### S04-SH01 — 6s — Inés (+ screen of Luz)
- **Prompt:** Over-shoulder on Inés toward the monitor wall, slight push, 35mm.
  Inés pulls up a glossy photo of pop star Luz on the big screen. Bright room,
  screen glow. Mood: case begins.
- **Dialogue/audio:**
  - INÉS: "Luz. Performing at the Hotel Marea re-opening gala tonight. A
    stalker's been escalating for three weeks — gifts, then threats, then this—"
  - SFX: UI clicks, room hum.

### S04-SH02 — 5s — (insert)
- **Prompt:** Insert, slow push-in on the monitor, 35mm shallow. On screen: Luz's
  dressing room, mirror smashed, lipstick writing "TONIGHT." Cold screen light vs
  warm room. Mood: dread beat.
- **Dialogue/audio:**
  - DIEGO (off): "Romantic."
  - SFX: low ominous sting, room tone.
- **AI-HARD:** Legible lipstick word "TONIGHT" on glass. Veo 3 mangles text.
  Workaround: generate the dressing-room image as a still (Flux, text locked) and
  use it as a screen insert; or composite the word in Resolve.

### S04-SH03 — 7s — Inés, team
- **Prompt:** Medium on Inés addressing room, slow pan across team reactions
  (Mara, Sol, Diego, Esteban in soft focus), 35mm. Bright room. Mood: assignment,
  pros at work.
- **Dialogue/audio:**
  - INÉS: "Mara, you shadow Luz. Sol, the perimeter. Diego, eyes. Esteban, you
    keep the hotel's lawyers off my back. Simple protection detail."
  - MARA: "My first day is a death threat at a party."
  - SFX: room tone.

### S04-SH04 — 5s — Carmen, Mara
- **Prompt:** Two-shot, static, warm, 35mm. Carmen hands Mara an empanada,
  deadpan loving. Warm key. Mood: comic heart button on the act.
- **Dialogue/audio:**
  - CARMEN (handing her an empanada): "Eat. Heroes faint too."
  - SFX: room tone, soft laugh.

---

## SCENE 5 — INT. HOTEL BALLROOM — NIGHT (Act Two)

**Music cue:** Two layers. (a) Diegetic: Luz's glossy Latin-pop performance number
(Suno: "glamorous gala pop anthem, Spanish, female star, 110 bpm"). (b) Score bed
under dialogue: elegant suspense strings, low. Blend in Resolve.

### S05-SH01 — 7s — Luz, crowd (establisher)
- **Prompt:** Grand crane/boom down, wide, 35mm. Dazzling gala ballroom:
  chandeliers, tall windows onto a moonlit teal sea, glittering crowd. Luz
  performs center stage, adored. Gold warm key, teal window light. Mood:
  opulence, spectacle.
- **Dialogue/audio:** LUZ (singing, diegetic performance). SFX: crowd, applause,
  room reverb.
- **AI-HARD:** Large crowd + stage performance = warped faces, flicker, extra
  limbs in the background. Workaround: keep crowd in soft-focus background behind
  shallow DoF; generate as a wide where no background face is resolvable; favor
  slow camera to reduce temporal artifacts; reference Luz for the one in-focus
  face. Avoid clapping hands in sharp focus.

### S05-SH02 — 6s — Mara
- **Prompt:** Tracking medium, lateral dolly following Mara along the room edge,
  35mm shallow. Mara in elegant black tactical dress reads faces, earpiece in.
  Warm/teal gala light, crowd bokeh. Mood: alert, elegant.
- **Dialogue/audio:**
  - DIEGO (V.O., earpiece): "Three exits clear. You look good, by the way.
    Professionally."
  - MARA (low): "Focus, dron-boy."
  - SFX: muffled music under, crowd murmur.
  - **Note:** Diego's line is V.O. — do in ElevenLabs, add earpiece EQ.

### S05-SH03 — 7s — Mara, Esteban
- **Prompt:** Two-shot at the wall, static, shallow, 35mm. Esteban arrives with
  two glasses of water, hands one over. Warm key, sea through window behind.
  Mood: easy chemistry.
- **Dialogue/audio:**
  - ESTEBAN: "You hydrate between heroics. How's the first day?"
  - MARA: "Everyone here has a secret and I have to guess which one ends in a
    knife."
  - SFX: music bed, crowd.

### S05-SH04 — 7s — Mara, Esteban (+ man by ice sculpture)
- **Prompt:** Over-shoulder from the pair toward the crowd, rack focus to a man
  by an ice sculpture watching Luz, drink untouched, 35mm. Warm/teal. Mood: a
  read, a tell.
- **Dialogue/audio:**
  - ESTEBAN (nodding at crowd): "The man by the ice sculpture. Watching Luz, not
    the show. Hasn't touched his drink."
  - SFX: music, crowd.

### S05-SH05 — 6s — Mara, Esteban
- **Prompt:** Tight two-shot, static, shallow, 35mm. Mara follows his eyes,
  impressed despite herself; turns back to Esteban. Warm key. Mood: mutual
  respect, flirt undertone.
- **Dialogue/audio:**
  - MARA: "A lawyer who reads a room."
  - ESTEBAN: "I read people. It's the same job as yours. I just do it sitting
    down."
  - SFX: music bed, crowd.

---

## SCENE 6 — INT. BACKSTAGE — NIGHT (Act Two)

**Music cue:** Suspense accelerando, pulse + string tremolo, the misdirect.
"Chase/misdirect, rising, 120 bpm, stab on 'he split our attention.'" ~25 s.

### S06-SH01 — 6s — "ice-sculpture man" (decoy), Mara
- **Prompt:** Handheld follow from behind, 35mm. The ice-sculpture man slips
  through a backstage curtain into a dim service corridor; Mara follows at a
  distance. Low teal practicals, hard shadows. Mood: pursuit, unease.
- **Dialogue/audio:** SFX: muffled music behind wall, footsteps, curtain rustle.
  No dialogue.

### S06-SH02 — 5s — decoy reveal, Mara
- **Prompt:** Medium, quick push-in, 35mm. Mara reaches the man — he turns:
  just a waiter with a tray. Her face falls. Dim backstage. Mood: realization,
  stomach drop.
- **Dialogue/audio:** SFX: tray clink, muffled music, a sharp breath.

### S06-SH03 — 5s — Mara (comms)
- **Prompt:** Close, handheld, snap, 35mm. Mara presses her earpiece, already
  turning to run. Hard key, motion blur. Mood: alarm, command.
- **Dialogue/audio:**
  - MARA (comms): "He split our attention. Sol, dressing room, NOW—"
  - SFX: music distant, urgent footsteps start.

---

## SCENE 7 — INT. DRESSING ROOM — NIGHT (Act Two)

**Music cue:** Peak threat → sharp resolve. "Confrontation and fight, hard
percussion hits, cut to breath on the disarm." ~30 s.

### S07-SH01 — 6s — Luz, Benítez
- **Prompt:** Medium, static with creeping push, 35mm. Luz enters her lit
  dressing room; Benítez (tour manager, calm, wrong) steps from behind the door
  into frame behind her. Warm vanity bulbs, teal shadow. Mood: wrongness,
  dread.
- **Dialogue/audio:**
  - BENÍTEZ: "I made you. They all forget who made them."
  - SFX: vanity bulb hum, a held breath, distant muffled music.

### S07-SH02 — 7s — Mara, Benítez, Luz
- **Prompt:** Wider, handheld, fast, 35mm. Mara bursts in; a short brutal fight —
  Benítez has a knife, Mara uses the room, takes a cut on the forearm, disarms
  him, drops him. Luz pressed to the wall. Motion blur, knocked-over props. Mood:
  violent, controlled.
- **Dialogue/audio:** SFX: door burst, body impacts, knife clatter to floor,
  grunts, Luz gasp.
- **AI-HARD:** Fast fight + knife + a visible forearm cut (continuity — this is
  the scar in the character sheet). Veo 3 will not hold the choreography or the
  wound. Workaround: split into beats (burst-in / grapple / cut / disarm) as
  separate 3–4 s clips; keep knife out of frame on contact; add the forearm cut
  as a practical detail in a controlled close insert (SH03) rather than mid-fight;
  reference Mara every clip; speed-ramp in Resolve to mask artifacts.

### S07-SH03 — 6s — Mara, Luz, Sol
- **Prompt:** Two-shot favoring Mara, static, shallow, 35mm. Sol cuffs Benítez in
  soft focus behind. Luz, shaking, stares at Mara's bleeding forearm; Mara grins
  through it, holding the cut. Warm vanity key. Mood: aftermath, warmth,
  toughness.
- **Dialogue/audio:**
  - LUZ: "You're hurt—"
  - MARA (grinning through it): "Occupational. You're safe. That's the whole job."
  - SFX: cuffs ratchet, heavy breaths, bulb hum.

---

## SCENE 8 — EXT. BEACH — NIGHT (Act Three)

**Music cue:** Cooling-down, salt-air guitar + warm pad, the rivalry sting then
heart. "Post-mission beach, wry then tender, 75 bpm." ~45 s.

### S08-SH01 — 6s — Lazo, Benítez, cops
- **Prompt:** Medium wide, static, 35mm. On moonlit sand, Comandante Lazo (50s,
  heavyset, moustache, rumpled uniform) watches cops haul Benítez off; eyes
  Mara's agency jacket, unimpressed. Blue night + warm police flood, teal surf.
  Mood: wry rivalry.
- **Dialogue/audio:**
  - LAZO: "The beach babysitters got there before my men. Again. Don't get used
    to it, Marea."
  - SFX: surf, radio chatter, car doors.

### S08-SH02 — 5s — Inés, Lazo
- **Prompt:** Medium on Inés, static, shallow, 35mm. Inés answers sweetly as Lazo
  stalks off in the background. Warm rim, teal sea. Mood: dry victory.
- **Dialogue/audio:**
  - INÉS (sweetly): "We'll try to leave you some crime, Comandante."
  - SFX: surf, retreating footsteps.

### S08-SH03 — 8s — Inés, Mara, Esteban
- **Prompt:** Three-shot, slow push, shallow, 35mm. Esteban tapes up the bandage
  on Mara's forearm; Inés checks it, then looks at Mara. Moonlit beach, warm key
  on faces, teal sea. Mood: offer, belonging.
- **Dialogue/audio:**
  - INÉS: "First day. One stalker, one save, one scar. You're hired, if the ER
    didn't already spoil you."
  - MARA (looks at the team, the sea, Esteban's hands on her arm): "...I think I
    just got un-spoiled."
  - SFX: surf, soft wind, distant team murmur.

---

## SCENE 9 — INT. BALLROOM — NIGHT (Act Three)

**Music cue:** Luz's warm dedication ballad, diegetic (Suno: "tender Spanish pop
ballad, female star, live gala, 70 bpm, crowd swell to roar"). ~30 s.

### S09-SH01 — 6s — Luz (stage)
- **Prompt:** Medium stage shot, slow push, 35mm. Luz, composed again, at the
  mic, dedicates her next song. Warm spotlight, chandelier bokeh. Mood:
  gratitude, glow.
- **Dialogue/audio:**
  - LUZ (into mic): "...to the woman who stood in a doorway for me."
  - SFX: soft intro music, crowd hush then warm murmur.

### S09-SH02 — 7s — Luz, Mara, crowd
- **Prompt:** Wide, crane lift, 35mm. Luz pulls a mortified Mara up onto/near
  the stage; the crowd roars; Mara waves and escapes frame. Gold key, teal
  windows, crowd bokeh. Mood: triumphant, embarrassed joy.
- **Dialogue/audio:** SFX: crowd roar, applause, cheers, music swell. No spoken
  lines.
- **AI-HARD:** Crowd roar + two in-focus faces + stage. Workaround: shallow DoF
  on crowd, reference Mara + Luz, slow crane to limit flicker; keep the applauding
  crowd in bokeh. Generate a couple of takes and pick the least-warped.

---

## SCENE 10 — EXT. ROOFTOP — NIGHT (Act Four / Button)

**Music cue:** Full warm ensemble theme — the "Marea Brava" love-and-family
motif, nylon guitar + strings + light percussion, swelling under the V.O. and
out to the sea. "Rooftop family feast, warm resolve, main theme statement,
80 bpm." ~70 s. This is the recurring series theme — establish it here.

### S10-SH01 — 7s — ensemble (establisher)
- **Prompt:** High wide, slow descending crane, 35mm. Rooftop at night, long
  table strung with warm fairy lights; the whole off-duty team around it. Carmen
  lays out a feast; Diego watches a tablet; Sol steals food; Inés stands with a
  glass. Moonlit teal sky, warm string lights, sea glow below. Mood: family,
  warmth, arrival.
- **Dialogue/audio:** SFX: sea hush below, laughter, glasses, light wind, faint
  music.
- **AI-HARD:** Six named characters in one frame = identity blending. Workaround:
  wide where faces are small + soft; reference the main cluster; give each their
  line in a tighter single/two-shot below. Keep the drone (SH06) out of this
  establisher.

### S10-SH02 — 6s — Inés (toast)
- **Prompt:** Medium on Inés, slow push, shallow, 35mm. Inés, rare and soft,
  raises a glass. Warm fairy-light key, team in bokeh. Mood: tender pride.
- **Dialogue/audio:**
  - INÉS: "To Mara. Who walked out of a hospital and into a doorway and didn't
    blink."
  - ALL (off): "¡A Mara!"
  - SFX: glasses clink, cheers, sea.

### S10-SH03 — 6s — Carmen, Mara
- **Prompt:** Tight two-shot, static, shallow, 35mm. Carmen kisses her daughter's
  head and speaks quietly. Warm key. Mood: intimate, bittersweet.
- **Dialogue/audio:**
  - CARMEN (quiet): "Your father would have hated this job. He would have loved
    who you are doing it."
  - SFX: low table murmur, sea.

### S10-SH04 — 6s — Esteban, Mara
- **Prompt:** Two-shot, Esteban slides into the seat beside Mara with two plates,
  static shallow, 35mm. Warm lights, sea bokeh. Mood: cozy flirt.
- **Dialogue/audio:**
  - ESTEBAN: "Cold empanadas. The agency's finest. You survived day one."
  - MARA: "Barely. You were right about the ice-sculpture man."
  - SFX: plates set, table laughter, sea.

### S10-SH05 — 7s — Esteban, Mara
- **Prompt:** Intimate tight two-shot, slow push, very shallow, 35mm. Esteban
  warm; Mara holds his eyes and doesn't look away. They clink cold empanadas
  like glasses. Warm fairy-light key, soft bokeh. Mood: romance spark landing.
- **Dialogue/audio:**
  - ESTEBAN: "I'm right about people. I think I'm right about this one, too."
  - SFX: soft empanada "clink," distant laughter, sea.

### S10-SH06 — 8s — ensemble + V.O. (closer)
- **Prompt:** Pull-back crane to high wide, then rising to reveal the glowing
  rooftop and the moonlit sea, 35mm. Diego's small drone drops fairy lights over
  the table; the team laughs; the brave tide rolls in below. Warm gold table +
  teal moonlit sea. Mood: peace, home, series promise.
- **Dialogue/audio:**
  - MARA (V.O.): "I spent years keeping strangers alive one shift at a time.
    Turns out I was looking for a place where they'd still be alive in the
    morning — and a table to come home to when they are."
  - SFX: sea hush, distant laughter, drone whir, light wind.
  - **Note:** Mara V.O. in ElevenLabs. End on TITLE CARD **MAREA BRAVA** (build
    in Resolve over the final sea wide).
- **AI-HARD:** Drone dropping lights + big ensemble + crane move. Workaround:
  generate the crane-reveal plate without the drone action, add the falling
  fairy-lights as a particle/overlay pass in Resolve; keep ensemble in soft
  focus.

---

## Quick AI-hardness index
- Fights (S01-SH04, S07-SH02): split into 3–4 s beats, knife out of frame on
  contact, speed-ramp, reference faces every clip.
- Crowds (S05-SH01, S09-SH02, S10-SH01): shallow DoF, slow camera, no resolvable
  background faces, multiple takes.
- Legible text (S02-SH02 card, S04-SH02 "TONIGHT"): use composited stills, not
  Veo-generated text.
- Face consistency everywhere: locked reference image + fixed seed per character,
  every shot. Favor singles/two-shots for dialogue; reserve big groups for soft-
  focus wides.
