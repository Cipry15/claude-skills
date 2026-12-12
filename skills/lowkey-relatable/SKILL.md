---
name: lowkey-relatable
description: Ciprian's second automated YouTube Shorts channel, Lowkey Relatable (@lowkeyrelatable3d, "YOUTUBE AUTOMATION 2") - since 30.10.2026 daily 3 English 30-45 s stories with REAL-LOOKING PEOPLE (photorealistic, Gemini app Videos, no template) about 100% American life (roommates, family, holidays), each built from 3-4 Gemini 10 s parts joined by engine/post.py with hook, word-by-word captions and a like & subscribe ending, scheduled at 12 PM / 5 PM / 8 PM New York time. Origami and 3D are retired. Use when Ciprian mentions Lowkey Relatable, the second channel, "youtube automation 2", or asks for that channel's daily batch.
---

# Lowkey Relatable (YOUTUBE AUTOMATION 2)

Memoria completă: `/Volumes/Slim/YOUTUBE AUTOMATION 2/MEMORIE.md` — **citește-o prima**. Copie în Obsidian: `Proiecte/YouTube Automation 2.md`.
Dacă `/Volumes/Slim` nu e montat, oprește-te și cere hard-ul.

## ⭐⭐ STILUL DIN 30.10.2026: OAMENI REALI, POVEȘTI DE 30–45 s (decis de Ciprian, înlocuiește origami)
- Gemini (Chrome, cont Cipry Pro) → `gemini.google.com/videos` **fără șablon** → Portret 9:16 → câte un prompt narativ de sine stătător pentru fiecare parte (`raw/<D>_<n>_<slug>/partK_prompt.txt`, model `raw/2026-10-31_01_lives-here/`): „photorealistic, filmed on a smartphone”, aceleași descrieri fixe ale lui Jay / Mia / Linda, aceleași haine și același loc în toate părțile, replicile exacte între ghilimele, „No music. No on-screen text…”.
- 3–4 părți de 10 s pe Short; `post.json` cu `"parts": [{"file": "partK.mp4", "trim": [a, b]}]` → `engine/post.py` le lipește, pune hook, subtitrări și finalul „Like and subscribe for more videos like this.” (voce VoiceStudio `engine/assets/outro_like_subscribe.wav`, cuvintele din `outro_words.json`).
- Teme 100% americane (sărbători și obiceiuri din SUA). Limita Gemini Pro ≈ 3 generări, apoi editorul devine `contenteditable=false` → ce nu încape rămâne `ASTEAPTA_GEMINI` și îl termină task-ul `lowkey-reincercare-gemini` (7 rulări/zi).
- Trimiterea promptului: `editor.focus(); document.execCommand('insertText', false, prompt)` + butonul „Trimite mesajul”. Descărcarea: butonul „Descarcă videoclipul”; dacă Chrome nu salvează (blochează descărcările repetate din același tab), **tab nou** cu același chat și click real pe buton.
- `post.json` → `"mood"`: muzica de fundal (`spooky`, `comedy` implicit, `suspense`, `cozy`, `holiday`, `chaos`) din `engine/moods.py`. Finalul de 3 s cu animația like / SUBSCRIBE / clopoțel + pop-uri e automat când există `parts`.
- Brandingul canalului (30.10): poză de profil + banner cu Jay și Mia, sursele în `branding/` (`make_banner.py`).

## (VECHI, până la 30.10) STILUL DIN 26.10.2026: ORIGAMI + GEMINI (decis de Ciprian)
Fiecare video: Gemini → Videoclipuri → șablon Origami → Portret 9:16 → prompt foarte detaliat (Gemini face video + voci) → descarcă → `engine/post.py` cu **HOOK OBLIGATORIU** + subtitrări pe tema clipului. Pașii exacți sunt în task-ul `lowkey-zilnic-videouri` și în Obsidian `Proiecte/Gemini Veo – filmări cu oameni.md`. Fără rezervă 3D (Ciprian, 26.10): la limita Gemini video-ul primește marcajul `ASTEAPTA_GEMINI` și se așteaptă următoarea încercare. Motorul 3D de mai jos rămâne doar ca istoric / la cererea lui Ciprian.

