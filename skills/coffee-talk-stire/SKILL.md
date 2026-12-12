---
name: coffee-talk-stire
description: Ciprian's approved "Știre de ultimă oră" (breaking news) edit for Coffee Talk Instagram Reels - red BREAKING banner with a headline that flips at each scene change, ● LIVE · CONSTANȚA + running clock, navy ticker with the address and @coffee_talk_cta, one-word Anton captions (keywords yellow), RGB glitch + shake + flash on scene jumps, red LIKE + FOLLOW strap, "URMEAZĂ" end card. Built with ffmpeg-skill (grade, cut, loudness, check, look) + HyperFrames. Use when Ciprian wants a Coffee Talk announcement/news video ("am o veste", renovări, noutăți, eveniment, ofertă nouă), asks for this news style again, or says "ca la știre".
---

# Coffee Talk – „Știre de ultimă oră”

Aprobat de Ciprian pe 2026-11-07 (video „Renovăm terasa”, 13,8 s; postat, apoi proiectul și video-urile au mers la Coș).
Șablonul (copiază-l într-un `raw/edit_<nume>/hf/` nou, nu-l modifica): `~/.claude/skills-biblioteca/coffee-talk-stire/template/`
(`index.html` = toată grafica într-un singur fișier, `tools/build_audio.py` = mixul, `assets/` = logo, muzică, SFX;
`assets/video/main.mp4` și `assets/audio/voice.wav` le faci tu din clipul nou).

Se folosește împreună cu `video-use` (proces) și cu `ffmpeg-skill`. Reguli generale: `~/.claude/CLAUDE.md` + Obsidian
`Proiecte/Video Editing Setup.md`. Totul se salvează pe Slim (`raw/edit_<nume>/`, finalul în `exports/`).

## Când se potrivește
Clipuri în care cineva anunță ceva la cameră („Fraților, am o veste pentru voi…”): renovări, deschideri, evenimente,
oferte noi, schimbări de program. Nu pentru vloguri lente sau reclame de produs (acolo: `my-editing-style`).

## Pași
1. **Sursa:** iPhone HDR (HLG/Dolby Vision) → SDR cu `avconvert -s IN.mov -o sdr_4k.mov -p Preset3840x2160 --replace`.
   `color.py --to-sdr` din ffmpeg-skill NU merge pe ffmpeg-ul nostru (fără `zscale`).
2. **Grade (ffmpeg-skill):** `python3 ~/.claude/skills-biblioteca/ffmpeg-skill/scripts/color.py sdr_4k.mov --correct --contrast 1.12 --saturation 1.15 --temperature 4700 --gamma 0.95 -o graded.mp4`
   (clipurile deja editate de alții: mai blând, `--contrast 1.06 --saturation 1.05 --temperature 5200`).
3. **Transcriere locală gratuită** (fără ElevenLabs): faster-whisper large-v3 din `~/Developer/seed-vc/.venv`, `word_timestamps=True`.
   Whisper e cu 0,1–0,25 s mai devreme spre final → +0,10 s după ~7 s. Uită-te și pe waveform: „3, 2, 1” șoptit la început nu-l prinde.
4. **Tăieturi:** scoate numărătoarea de la început, frazele încurcate/reluate și pauzele ≥ 1 s:
   `cut.py graded.mp4 --segments A0-A1,B0-B1 --accurate --no-keep-hevc -o cut.mp4`.
   Apoi `scale=1080:1920,fps=30,tpad=stop_mode=clone:stop_duration=2.2` pentru cardul final; vocea separat
   (`highpass=f=90,acompressor=threshold=-20dB:ratio=2.5`).
5. **Grafica** (copie din proiectul-model, schimbi doar textele și timpii):
   - bandă roșie „ȘTIRE DE ULTIMĂ ORĂ” + titlu alb Anton 76 px, **maxim ~24 de caractere** (altfel se taie), care se schimbă la fiecare tăietură de scenă (`#h1/#h2/#h3`);
   - „● LIVE · CONSTANȚA” cu punct roșu care clipește + cronometru condus de timeline (seek-safe);
   - ticker bleumarin cu etichetă galbenă „COFFEE TALK”, la **`bottom: 360px`** (mai jos îl acoperă interfața Instagram);
   - subtitrări **un singur cuvânt**, Anton 150 px, majuscule, la `top: 1110px`; cuvintele-cheie galbene `#ffd400` cu pop mai mare;
   - glitch pe fiecare salt de scenă: RGB (screen) + bliț alb + 4 pași de shake + titlul nou; punch-in 1,12–1,16× pe 2–3 cuvinte-cheie;
   - final: bandă roșie jos „LIKE + FOLLOW · @COFFEE_TALK_CTA”, apoi card „URMEAZĂ / STAȚI GEANĂ PE CONT!” + logo + adresă; banda de sus rămâne.
   - Fonturi: link Google Fonts `Anton` + `Oswald:wght@600` în `<head>`. Spații între `<span>`-uri: `&nbsp;` (altfel se lipesc).
6. **Sunet** (`tools/build_audio.py`): bas + whoosh pe deschidere, whoosh pitch-uit + bas pe fiecare glitch, pop-uri pe punch-in,
   „Lofi Coffee Shop” de la 40 s, −22 dB sub voce, urcă pe card. Fără voce AI: vocea lor originală.
7. **Randare + livrare:** `npx --yes hyperframes@0.8.197 render -o ../render_raw.mp4`, apoi
   `loudness.py render_raw.mp4 -I -14 --tp -1.5 -o exports/<nume>_9x16.mp4`, `check.py <export> --platform reels`
   (trebuie fără FAIL) și `look.py <export> --tiles 4x3` → te uiți la foaie înainte să-i arăți.
   Avertismentele HyperFrames „content_overlap” (ticker) și „text_occluded” (card final) sunt intenționate.

## Clipuri cu text deja ars în imagine (editate de alții)
Ia doar bucata nouă. Măsoară unde e textul ars (pixeli galbeni/albi pe un cadru) și acoperă-l cu grafica știrii:
banda roșie de sus se lărgește (`#tagx`, 960 px) peste eticheta lor, banda „LIKE + FOLLOW” (y 1262–1380) peste subtitrarea lor.

## Descriere (Instagram)
```
🚨 ȘTIRE DE ULTIMĂ ORĂ 🚨
<ce s-a întâmplat, 1–2 fraze, „Ați cerut, am ascultat…”> ✨
<întrebare pentru comentarii> 👇
📍 Str. Avram Iancu 15, Constanța

#coffeetalk #constanta #<subiect>
```
Vocea contului: `~/.claude/instagram/voice.md`.
