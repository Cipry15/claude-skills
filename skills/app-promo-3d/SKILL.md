---
name: app-promo-3d
description: Ciprian's recipe for a 3D phone promo of an app (like the NeonPulse promo) made in HyperFrames - a story intro (person at a desk, phone on the desk, a hand lifts it), then the app's real screens rebuilt in HTML on a tilted CSS-3D phone, cards popping out of the screen, voiceover, music and sound on every action. Use when Ciprian asks for a promo, ad or showcase video of an app or website, or wants to continue or change the NeonPulse promo. Use together with hyperframes and video-use.
---

# Promo 3D pentru o aplicație (rețeta NeonPulse)

Se folosește **împreună cu `hyperframes`** (contractul de randare) și cu regulile din `video-use`. Proiectul model: `~/Ai video editor/raw/edit_neonpulse-promo/` (pe hard-ul Slim). Istoricul complet: Obsidian `Proiecte/Video Editing Setup.md` și `Proiecte/Istoric discuții video.md`.
Dacă Ciprian cere altceva într-o sesiune, are prioritate ce cere el. Deciziile noi se notează în Obsidian.

## Înainte de orice

1. Citește nota Obsidian `Video Editing Setup.md`. Verifică dacă hard-ul Slim e conectat (`/Volumes/Slim`); dacă nu, oprește-te și cere-l.
2. Pentru NeonPulse: proiectul există deja. **Nu-l reface de la zero**, pornește din `src/promo.tpl.html` (fă întâi un backup în `gen/promo.tpl.before-<ce schimbi>.html`).
3. Aplicația reală cere login: **Ciprian se loghează singur** în browserul din app. Claude nu introduce parole și nu face conturi.
4. Nu arăta date personale (tranzacții cu Mama, Tata, Iubita etc.), doar totaluri. Numele utilizatorului din video: **„Josephs M.”**.

## Structura care a mers (33,2 s, 9:16, 60 fps)

1. **Birou cu om (0–1,95 s):** imagine FLUX cu un tânăr pe scaun de gaming la birou, telefonul aprins pe birou. Push-in lent, apoi zoom rapid în telefon + whoosh.
2. **Haos (1,95–3,2 s):** telefonul văzut de sus pe birou (biroul acoperă tot cadrul, fără margini goale), vibrează cu 3 notificări de stres pe lock screen. O mână îl ridică, biroul cade din cadru, fundalul (camera) se estompează.
3. **Control (de la O = 3,2 s):** aplicația, câte o scenă pe tab, cu text mare la persoana I sus:
   - Settings: toggle-uri bifate, „I set it up my way.”
   - Notificare care iese din telefon: „Now I never miss a thing.”
   - Finance: card Net Profit iese în 3D, grafic verde care crește: „My money? Finally growing.”
   - Fitness: seturi bifate, card PR + ganteră 3D: „Every set logged. Every record beaten.”
   - Nutrition: scrie ce a mâncat, cardul „Calculated for you” cu kcal/macro: „I type what I ate. It does the math.”
   - University: examen programat, restanță: „Exam booked. Retake? Under control.”
4. **Final:** dâră neon + flash → logo, slogan, „Try it free”.

## Cum e construit

