---
name: orbit-premium
description: Cum lucrezi la aplicația Orbit a lui Ciprian (~/Developer/orbit, Next.js pe Vercel) ca să arate și să se simtă premium - sistemul de design peste tema de Crăciun, sunete, jocuri din zona Creier, cursuri, planul de mese cu poze din catalog, verificare pe ecran de telefon și publicare. Folosește-l la orice cerere de tipul „fă aplicația să arate mai bine”, „adaugă un joc”, „pozele de la mâncare”, „refă pagina X” în Orbit.
---

# Orbit premium – cum gândești și cum lucrezi

Scris de Claude Fable 5.2 pe 2026-11-12, după redesignul „de 1000 de ori mai bine”. Scopul: orice model (inclusiv Opus 5.5) să continue în același stil și cu aceleași decizii.

## 1. Ce vrea Ciprian (nu se renegociază)
- **Tema de Crăciun rămâne.** A respins explicit o temă nouă („Cosmos”). Îmbunătățirile se pun PESTE tema existentă, nu în locul ei.
- Premium = adâncime (sticlă, umbre în straturi), tipografie mare și strânsă, un element memorabil pe ecran, sunet și mișcare ca răspuns la atingere. Nu = mai multe culori sau mai multe carduri.
- Vorbește româna, vrea rezultatul făcut, nu întrebări. A dat toate aprobările pentru modificări în aplicație. Totuși: nu introduci parole/chei, nu accepți termeni în locul lui, nu dai sfaturi de investiții.
- Vrea să vadă progres: spune în 1 propoziție ce faci la fiecare etapă.

## 2. Unde e fiecare lucru
- Cod: `~/Developer/orbit`, branch `feat/orbit-v1`. Live: https://orbit-iota-ruddy.vercel.app. Deploy: `vercel deploy --prod --yes`.
- Previzualizare locală fără login: `ORBIT_DEV_NOAUTH=1 npm run dev -- -p 3123` (utilizator „dev”, scrie în baza reală Upstash). Oprește cu `pkill -f "next dev -p 3123"` înainte de `next build`.
- `src/app/globals.css` = baza + temele. **`src/app/premium.css` = stratul premium** (importat după globals în `layout.tsx`). Stilurile noi se adaugă AICI, pe secțiuni comentate.
- `src/lib/sound.ts` (`play("tap"|"check"|"good"|"bad"|"move"|"win"|"lose"|"start"|"flip"|"pour")`, `note(i)`), `src/components/SoundTaps.tsx` (tap global; pune `data-quiet` pe elementele care au sunetul lor).
- `src/components/DayOrbit.tsx` = orbita zilei de pe Acasă (inel de 24 h cu arce pe activități).
- Jocuri: `src/app/creier/<joc>/page.tsx`, cadru comun `src/components/GameShell.tsx` (`GameShell`, `GameEnd`, `fmtTime`); recordurile în KV `games`.
- Cursuri: `src/lib/courses.ts` (catalog public), `src/lib/courseContent.ts` (lecții, doar pe server), progres în KV `courseprog`.
- Mâncare: `src/lib/dishes.ts` (catalogul de preparate), poze `public/food/<id>.webp`, ruta `src/app/api/food/plan/route.ts`, afișare `src/components/MealPlanView.tsx`.
- Traduceri: texte noi în română → adaugă-le în `src/lib/dict.ts` (DICT exact, PATTERNS pentru numere). Fragmentele din jurul `{variabilelor}` JSX sunt noduri text separate.
- Jurnal de lucru: `/Applications/your brain/Proiecte/Lucrari/Orbit – redesign premium.md` (jurnalul vechi rămâne arhivat în `Echipa AI/Lucrari/`, doar de citit).

## 3. Regulile de design (verifică-le înainte să scrii CSS)
1. **Un singur lucru îndrăzneț pe ecran.** Acasă = orbita zilei. Creier = cardul mare „Test de IQ”. Curs = coperta colorată. Restul e liniștit.
2. Carduri: `.card` are deja sticlă + fond `color-mix(var(--surface) 62%)` ca textul să rămână lizibil peste fundalul pictat. Nu face carduri transparente peste scenă.
3. Fără etichete MAJUSCULE monospace. `.eyebrow` e text mic, normal. Numerele mari folosesc `var(--font-display)` (Fraunces), `letter-spacing` negativ.
4. Culorile vin din tokenuri: `--accent` (roșu merișor), `--gold`, `--pine`, `--ink`, `--muted`, `--surface`, `--glass`. Culori fixe doar pentru „uși”/coperți (gradient propriu prin `--d1/--d2`, `--c`, `--g1/--g2`).
5. Butonul principal: `.btn.primary` (gradient + strălucire). Un singur buton principal pe card.
6. Mișcare: o singură animație la încărcare (`rise`, DOAR transform – niciodată `opacity: 0` la intrare, altfel conținutul poate rămâne invizibil). Restul animațiilor răspund la o acțiune (pop la bifare, flip la litere, shake la greșeală). Respectă `prefers-reduced-motion`.
7. Telefon întâi: verifică la 375×812. Bara de jos acoperă ~96 px; elementele lipicioase stau la `bottom: calc(env(safe-area-inset-bottom) + 92px)`.
8. Text: propoziții scurte, la persoana a II-a, fără „Submit”. Stările goale spun ce să faci.

