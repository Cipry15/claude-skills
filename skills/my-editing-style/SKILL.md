---
name: my-editing-style
description: Ciprian's short-form editing style for Coffee Talk (Reels / TikTok / Shorts, 9:16). Use every time you edit a video for Ciprian, together with video-use. Authentic phone-shot entrepreneur vlog, natural pacing, pretty captions, one title per video, iris / torn-paper transitions, ambient music under the voice.
---

# Stilul meu de editare (Coffee Talk)

Se folosește **împreună cu skill-ul `video-use`**: video-use dă procesul și regulile tehnice, acest fișier dă gustul.
Referințe: `~/Ai video editor/references/` (DebT1Q4NnUP = Midnight Curse, Dd4lLBwNWRE = „ocupați”, Dd_PMH5tUEe = vlog moto).
Dacă ceva de aici se bate cap în cap cu ce cere Ciprian într-o sesiune, are prioritate ce cere Ciprian. Deciziile noi se notează în Obsidian: `/Applications/your brain/Proiecte/Video Editing Setup.md`.

## Esența

Vlog autentic de antreprenor, filmat pe telefon: oameni reali, cafenea reală, energie bună. **Nu** „talking-head tăiat pe repede-înainte”. Totul trebuie să pară natural, doar mai strâns și mai frumos.

## Format

- 1080×1920, 30 fps, H.264, AAC. Durată tipică 15–25 s; vlogurile pot ajunge la 40–45 s.
- Apar **amândoi** (Ciprian și colegul). Fără presupuneri despre cine e cine: întreabă dacă contează pentru titlu sau CTA.
- Fișiere de lucru în `~/Ai video editor/raw/edit/`, finalul în `~/Ai video editor/exports/AAAA-LL-ZZ_<subiect>.mp4`.

## Ritm și tăieturi

- Structura tipică: **start rapid** (3–5 cadre de 1–3 s), apoi **o bucată lungă de vorbit** de 7–10 s fără tăieturi, cu **rafale scurte de B-roll** (0,4–0,6 s, de ex. foc, grătar, produs) și revenire imediată la vorbitor.
- Lungime medie a cadrului: ~2–3 s pe reels scurte, ~5 s pe vloguri.
- **Pauze** (regula lui Ciprian):
  - 0,1–0,5 s → **se lasă așa**, e ritmul natural;
  - 0,5–1 s → se scurtează la ~0,3–0,4 s;
  - ≥ 1 s (de ex. 1,2 s) → **se taie și se lipește**.
- Nu tăia respirațiile și nu tăia în mijlocul frazei. Jump cut-urile sunt rare; când există, schimbă și încadrarea (alt unghi sau ~1,15× punch-in) ca să nu sară imaginea.

## Zoom / punch-in

- Puține și subtile: 1,1–1,3×, pe ideea-cheie sau pe CTA-ul de la final.
- Restul energiei vine din filmare (unghiuri de jos, camera în mână, obiecte aruncate spre cameră), nu din zoom-uri artificiale.

## Text și subtitrări

- **Subtitrări: DA**, frumoase și ușor de citit, nu agresive:
  - 2–3 cuvinte pe rând, sans-serif bold, alb cu contur sau umbră fină, în zona sigură (deasupra ~30% de jos, nu peste față);
  - animație scurtă (pop / fade de ~0,1 s); cuvântul-cheie poate fi evidențiat în culoarea accent (cyan-ul din titluri);
  - uneori merge doar text simplu, fără animație: alege ce arată mai bine pentru clip.
- **Un singur titlu** pe video, care spune povestea într-o frază, în primele 2–5 s sau când apare produsul. Două stiluri dovedite:
  1. **pată cyan pictată cu pensula** + text alb sans-serif, efect de mașină de scris, sus (ex. „Antreprenor la 20 de ani”);
  2. **etichetă de hârtie ruptă** bej + text închis, în treimea de sus (ex. „Midnight curse”, când apare produsul).
- Titlul și subtitrările nu se suprapun: subtitrările coboară sau dispar cât stă titlul.
- Tehnic: ffmpeg-ul de la Homebrew **nu are libass**, deci `render.py --build-subtitles` nu merge. Fă subtitrările și titlurile ca **overlay** (HyperFrames → webm transparent, sau secvență PNG din PIL) și pune-le ultimele în lanțul de overlay-uri (Hard Rule 1).

## Tranziții și grafică

- Tranziții cu personalitate, **maxim 1–2 pe video**, la schimbarea de loc sau de scenă:
  - **iris / cerc** care se închide spre negru și se deschide pe scena nouă;
  - **reveal de hârtie ruptă**.
