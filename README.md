# Marea Brava

Modern-day action-romance telenovela. Women-led bodyguard agency on the
Baja California coast. In the style of *Corazón Valiente*: strong
heroines, action and heart, fast romance. **Self-contained episodes** —
one client saved per week, every episode ends on a win and a happy beat.
A single serialized spine: **El Tigre**, a cartel killer who defects and
becomes a good man.

Season 1 = 13 episodes. Built to be produced as **fully AI-generated
video** (see `ai-production/`).

## Repo map

| File | What |
|------|------|
| `story-bible.md` | Series bible: tone, setting, characters, engine, themes |
| `season1-episodes.md` | 13-episode map + the narco-thread overlay |
| `scripts/` | Full teleplays, Ep 1–13 |
| `ai-production/character-sheets.md` | AI character design + voices + consistency control |
| `ai-production/shot-prompts/` | Shot-by-shot Veo 3 generation packages (pilot first) |
| `ai-production/character-ref-batch.md` | Batch of character reference image prompts |
| `ai-production/shot-prompts/teaser-ES.md` | Spanish version of the teaser prompts |
| `ai-production/shot-prompts/teaser-daily-plan.md` | Day-by-day plan for generating the teaser |
| `ai-production/veo/` | Teaser generation: `generate_teaser.py`, `shots.json`, `assemble.sh`, `clips/` (generated clips) and the assembled `marea-brava-teaser.mp4` |

## Episodes

| # | Title | Case | Narco beat |
|---|-------|------|-----------|
| 1 | Brave Tide | Mara joins Marea; stalked pop star | — |
| 2 | The Witness | Protect a witness before trial | — |
| 3 | Runaway Bride | Extract a bride from a violent fiancé | — |
| 4 | Little King | Rescue a kidnapped billionaire's son | **El Tigre defects** |
| 5 | The Influencer | Obsessed fan unmasked | El Tigre sheltered, earns trust |
| 6 | Carmen's Day | The agency's own matriarch threatened | — |
| 7 | The Politician | Blackmailed reformist candidate | **La Patrona revealed** |
| 8 | Marea vs. Marea | Two agencies protect a film star | El Cuervo hunts El Tigre |
| 9 | Storm Season | Hurricane rescue + looters | El Tigre risks himself |
| 10 | The Return | Inés's old comrade targeted | El Tigre now family |
| 11 | Gilded Cage | Free an abused wife from corrupt cops | El Tigre's intel cracks the cops |
| 12 | The Setup | Mara framed, then cleared | La Patrona behind the frame |
| 13 | Brave Tide Rising | Finale: the gala, the whole town | **Cartel broken, El Tigre free** |

## Key characters
Mara Reyes (ex-nurse bodyguard lead), Esteban Cruz (agency lawyer, her
love), Inés Vargas (founder, ex-military), Diego (tech), Sol (young
agent), Doña Carmen (Mara's mother), **Hugo "El Tigre" Vega** (redeemed
narco), La Patrona / El Cuervo (cartel antagonists), Lazo (cop,
frenemy→ally), Valentina (rival→ally), Padre Tomás (priest, Sol's love).

## Production note
This is a writing + AI-production package, not video. Making it video =
the `ai-production/` pipeline: lock character reference images, generate
shots in Veo 3, voice in ElevenLabs, score in Suno, assemble in DaVinci
Resolve. Full AI, no humans — rough at feature length today; a 3–5 min
pilot teaser is achievable now.

## Generating the teaser
`ai-production/veo/generate_teaser.py` generates one Veo clip per shot in `shots.json` through the Gemini API and saves it to `ai-production/veo/clips/`. Shots that already exist are skipped.

```
pip install google-genai
export GEMINI_API_KEY=your_key    # GOOGLE_API_KEY also works
cd ai-production/veo
python generate_teaser.py S19     # test one shot first
python generate_teaser.py         # all shots
./assemble.sh                     # needs ffmpeg; joins S01 to S22
```

Every clip costs money and needs a billed API key. As its own header says, the script has not been verified against a live key. The `VEO_MODEL` environment variable overrides the default model.

## Rights
The story, scripts and prompts are all rights reserved; there is no `LICENSE` file. The video clips are AI-generated.
