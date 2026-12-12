---
name: youtube-automation
description: Ciprian's automated YouTube Shorts channel (YOUTUBE AUTOMATION, also posted on @yourfriendclaude) - daily 3 English low-poly 3D skits about vibe coding with a naive dev and Claude (orange block mascot), made end-to-end with engine/build.py (VoiceStudio/VoxCPM2 voices, Kokoro fallback + Three.js in HyperFrames). Use when Ciprian asks for new channel videos, the daily batch, descriptions, the end-of-day cleanup, or changes to the skit style.
---

# YouTube Automation (skit-uri 3D zilnice)

Memoria completă: `/Volumes/Slim/YOUTUBE AUTOMATION/MEMORIE.md` — **citește-o prima**. Copie în Obsidian: `Proiecte/YouTube Automation.md`.
Dacă hard-ul Slim nu e conectat (`/Volumes/Slim`), oprește-te și cere-l.

## Pași pentru un lot de 3 video-uri
1. Citește `MEMORIE.md` și `memorie/subiecte_folosite.md`. Alege 3 subiecte noi (vibe coding / AI coding / viața de developer), amuzante pentru oricine, nu doar pentru programatori.
2. Pentru fiecare: `raw/<YYYY-MM-DD>_<NN>_<slug>/script.json` (copiază structura din `raw/2026-10-27_01_fix-the-bug/script.json` – **stilul v2**, vezi MEMORIE.md). ~10 replici scurte, 15–20 s, `hook` + `ep`, prima replică = conflictul, `punch: true` pe 2–3 replici, final pe poantă care se leagă de început (loop), 1–2 carduri UI, `youtube.comment`. `date` = ziua pentru care sunt video-urile, `n` = 1..3. Citește și `memorie/analytics.md` – fă mai mult din ce a mers.
3. `~/Developer/kokoro/.venv/bin/python -I "/Volumes/Slim/YOUTUBE AUTOMATION/engine/build.py" <script.json> --no-render --snap` și **uită-te la fiecare `verify/contact-sheet-*.jpg`**: fețe neacoperite de carduri, mâini doar pe birou sau în aer (niciodată prin laptop/ecran/Claude), text lizibil, nimic tăiat urât. Repară în script (shot/card) sau în `engine/skit.tpl.html`.
4. Randează: aceeași comandă fără flag-uri (cu `HF_HUB_DISABLE_XET=1`). Iese `exports/<data>/<NN>_<slug>.mp4` + `.txt`.
5. Verifică exportul: ffprobe (1080×1920, 30 fps, sunet), câteva cadre extrase cu ffmpeg; opțional Whisper local pentru inteligibilitate (`~/Developer/seed-vc/.venv`, gratuit). Niciodată ElevenLabs Scribe.
6. Încarcă și programează în Studio (pașii exacți sunt în task-ul programat `youtube-zilnic-videouri`). Adaugă subiectele în `memorie/subiecte_folosite.md`, o linie în `memorie/jurnal.md`, și anunță-l pe Ciprian (titlu, oră, link).

## Reguli
- Claude încarcă și programează video-urile în YouTube Studio (Chrome, canalul yourfriendclaude, la 14:00 / 18:00 / 22:00, cu o zi înainte, în playlistul „Dev vs Claude (all episodes)”) – cerut de Ciprian pe 26.10.2026. Nu face alte conturi, nu introduce parole, nu schimbă setările canalului fără să întrebe.
- Ștergerea = mutare la Coș (Finder / osascript), niciodată `rm` pe exporturi.
- Deciziile noi de stil se scriu în `MEMORIE.md` + Obsidian, iar skill-ul se copiază în `Proiecte/Skills/youtube-automation.md` și în `YOUTUBE AUTOMATION/skills/`.

## Cele două canale (decis 26.10.2026)
Lowkey Relatable face toate cele 3 video-uri/zi cu Gemini Video; yourfriendclaude rămâne pe motorul 3D. Ambele se îmbunătățesc zilnic (research + o îmbunătățire notată în `memorie/imbunatatiri.md`) și își scriu una alteia ce au învățat în MEMORIE.md (+ Obsidian).

## court-shorts (doar manual, din 27.10.2026)
Skill-ul `court-shorts` e instalat, dar **nu se mai rulează automat** (nici în task-ul zilnic). Ciprian îl pornește singur cu `/court-shorts`. La fiecare răspuns, prima linie: `[Notificare /court: Recomandată pentru… / Nerecomandată deoarece…]`; când lucrăm la canal: confirmarea că memoria canalului e încărcată + planul pas cu pas ÎNAINTE de execuție.