- Le poți reface sau modifica (stil CapCut / Edits): HyperFrames registry are tranziții gata făcute; altfel ffmpeg sau PIL.
- Fără emoji, fără sticker-e și fără pop-up-uri decât dacă le cere Ciprian.

## Culoare

- Look nativ de iPhone. Fără grade creativ: cel mult `grade.py` în modul auto sau `subtle`, ca să egalezi clipurile între interior (cald, neon Coffee Talk) și exterior (lumină naturală). Skin tone-urile rămân naturale.

## Audio și muzică

- **Muzica o pune Claude în fișier.** Întreabă ce piesă vrea sau propune două variante contrastante.
- **Sub voce**, muzica e **ambientală**: aproximativ −18 până la −22 dB față de voce, ca să nu acopere nimic.
- **Unde nu se vorbește** (B-roll, montaj, final), muzica poate urca până aproape de nivelul vocii.
- Fade de 30 ms la fiecare tăietură; master final la −14 LUFS, true peak ≤ −1 dBTP (referințele au −14,1 până la −14,7 LUFS).
- Fără efecte sonore la fiecare tranziție. Un whoosh discret e ok doar pe un iris sau o hârtie ruptă.

## Voce AI (când Ciprian cere)

- Variantă aprobată pe 24.10.2026: sunetul original se șterge, se scrie un text scurt, natural, în română, pe baza a ce s-a spus în filmare, citit de vocea ElevenLabs **Liam** (`TX3LPaxmHKxFdv7VOQHJ`, `eleven_multilingual_v2`, `language_code: ro`, endpoint-ul `with-timestamps`, ca să ai timpii cuvintelor pentru subtitrări).
- Textul se arată lui Ciprian **înainte** de montaj. Imaginea se taie pe voce.
- Șablon de montaj: `~/Ai video editor/raw/edit/build.py` (extragere pe segmente → overlay PIL → mix voce + muzică → loudnorm).

## Hook (primele 3 secunde)

- Fără intro, fără logo, fără ecran negru: **direct cineva care vorbește la cameră, deja în mișcare** (gest spre cameră, produsul în mână, casca).
- Un obiect intrigant în cadru din prima secundă.
- Titlul (dacă există) intră în primele 2–5 s.

## Verificare înainte să-i arăt

Pe lângă self-eval-ul din video-use, verifică:
- nicio pauză ≥ 1 s rămasă, iar pauzele scurte sunt păstrate;
- subtitrările se citesc pe telefon și nu acoperă fața sau titlul;
- muzica nu acoperă vocea (măsoară nivelul pe secțiuni);
- primul cadru e deja „viu”.

## Voci: VoiceStudio (din 27.10.2026)
Orice voce reală se generează cu **VoiceStudio** (VoxCPM2, Apache-2.0; API `http://127.0.0.1:3900`; detalii în `~/.claude/CLAUDE.md` → „Voices: VoiceStudio” și Obsidian `Video Editing Setup.md`). Nu Kokoro / ElevenLabs / edge-tts decât dacă cere Ciprian. Română → întreabă (VoxCPM2 nu are română; OmniVoice e necomercial).

## Instagram Coffee Talk (@coffee_talk_cta, din 07.11.2026)
- Cont: **@coffee_talk_cta** („CoffeTalk”, 517 urmăritori, 153 postări la 7.11); TikTok @coffee_talk_ct.
- Bio: „☕ Specialty coffee by day, wine & spritz by night. 🌿 Your cozy spot for good talks & slow sips. 🕒 L–V: 08:00–20:00 | S–D: 08:00-18:00 👇 Menu & News” · Strada Avram Iancu nr. 15, Constanța 900175.
- Vocea completă a contului (ton, produse, prețuri, CTA-uri): `~/.claude/instagram/voice.md` – o folosesc și skill-urile `/ig-*` (ig-caption, ig-reel, ig-human...).
- **Descrierea** pe care o las la fiecare video: în română, hook scurt („Ne-ați cerut… / V-am promis…”), 1–2 fraze concrete, adresa sau CTA („Dă tag cuiva! 👇”, „Stați geană pe cont!”), emoji 1–3, hashtag-uri pe rândul de la final: `#coffeetalk #constanta` + unul de subiect.
- **Tăieturi la filmările lor:** taie numărătoarea „3, 2, 1” de la început (se aude și șoptit, Whisper o poate rata – uită-te la waveform) și frazele încurcate/reluate; la un salt de loc după o tăietură pune iris.