## 4. Cum adaugi un joc (rețetă)
1. `src/app/creier/<nume>/page.tsx`, `"use client"`, în `GameShell` (titlu, o propoziție de reguli, `stats`).
2. Starea jocului în `useState`; **nu pune efecte secundare în funcția de update a lui `setState`** (în dev rulează de două ori → scor dublu). Pentru valori citite în callback-uri folosește `useRef`.
3. Sunete: `play("start")` la început, `good/bad/move` pe parcurs, `win/lose` la final; containerul jocului are `data-quiet`.
4. Recordul: `games.update(g => ({ ...g, <cheie>: Math.max(...) }))`.
5. Final: `<GameEnd big line onAgain />`.
6. Card în `src/app/creier/page.tsx` (emoji, titlu, subtitlu, record, două culori), stiluri în `premium.css` la „Brain games”, traduceri în `dict.ts`.
7. Nu copia un joc existent cu nume și aspect (ex. nu „2048”/„Wordle” ca atare): aceeași mecanică, nume și aspect proprii (Fuziune = globuri de Crăciun; Cuvântul = cuvinte românești).

## 5. Poze de mâncare (ce a mers și ce nu)
- NU merge: Pollinations (calitate slabă, filigran, 1 poză/45 s), API-ul Gemini pentru imagini (cotă 0 pe planul gratuit), TheMealDB după nume (poze care nu se potrivesc).
- MERGE: **aplicația Gemini din Chrome (contul Pro „Cipry”)**. Ceri o planșă 16:9 cu 12 preparate (4 coloane × 3 rânduri, linii albe subțiri, aceeași masă de lemn, lumină naturală, 45°). Iese 2752×1536 → fiecare celulă ~688×512.
  - Promptul: vezi `Orbit – redesign premium.md` (secțiunea Note) sau reconstruiește-l din câmpul `en` al fiecărui preparat.
  - Descarci cu butonul „Descarcă imaginea la dimensiunea completă”, muți planșa în `/Volumes/Slim/Ai video editor/raw/orbit-mancare/sheetN.jpeg`.
  - Decupezi: `python3 scripts/cut-food-sheet.py <planșă> id1 … id12` (în ordinea de citire; `-` sare o celulă). Rezultatul: `public/food/<id>.webp` 800×600.
  - Deschide 1–2 poze decupate și planșa micșorată ca să verifici că grila e dreaptă.
- Planul de mese alege DOAR din catalog (`dish` = id). Preparat nou = rând nou în `dishes.ts` + poza lui. Fără poză, cardul arată doar emoji-ul mesei (nu se strică nimic).
- Viteză: `gemini(prompt, { json: true, fast: true })` pune modelele „lite” primele; nu mai face cereri de rețea pentru poze în rută.

## 6. Ordinea de lucru la o cerere mare
1. Scrie lista de pași în nota de lucru din Obsidian și bifează pe parcurs (dacă se termină limita, continuarea pornește de acolo; programează un cron de reluare când Ciprian cere).
2. Design/CSS → componente → pagini → sunete → traduceri.
3. După fiecare bucată: `npx tsc --noEmit -p .`, apoi captură la 375 px în panoul Browser. Uită-te efectiv la captură și repară ce e ilizibil.
4. Commit pe bucăți (mesaj în română, ce s-a schimbat pentru utilizator).
5. `npx next build` → `vercel deploy --prod --yes`.
6. Notează decizia în jurnalul de lucru Orbit (`Proiecte/Lucrari/`).
7. Raportul către Ciprian: ce s-a schimbat, pe ecrane; ce ai verificat și ce nu; ce are el de făcut.

## 7. Capcane întâlnite
- `vercel integration add` rescrie `.env.local`; cheia Gemini a aplicației e „sensitive” și nu se poate trage local → AI-ul se testează doar în producție.
- Animațiile cu `opacity: 0` par „pagină goală” în panoul Browser ascuns.
- `vercel env pull` nu aduce `GEMINI_API_KEY`; cheia locală din `~/.config/gemini/api_key` vede modelele de imagini, dar are cotă 0.
- Butoanele Clerk iau culoarea textului din `formButtonPrimary.color`, nu din variabile.
- `ImageResponse` (iconița) cere `display: flex` pe fiecare div cu copii.