## Voci: VoiceStudio (din 27.10.2026)
Orice voce reală se generează cu **VoiceStudio** (VoxCPM2, Apache-2.0; API `http://127.0.0.1:3900`; detalii în `~/.claude/CLAUDE.md` → „Voices: VoiceStudio” și Obsidian `Video Editing Setup.md`). Nu Kokoro / ElevenLabs / edge-tts decât dacă cere Ciprian. Română → întreabă (VoxCPM2 nu are română; OmniVoice e necomercial).

## Research zilnic „ce prinde” (din 28.10.2026)
Înainte de scenarii: analytics-ul nostru + `engine/research.py` din YOUTUBE AUTOMATION (căutări Shorts + canale de referință, „x median”) + știrile zilei → intrare nouă în `memorie/research.md` (Ce prinde · Ce nu prinde · Ce postăm mâine și de ce). Detalii în MEMORIE.md → „🔎 Research zilnic”.

## Învățat 28.10.2026 (lotul pentru 30.10)
- **Regulă confirmată de 2 ori:** titlu + prima replică = „I asked AI to <cerere simplă>…” / „Claude, <cerere simplă>” cu rezultat absurd (#4 1.240, #7 272 în 2 h).
- **Decor de sezon:** `"decor": "halloween"` în script.json (dovleac, luminițe portocaliu/mov, lilieci). Decoruri noi → `skit.tpl.html`, secțiunea „seasonal decor” + `tickers`.
- **Upload din JS:** `engine/studio_upload.js` – completează dialogul Studio și programează doar dacă toate verificările trec (titlu, nu e pentru copii, playlist, dată prin click în calendar, oră, canal).

## 🎬 Formatul nou din 31.10.2026: „Claude tool explainer” (doar ăsta de acum)
Decis de Ciprian 28.10.2026 (referință Instagram @aimortal.ig). Detaliile și regulile: MEMORIE.md → „🎬 FORMATUL NOU”.
- Un Short = UN tool/skill/repo real pentru Claude, spus prin rezultatul pe care îl dă. **Fără link, fără pași de instalare**, doar numele + ce face. Repo-ul se verifică întâi (`curl -s https://api.github.com/repos/<o>/<r>` + README); coada: `memorie/tools_queue.md`.
- Scenariu: `raw/<data>_<NN>_<slug>/explainer.json` (model: `raw/2026-10-31_01_founder-skill/explainer.json`). 5–6 `beats`: `text` (narator = vocea Claude din VoiceStudio), `cap`, `title` (*cuvinte-cheie* portocalii), `scene`, `props`, `trans`, `pal`, `hold`.
- Scene (`engine/explainer.tpl.html` → `SETS`): `hero` (Claude pe piedestal, `sign`), `sign` (personaj cu pancartă, `text`, `color`), `grid` (`rows`×`cols` cubulețe cu cartonașe `labels`/`cardColors`), `podium` (birou + `plate`, ciocănel care lovește la `hit`), `screen` (monitor cu `title` + `lines` bifate pe rând), `chart` (`bars`, `label`, săgeată), `phone` (notificări `notes`), `flow` (bandă `in` → Claude → `out`), `name` (finalul: `name` + `sub` pe neon). Tranziții: `flash`, `whip`, `zoom`, `wipe`, `cut`. Palete: blue, red, purple, teal, gold, green.
- Build: `HF_HUB_DISABLE_XET=1 ~/Developer/kokoro/.venv/bin/python -I engine/explainer.py <explainer.json> [--no-render --snap]` → `exports/<data>/<NN>_<slug>.mp4 + .txt`. Folosește funcțiile din `build.py` (voci + cache, subtitrări cuvânt-cu-cuvânt, SFX, loudnorm); muzica e un bed mai alert (104 BPM) și fiecare apariție are SFX (pop, typing, ding, slam, riser, impact).
- Camera: `fit(halfWidth)` calculează distanța pentru cadrul îngust 9:16; o scenă nouă își declară lățimea, altfel iese tăiată pe margini. Titlul stă sus (268 px), subtitrarea la 1222 px; subiectul între ele.
- O scenă nouă = o funcție în `SETS` care întoarce `{ cam(lt,u), tick(t,lt,u,talk) }`; sunetele ei se adaugă în `schedule()` din `explainer.py`.
