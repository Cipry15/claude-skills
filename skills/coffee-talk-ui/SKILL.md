---
name: coffee-talk-ui
description: Ciprian's approved "phone UI" edit for Coffee Talk Instagram Reels (first used as "Mod iarnă activat" for the winter schedule) - iOS-style notification dropping in, a settings toggle that flips ON on the key word, a glass clock/number widget that gets struck through and flips to the new value, a check-mark chip, themed particles (snow), glass caption pills, blurred-frame glass end card. Built with ffmpeg-skill (grade, cut, loudness, check, look) + HyperFrames. Use for Coffee Talk announcements about a change - schedule/program, prices, menu, new service, "de acum…", "nu mai…", "intrăm la…" - or when Ciprian asks for this phone/iPhone/toggle style again. For breaking-news style use coffee-talk-stire instead.
---

# Coffee Talk – stil „UI de telefon” (Mod iarnă activat)

Aprobat de Ciprian pe 2026-11-07 (IMG_0477 „Program de iarnă”, 13,4 s, export
`/Volumes/Slim/Ai video editor/exports/coffee-talk_program-de-iarna_9x16.mp4`).
Șablonul (copiază-l într-un `raw/edit_<nume>/hf/` nou, nu-l modifica): `~/.claude/skills-biblioteca/coffee-talk-ui/template/`
(`index.html` = toată grafica, `tools/build_audio.py` = mixul, `assets/` = logo, muzică, SFX;
`assets/video/main.mp4` și `assets/audio/voice.wav` le faci din clipul nou).

Se folosește cu `video-use` (proces) și `ffmpeg-skill`. Reguli generale: `~/.claude/CLAUDE.md`, Obsidian
`Proiecte/Video Editing Setup.md`. Totul pe Slim. Ciprian vrea **teme diferite de la un video la altul**: păstrează
mecanica (notificare → comutator → widget care se schimbă → bifă → card), dar schimbă tema după subiect
(iarnă = zăpadă și albastru; vară = soare/cald; ofertă = preț care se taie; meniu nou = card de produs).

## Pași
1. **Sursa:** iPhone HDR → `avconvert -s IN.MOV -o sdr_4k.mov -p Preset3840x2160 --replace` (`color.py --to-sdr` nu merge, ffmpeg fără `zscale`).
2. **Grade (ffmpeg-skill):** pentru iarnă `color.py sdr_4k.mov --correct --temperature 7200 --saturation 0.96 --contrast 1.06 --gamma 0.97`;
   altă temă → altă temperatură (vară ~4800). În HTML mai e o tentă `soft-light` + chenar „înghețat” (`#tint`, `#frost`).
3. **Transcriere locală** (faster-whisper large-v3 din `~/Developer/seed-vc/.venv`, gratuit). Taie liniștea / „3, 2, 1” de la început
   și frazele încurcate: `cut.py graded.mp4 --start A --end B --accurate --no-keep-hevc` (sau `--segments`).
   Apoi `scale=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration=2.6` + vocea curățată separat.
4. **Grafica** (în `index.html`, timpii = timpii cuvintelor din clipul tăiat):
   - notificare de sticlă sus (logo ca iconiță, „COFFEE TALK · acum”, mesajul cu cuvântul-cheie albastru), 0,05 → ~1,6 s;
   - comutator cu textul temei, knob-ul trece pe ON **exact pe cuvântul-cheie** + pastilă „MOD … ACTIVAT”; particulele cresc atunci;
   - widget mare (ceas/preț/număr): valoarea veche pulsează când e spusă, se taie cu linie roșie, se schimbă în cea nouă în albastru;
   - pastilă cu bifă pe promisiunea finală („Aceeași calitate”);
   - subtitrări pe pastile albe, Inter 900 74 px, `top: 1270px`, cuvinte-cheie `#1565c0` (`#1e88e5` pică la contrast);
   - particule deterministe (seed fix, mișcare condusă de timeline, `modifiers` cu `%` pentru buclă) – seek-safe;
   - final: cadrul ținut se blurează (`filter: blur(10px)`) sub un card de sticlă cu titlul temei, informația nouă, logo, adresă, @coffee_talk_cta.
   - Capcane: `#chip > div` (nu `#chip div`, prinde și cercul bifei); transformul inițial pentru elemente animate cu GSAP se pune cu `tl.set`, nu în CSS.
5. **Sunet** (`tools/build_audio.py`): „ding” (pop pitch-uit + sparkle) pe notificare, click + sparkle pe comutator, pop-uri pe widget,
   whoosh + sparkle pe card; „Lofi Coffee Shop” dintr-o parte nefolosită a piesei, −21 dB sub voce, urcă pe card.
6. **Livrare:** `npx --yes hyperframes@0.8.197 check` (fără ✗ la contrast) → `render -o ../render_raw.mp4` →
   `loudness.py render_raw.mp4 -I -14 --tp -1.5 -o exports/<nume>_9x16.mp4` → `check.py --platform reels` (fără FAIL) →
   `look.py --tiles 4x3` și te uiți la foaie înainte să-i arăți.

## Descriere (Instagram)
```
❄️ <Titlul temei>: ACTIVAT ❄️
<ce se schimbă, concret, cu cifre> <ce rămâne la fel> ☕
<întrebare pentru comentarii> 👇
📍 Str. Avram Iancu 15, Constanța

#coffeetalk #constanta #<subiect>
```
Vocea contului: `~/.claude/instagram/voice.md`. Dacă se schimbă programul/prețul, amintește-i lui Ciprian să actualizeze bio-ul.