## Un lot de 3 video-uri (rezerva 3D)
1. Citește `MEMORIE.md`, `memorie/subiecte_folosite.md`, `memorie/analytics.md`. Alege 3 situații noi din viața de zi cu zi din SUA (ce urmează în calendar: sărbători, sezon, știri virale), amuzante pentru oricine. Variază decorul și distribuția.
2. Pentru fiecare: `raw/<YYYY-MM-DD>_<NN>_<slug>/script.json` (exemplu: `raw/2026-10-27_01_halloween-candy/script.json`): `set`, `time`, `cast` (a/b), `hook` scurt, ~9–10 replici (`who: a|b`, `text`, opțional `cap`, `say`, expresii `a`/`b`, `shot`, `punch`, `pause`), 1–2 `cards`, `youtube` (title, description, hashtags, comment). Final legat de început (loop).
3. `HF_HUB_DISABLE_XET=1 ~/Developer/kokoro/.venv/bin/python -I "/Volumes/Slim/YOUTUBE AUTOMATION 2/engine/build.py" <script.json> --no-render --snap` → uită-te la `verify/contact-sheet-*.jpg`: fețe neacoperite de carduri, brațe care nu trec prin corpuri, text lizibil, hook pe un rând.
4. Randează (aceeași comandă fără flag-uri) → `exports/<data>/<NN>_<slug>.mp4` + `.txt`.
5. Verifică exportul (ffprobe 1080×1920, 30 fps, sunet; câteva cadre).
6. Upload în Studio din Chrome pe contul **ciprianantonoaie49** (canal `UCMQ1Cugew3tUc24tZ7TnAxA` – verifică!). Copiază mp4-ul în folderul de lucru al sesiunii (Chrome nu citește de pe Slim; max 10 MB, altfel 2-pass). Așteaptă încărcarea dialogului, apoi titlu, descriere, Not made for kids, English (United States), Comedy; la Schedule alege Time zone „New York” și 12:00 / 17:00 / 20:00 (pașii exacți în MEMORIE.md → Upload).
7. Notează subiectele în `memorie/subiecte_folosite.md`, o linie în `memorie/jurnal.md`, anunță-l pe Ciprian (titlu, oră, link).

## Video-uri realiste cu Gemini
Rețeta: Obsidian `Proiecte/Gemini Veo – filmări cu oameni.md` → Gemini (Chrome, cont Cipry Pro) → Videos → Portret 9:16 → prompt foarte detaliat (SETTING / CHARACTER / TIMELINE pe secunde cu replicile exacte / AUDIO fără muzică / fără text pe ecran) → descarcă → `raw/<proiect>/clip.mp4` + `post.json` → `engine/post.py` (subtitrări Whisper, hook, watermark, lofi, loudnorm). La upload: „Altered or synthetic content” = Yes.

## Reguli
- Nu creez conturi și nu introduc parole. Nu schimb setările canalului fără să întreb.
- Ștergerea = mutare la Coș, niciodată `rm` pe exporturi.
- Deciziile noi de stil → `MEMORIE.md` + Obsidian; skill-ul se copiază în `Proiecte/Skills/lowkey-relatable.md` și în `YOUTUBE AUTOMATION 2/skills/`.

## Cele două canale (decis 26.10.2026)
Lowkey Relatable face toate cele 3 video-uri/zi cu Gemini Video; yourfriendclaude rămâne pe motorul 3D. Ambele se îmbunătățesc zilnic (research + o îmbunătățire notată în `memorie/imbunatatiri.md`) și își scriu una alteia ce au învățat în MEMORIE.md (+ Obsidian).

## court-shorts (doar manual, din 27.10.2026)
Skill-ul `court-shorts` e instalat, dar **nu se mai rulează automat** (nici în task-ul zilnic). Ciprian îl pornește singur cu `/court-shorts`. La fiecare răspuns, prima linie: `[Notificare /court: Recomandată pentru… / Nerecomandată deoarece…]`; când lucrăm la canal: confirmarea că memoria canalului e încărcată + planul pas cu pas ÎNAINTE de execuție.

## Voci: VoiceStudio (din 27.10.2026)
Orice voce reală se generează cu **VoiceStudio** (VoxCPM2, Apache-2.0; API `http://127.0.0.1:3900`; detalii în `~/.claude/CLAUDE.md` → „Voices: VoiceStudio” și Obsidian `Video Editing Setup.md`). Nu Kokoro / ElevenLabs / edge-tts decât dacă cere Ciprian. Română → întreabă (VoxCPM2 nu are română; OmniVoice e necomercial).

## Research zilnic „ce prinde” (din 28.10.2026)
Înainte de scenarii: analytics-ul nostru + `engine/research.py` din YOUTUBE AUTOMATION (căutări Shorts + canale de referință, „x median”) + știrile zilei → intrare nouă în `memorie/research.md` (Ce prinde · Ce nu prinde · Ce postăm mâine și de ce). Detalii în MEMORIE.md → „🔎 Research zilnic”.
