---
name: effectcraft-shorts
description: Ciprian's recipe for Globe Facts YouTube Shorts edited in EffectCraft (free 1:1 After Effects clone) - pro grouped captions with the spoken word in yellow, clean map-storytelling territory colours (no flag-stretched pieces), title plates, Gemini helmet intro framing, zoom limits and the frame-by-frame check before export. Use when building or improving a Globe Facts Short in EffectCraft, or when Ciprian asks for nicer captions / more professional quality. YouTube Shorts only.
---

# EffectCraft Shorts (Globe Facts)

EffectCraft = open-source After Effects clone (github.com/storytold/effectcraft). Same scripting model as AE
(ExtendScript-style JS, matchNames like `"ADBE Drop Shadow"`, `"ADBE Glo2"`). For AE knowledge use the skills
`after-effects` (expressions, export) and `animation-principles` (easing, timing).

## Run it
- Start: `/Applications/EffectCraft.app/Contents/MacOS/EffectCraft --control 47999` (wait until port 47999 answers).
- Client: `/Users/ciprianantonoaie/.claude/skills-biblioteca/effectcraft-shorts/tools/ec.py` → `EC().ex("script.run", code=js)`.
- Reference build: `/Volumes/Slim/YOUTUBE AUTOMATION 3/engine/s21_pilot.py` (python builds assets + JS, EffectCraft renders).
- Run python with `~/Developer/video-use/.venv/bin/python` (needs PIL).

## Style rules (decided with Ciprian, 6.11.2026)
1. **Captions:** font `AvenirNext-Heavy` (system, PIL index 8 of `Avenir Next.ttc`), size 92, y=1530.
   Groups of 1-3 words broken at punctuation; each word placed by its measured width (`getlength * 1.05 + 6`, space +8 px);
   a dark plate (opacity 62 %) behind each group; white words, the spoken word on top in yellow `[1,0.82,0.18]`
   with a small pop (100→106→102 %); group enters with a 26 px slide-up + fade (0.12 s); drop shadow (dist 10, soft 16).
2. **Titles:** same font; **drop shadow, never Glow** on heavy text (Glow smears it). Titles over a map sit on a dark band (opacity 72 %).
3. **Maps (Ciprian 6.11.2026: prefers the FLAGS, not flat yellow/orange):** territories filled with their real flag, never
   distorted: `engine/enclave_map.py` → `flag_cover` + `solid_fill(texture=...)`. A country spread over many pieces gets ONE
   continuous flag (Belgium: vertical stripes aligned on its biggest piece, extended over the frame); small pieces of the other
   country get a whole 3:2 flag each (cover-fit, centred). Plus soft drop shadow, inner rim glow, crisp light outline, and a
   legend row with small flags. Never stretch one flag per piece (that was the messy version).
4. **Zoom:** a map push-in stops at ~1.25× of the framed view; the whole area must stay readable. Globe: region ≤ 5.5, continent ≤ 2.8.
5. **Intro:** Gemini clip of Ciprian in the helmet; Gemini frames tight, so scale the clip to 84 % over a blurred copy
   (`boxblur=30:2`, brightness −0.12), foreground at y=306, hook title above the helmet (y≈175). Pick a stretch where he is fully in frame.
6. **Audio:** after the EffectCraft render, `acompressor + loudnorm I=-14 + alimiter` (EffectCraft output is ~ -20 LUFS).

7. **Motion (skill `animation-principles`, applied 6.11.2026):** every keyframe eases in 85 % / out 15 % (fast start, soft
   landing, never symmetric); pops 60 %→108 %→100 % in 0.28 s; every title/card leaves with a 0.16 s fade + shrink to 96 %;
   caption words stagger 40 ms after their plate; static scenes get a slow ambient push (85→89 % over the scene).
8. **Sound:** `engine/sfx_mix.py <in> <out> "<whoosh times>" "<pop times>"` = voice + music ducked under it (sidechain) +
   whoosh on every scene change + soft pop on title entrances + the -14 LUFS chain. Final file = the mixed one.

## Check before showing Ciprian (mandatory)
- Contact sheet one frame every 2 s (`ffmpeg -vf "fps=1/2,scale=150:-1,tile=10x2"`) + 4-6 full-size frames of the busy moments.
- Look for: words overlapping, text over busy map, anything cut at the edges, too-close zoom, glow smearing text, loudness ≈ -14 LUFS.