- **Un template, mai multe proiecte:** `src/promo.tpl.html` → `tools/build_pages.py` scrie RO (`index.html`, `vertical/`) și EN (`en/`, `en/vertical/`). Textul e scris în română în template, iar EN se face prin înlocuiri în `build_pages.py`. **Varianta în română există deja**: pentru o versiune RO se schimbă vocea și exportul, nu template-ul.
- **Ecranele aplicației refăcute în HTML** după aplicația reală: aceleași culori (#0d0d0f, card #12121a, mov #a855f7 / #7c3aed), iconițe lucide, CSS-ul aplicației în `capture/app.css`, la 2× ca să fie clare în 3D.
- **3D din CSS** (perspective + preserve-3d), fără Three.js. Cardurile care ies din ecran sunt frați ai ecranului, nu copii (overflow:hidden aplatizează 3D-ul).
- **Două timeline-uri GSAP:** `main` (intro-ul) și `tl` (scenele aplicației, pus la O = 3,2 s). Ajutoare din template: `cam()` mișcă camera, `page()` schimbă tab-ul, `toggle()`, `typeIn()`, `count()`, `capIn()` pentru texte, `tapAt(x, y, at)` pentru cercul de apăsare.
- **Imagini:** generate local cu FLUX (mflux, gratuit), sursele și prompturile în `gen/`, cele folosite în `assets/img/`. Mâna e decupată cu `npx hyperframes remove-background`.
- **Sunet:** `tools/build_audio.py` → `assets/audio/mix_en.wav` (muzică sintetizată, voce, sunete pe fiecare acțiune: vibrație, whoosh, tap, pop, hit pe logo).

## Greșeli pe care le-am făcut deja (verifică-le de fiecare dată)

- **Apăsările trebuie să pice exact pe buton:** folosește `tapAt(...pos("#id"), at)`, nu coordonate scrise de mână. Dacă pagina e derulată, scade scroll-ul.
- **Imaginile generate pot avea obiecte în plus:** mâna FLUX avea propriul telefon, care cobora odată cu ea. Verifică fiecare PNG pe fundal închis înainte să-l folosești.
- **Nimic dublat:** ora „9:41” apare doar în bara de stare, nu și în antetul aplicației.
- **Textele de tip „gol” dispar când apare conținutul** (ex. „Empty — tap to add food” sub mâncarea adăugată).
- **Fără jumătăți de fundal:** imaginea de birou sau cameră trebuie să acopere tot cadrul la orice unghi al camerei.
- **Monedă și cifre consistente:** dolari: Income $12,837, Expenses $9,412, Net Profit $3,425, Available cash $1,856. Diferențele trebuie să dea corect.
- `check` prinde doar erorile de sintaxă; dacă scena îngheață în snapshot, rulează `validate`.

## Verificare și export

1. `npx hyperframes snapshot --at <timpi> --no-end -o ../../verify/<nume> .` din `en/vertical/`, apoi te uiți la cadre.
2. `npx hyperframes render --fps 60 --quality delivery -o <cale absolută> .`
3. Loudnorm în 2 treceri: −14 LUFS, TP −1,5, linear, video copiat, AAC 256k, `+faststart`.
4. Extrage cadre din fișierul final și uită-te la ele. Sunetul doar îl măsori, nu-l poți asculta, deci spune asta.
5. **Un singur export:** `exports/neonpulse-promo_EN_9x16.mp4`, doar engleză și doar 9:16. Varianta veche și render-ul brut merg la Coș prin Finder (osascript), nu se șterg definitiv.
6. Actualizează Obsidian (nota de setup + `Istoric discuții video.md`) și copiază chat-ul în `chat/` pe Slim.

## Voce

- ElevenLabs e pe planul **Free**: vocea (Brian, eleven_multilingual_v2) e doar de test, iar pentru publicare se regenerează pe un plan plătit.
- Cheia stă doar în `~/Developer/video-use/.env` și nu se afișează niciodată.
- Clonarea vocii partenerului se face doar cu acordul lui.

## Status (2026-10-26)

**Terminat momentan.** Ciprian revine mai târziu cu altă voce și alt text, poate în română. Atunci pornești de la varianta RO din template (`index.html` / `vertical/`), scrii textul nou cu el, generezi vocea și refaci `build_audio.py`.

## Voci: VoiceStudio (din 27.10.2026)
Orice voce reală se generează cu **VoiceStudio** (VoxCPM2, Apache-2.0; API `http://127.0.0.1:3900`; detalii în `~/.claude/CLAUDE.md` → „Voices: VoiceStudio” și Obsidian `Video Editing Setup.md`). Nu Kokoro / ElevenLabs / edge-tts decât dacă cere Ciprian. Română → întreabă (VoxCPM2 nu are română; OmniVoice e necomercial).
