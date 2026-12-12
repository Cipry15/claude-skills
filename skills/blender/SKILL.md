---
name: blender
description: "Master skill for ANY Blender work, load it first whenever the word Blender, .blend, bpy, 3D scene, 3D render, cloth/fabric simulation, Cycles/Eevee, camera move in 3D, photoreal or cinematic 3D video, Geometry Nodes, or turning Blender renders into video appears (also in Romanian: randare 3D, scena 3D, simulare materiale, video din randari). Routes to a vetted library: bpy headless scripting + Blender 5.x gotchas, a production suite (router, simulation/cloth, materials, lighting, geometry nodes, scene design, reference reconstruction, validation), and cinematic skills (rendering, lighting, cameras, materials, workflow, animation, look calibration). Also holds Ciprian's verified setup (Blender 5.3 + Blender Lab MCP, Slim paths, ffmpeg) and the pipeline for photorealistic cinematic videos. Triggered automatically by the word Blender or by typing /blender."
---

# /blender: Blender cu tot arsenalul (Ciprian)

Ciprian vrea randări și video-uri de nivel profesionist, realiste, pe înălțimea reel-urilor de tip vfxbynikhil
(figură în robă cu cloth, cimitir medieval cețos, conac, lumină dramatică, „wait till it all comes together").
Referința: https://www.instagram.com/p/DgNK-WPgQKr/ (făcut în Blender + Marvelous Designer).
Calitatea cerută: mai bună decât orice test; realism, nu „arată a CG".

## 0. La fiecare pornire (în această ordine)

1. Spune într-o linie ce părți din bibliotecă folosești și de ce (regula lui Ciprian: skill-urile se anunță).
2. Citește `/Applications/your brain/Proiecte/Video Editing Setup.md` și `Proiecte/Lucrari/Blender.md` (istoric, decizii).
3. Verifică hard-ul: `ls "/Volumes/Slim/Ai video editor"`. Dacă lipsește, oprește-te și cere-l.
4. Verifică conexiunea la Blender: apelează `mcp__Blender__get_objects_summary` (se încarcă prin ToolSearch).
   - Merge: lucrezi live în scena lui Ciprian (respectă ce există, nu șterge fără OK).
   - Nu merge ("Cannot connect ... 9876"): Blender nu rulează sau add-on-ul MCP nu e pornit → lucrezi **headless**
     (secțiunea 3). Nu inventa randări.
5. Orice altceva ce depinde de versiune: `bpy.app.version`, nu ghici (Blender 5.x ≠ exemplele de pe net).

## 1. Mediul VERIFICAT (2026-11-27)

| Lucru | Valoare |
|---|---|
| Blender | 5.3.0, `/Applications/Blender.app/Contents/MacOS/Blender` (Apple Silicon → Cycles pe GPU = METAL) |
| MCP | Blender Lab (add-on „MCP", depozit `https://lab.blender.org/` adăugat în Preferences → Get Extensions). Unelte `mcp__Blender__*`, port 9876 |
| ffmpeg | 9.0.2, `/opt/homebrew/bin/ffmpeg` |
| Lucru | `/Volumes/Slim/Ai video editor/raw/edit/<proiect>/` (.blend, frames/, render.log) |
| Final | `/Volumes/Slim/Ai video editor/exports/AAAA-LL-ZZ_nume.mp4` |
| Format implicit | 9:16, 1080×1920, 30 fps, H.264, `-pix_fmt yuv420p`, `-crf 16`, `+faststart` |
| Test 27.11 | Eevee, 120 cadre 1080×1920 ≈ 2 min total (headless); Cycles+Metal verificat (cadru 540×960, 64 samples = 3 s în scena goală). Notat în `Lucrari/Blender.md` |
| Timpi măsurați 23.11 (Claude 2, M4) | 1080×1920: **Cycles ≈ 23 s/cadru, EEVEE ≈ 7 s/cadru** → EEVEE pentru animație, Cycles pentru cadre-cheie / scene grele. Exemplu: 720 cadre (24 s la 30 fps) = ~4,6 h Cycles, ~1,4 h EEVEE. Scripturi: `/Volumes/Slim/Ai video editor/raw/edit_learnthenews-crystal/cgi/blender/` |
| Modele CC0 deja în proiect | `edit_learnthenews-crystal/cgi/assets/models/explorer_hooded.glb` (KayKit Rogue Hooded, 76 animații) și `explorer_hooded_human.glb` (Quaternius Hooded Adventurer, 24 animații), licențe în `EXPLORER_MODELS_LICENSE.md`. Figură cu glugă = exact tipul din referința medievală; le poți importa în Blender (GLB). |
| Alte unelte ale lui Ciprian | SolidCraft (3D, CLI headless), Tripo AI (referința lui Ciprian: „Tripo AI + Blender Cycles"), FLUX local (mflux), Gemini/Flow pentru imagini și clipuri |

Capcane întâlnite deja:
- `scene.node_tree`, `fcurves`, `BLENDER_EEVEE_NEXT` NU mai merg în 5.x → vezi `lib/bpy-scripting/references/gotchas.md`.
- În zsh, `rm -f frames/*.png` pe folder gol dă „no matches found" și **rupe lanțul `&&`**. Folosește `setopt +o nomatch` sau `find ... -delete`.
- `execute_blender_code` întoarce doar ce pui în `result`; la randare lungă (>~1 min) folosește headless în fundal, nu MCP.
- Lumina care aruncă umbră prin inelul/emisivul ei: `visible_shadow = False` pe obiectele emisive.
- AgX albește emisiile prea tari; ține emisia moderată și adaugă Glare din compositor (API 5.x, în `rendering.md` §5).

## 2. Hartă: ce folosești pentru ce

Bibliotecă la `~/.claude/skills/blender/lib/` (nu e încărcată singură: citești `SKILL.md`-ul potrivit când ai nevoie).

| Nevoie | Citește |
|---|---|
| Scripturi bpy robuste, headless, 5.x, framing camera, verificare randare, GPU, compositor | `lib/bpy-scripting/SKILL.md` + `references/{gotchas,rendering,lighting,materials,animation,geometry,detailing,assembly}.md`, `scripts/{boilerplate,lighting_presets,detail_kit,assembly,architecture}.py` |
| Scenă mare / multi-pas / reconstrucție după referință (ruter, stări, gate-uri) | `lib/production-suite/blender-production-router/SKILL.md` (apoi specialiștii) |
| **Cloth, haine, steaguri, draperii, soft body, particule, fluide** | `lib/production-suite/blender-simulation-effects/SKILL.md` + `references/cloth-production.md` (obligatoriu înainte de Cloth) |
| Materiale PBR realiste (țesătură, piatră, metal, lemn, mușchi, umezeală) | `lib/production-suite/blender-material-surfacing/SKILL.md` + `lib/cinematic/skills/blender-materials` |
| Lumină justificată fizic (soare+cer, surse motivate), atmosferă | `lib/production-suite/blender-lighting-analysis/SKILL.md` + `lib/cinematic/skills/blender-lighting` |
| Compoziție, focal hierarchy, straturi de adâncime, buget de performanță | `lib/production-suite/blender-scene-design/SKILL.md` |
| Geometry Nodes: împrăștiere (pietre funerare, copaci, iarbă, ceață), curbe, instanțe | `lib/production-suite/blender-geometry-nodes-studio` + `blender-procedural-systems` |
| Potrivit cu un cadru de referință (culoare/ton/cameră) | `lib/production-suite/blender-reference-reconstruction` + `lib/cinematic/skills/reference-look-calibration` (are script cu OpenCV) |
| Validare topologie, normale, scală, coliziuni înainte de simulare/randare | `lib/production-suite/blender-geometry-validation` |
| Modelare directă (mesh/bmesh, boolean, sculpt, retopo) | `lib/production-suite/blender-direct-surface-modeling` |
| Rigging/deformări/shape keys | `lib/production-suite/blender-deformation-rigging` |
| Cameră cinematică (focală, DoF, orbit/dolly/push-in) | `lib/cinematic/skills/blender-cameras` |
| Setări Cycles/Eevee, denoise, culoare (AgX), animație randată | `lib/cinematic/skills/blender-rendering` |
| Ordinea muncii pentru un hero shot, gate-uri, critică | `lib/cinematic/skills/blender-pro-workflow` + `lib/cinematic/workflows/cinematic.yaml` |
| Animație (keyframe, curbe, bucle) | `lib/cinematic/skills/blender-animation` + `lib/bpy-scripting/references/animation.md` |
| Lecții din joburi reale (Poly Haven, lumini, compositor, grade) | `lib/cinematic/lessons.md` (citește-le înainte de un job lung) |
| NPR/toon | `lib/production-suite/blender-npr-eevee`, `blender-npr-cycles` |
| Buclă de convergență vizuală față de referință (analiză scrisă → compari cadru → listă de goluri, max 3 treceri) | `lib/arjun988-blender-skills/skills/references/{reference-image-match,reference-analysis-template,visual-match-checklist}.md` |
| Checklist de validare înainte de livrare (scală, normale, materiale, nume) | `lib/arjun988-blender-skills/skills/references/validation-checklist.md` + `skills/lookdev/SKILL.md` (gri → material → lumină, o variabilă pe trecere) |
| Dispoziție/atmosferă (horror cu sursă unică, folk horror, dark-gritty, noir) + grade în compositor (reguli scurte) | `lib/arjun988-blender-skills/skills/{horror-style,folk-horror-style,dark-gritty-mood,noir-style,compositing}/SKILL.md` (subțiri; tabelele „Reference Guide" trimit la fișiere inexistente) |

Alte skill-uri ale lui Ciprian care se leagă de Blender: `video-use`, `hyperframes`, `ffmpeg-skill`, `media-use`,
`my-editing-style` (montaj final), `app-promo-3d` (altă rețetă, în HyperFrames), `animation-principles`,
`earshot` (sunete), voce prin ElevenLabs (vezi CLAUDE.md global). Folosește-le la montajul peste randările din Blender.

## 3. Cum rulezi

- **Live (MCP):** pentru construit și inspectat scena; unelte: `get_objects_summary`, `get_object_detail_summary`,
  `execute_blender_code` (cod bpy, întoarce `result`), `render_viewport_to_path`, `get_screenshot_of_*`,
  `get_python_api_docs`/`search_api_docs`/`search_manual_docs` (documentația e inclusă).
- **Headless (randări lungi, reproductibil):**
  `/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python-exit-code 1 fisier.blend -E CYCLES -a`
  rulat cu `run_in_background`, loguri în `render.log`. Nu ataca MCP-ul cu randări lungi.
- Salvează `.blend`-ul în folderul de lucru înainte de orice randare lungă; versionează (`scena_v02.blend`).

## 4. Pipeline pentru video foto-realist, cinematic (țintă: reel-ul de referință)

Reia fazele din `lib/cinematic/workflows/cinematic.yaml`, cu poartă (gate) și cadru-martor la fiecare etapă.
**La fiecare gate: randezi un cadru, TE UIȚI la el, notezi ce e greșit, repari, apoi mergi mai departe.**

1. **Plan + referință** (notă în `Proiecte/Lucrari/<proiect>.md`): ce vrea să simtă spectatorul, cadre-cheie, durată,
   format, ce NU facem. Dacă Ciprian dă o referință, descrie-o (lumină, cameră, ritm) înainte de a construi.
2. **Blockout gri + blocare cameră**: obiectiv, focală (24–35 mm pentru ambianță, 50–85 mm pentru figură), cadru 9:16
   (se citește de sus în jos: subiect în treimea de jos, cer/ceață sus). Construiești doar ce vede camera.
3. **Active**: modele, Poly Haven (CC0). Descărcările din surse oficiale/CC0 sunt pre-aprobate (§6); spui fișier, sursă, mărime.
   `urllib` primește 403 de la `api.polyhaven.com`: folosește `curl`. Înregistrezi sursa fiecărui asset.
4. **Materiale** (PBR corect, scală reală, color space) → **Cloth** cu masă/rigiditate calibrate pe țesătura reală,
   test pe rezoluție mică, apoi bake. Nu „rezolvi" cloth cu presetările.
5. **Lumină + atmosferă**: sursă principală motivată (lună/soare), umplere slabă din World, ceață volumetrică,
   rim light discret. Fără lumini „să arate frumos" fără rol. Verifică expunerea pe histogramă/valori, nu „din ochi".
6. **Cameră**: mișcare lentă și motivată (push-in/dolly), DoF moderat; fără shake artificial.
7. **Buget de randare** (obligatoriu înainte de secvență): randezi UN cadru la setările finale, notezi timpul,
   calculezi `timp_cadru × nr_cadre` și îl spui lui Ciprian. Cycles + Metal + OIDN denoise + adaptive sampling.
   Dacă depășește ~2–3 ore: scazi samples, rezoluție de lucru, volume, sau treci pe Eevee pentru straturile potrivite.
8. **Randare** PNG sequence (reluabilă) în `raw/edit/<proiect>/frames/`, headless în fundal; verifici numărul de cadre.
9. **Grade + glare** în compositor (5.x: `scene.compositing_node_group`), apoi ffmpeg → MP4 în `exports/`.
10. **QA**: extragi cadre din MP4-ul final (început / mijloc / sfârșit / cel mai greu cadru), te uiți la ele, verifici
    cu `ffprobe` (rezoluție, fps, durată). Spui cinstit ce n-ai verificat (sunetul nu poate fi ascultat).
11. **Salvare**: `Proiecte/Lucrari/Blender.md` + `Echipa AI/Tabla.md` (+ `Decizii.md` la decizii).

### Ce înlocuiește Marvelous Designer
Blender Cloth + curbe de „cusătură" (pinning) + colizori pe corp + Subdivision DUPĂ simulare; pentru roba drapată:
suprafață plană → cloth cu pin groups → bake → Solidify/Subsurf la randare. Detaliile: `cloth-production.md`.
Personaj: avem deja două modele CC0 cu glugă și animații (vezi tabelul din §1, `explorer_hooded*.glb`); pentru o roba
simulată pe corp, corpul trebuie să fie colizor. Pentru alte personaje, opțiuni de discutat cu Ciprian (Mixamo cere cont
Adobe făcut de el; MPFB/Make Human din Blender Extensions; Poly Haven/Sketchfab CC). **Nu instala/descărca fără OK.**

## 5. Limite cinstite

- Realismul de nivel „a lucrat 40 h un artist" cere asset-uri bune; fără ele, deviem spre stilizat/atmosferic. Spune asta devreme.
- Rigging/animație de personaj și simulări foarte mari rămân greu de condus doar din text; lucrează iterativ.
- Marvelous Designer nu există aici; calitatea cloth-ului depinde de calibrare și de timp de simulare.
- Cycles pe Mac e mai lent decât pe RTX; planifică timpul (pas 7).
- Nu pot asculta sunetul; îl măsor (loudnorm), nu îl „aud".

## 6. Reguli de siguranță pentru biblioteca asta

- Scripturile din `lib/` sunt cod terț, citit și verificat la 2026-11-27 (vezi `PROVENANCE.md`). Nu rula nimic nou
  din GitHub fără să-l citești. `search_official_blender_docs.py` citește doar `docs.blender.org`.
- **OK general dat de Ciprian în chat, 2026-11-27, pentru descărcări și instalări legate de Blender**: asset-uri și modele
  CC0/licență liberă (Poly Haven, KayKit, Quaternius etc.), texturi/HDRI, add-on-uri din Blender Extensions oficial
  (`extensions.blender.org`, `lab.blender.org`). Condiții: sursă oficială și verificabilă; spui ce descarci (nume, sursă,
  mărime); fișierele merg în folderul proiectului; sursa + licența se notează în `Proiecte/Lucrari/`; `curl`, nu `urllib`, pentru
  Poly Haven; scripturile/add-on-urile din GitHub sau alte site-uri se citesc și se scanează ÎNAINTE să ruleze.
- Rămân interzise, chiar cu acest OK: software piratat/crack (inclusiv Marvelous Designer), orice cu plată sau abonament,
  conturi/parole (Adobe/Mixamo, Sketchfab, CLO etc. le face Ciprian singur), cod necitit.

## 7. Mac + PC (decis 2026-11-27)

- Ciprian are și un PC cu NVIDIA RTX 4060 Ti **8 GB VRAM**, 32 GB RAM. Nu rămânem doar pe Mac.
- Mac: construcție, MCP live, previzualizări Eevee, montaj, Obsidian. PC: randări finale grele (Cycles/OptiX, ~3–4× mai rapid decât M4).
- Regula pentru orice scenă nouă: **buget ≤ ~6 GB VRAM** (texturi 2K, instanțe pentru vegetație, volumetrică ieftină), căi **relative** (`//assets/...`), cache-uri (cloth) lângă `.blend`. Măsoară VRAM cu un cadru Cycles înainte de a muta randarea.
- Comenzile de randare pentru PC le pregătește Claude; le rulează Ciprian (nu avem acces la PC).

## 8. Lecții din proiectul „Cimitir cețos” (27–28.11.2026, închis de Ciprian)
Note complete: `/Applications/your brain/Proiecte/Blender - Experiență.md` (timpi măsurați, capcane, ce a mers). Pe scurt:
- Măsoară referința cu `ffmpeg signalstats` (YAVG/SATAVG/UAVG/VAVG) și verifică orientarea ei înainte de brief; alege zi/noapte din start.
- Teste 50%/32 spp pe 3 cadre, apoi UN cadru final ca să calculezi ore; pipeline automat de după randare (verificare → grade → sunet → MP4 → ffprobe).
- Codex lucrează în runde (construiește fără GPU, în sandbox nu are Metal); randările le rulează Claude din afara sandbox-ului. Nu construi căi de ocolire a sandbox-ului.
- ffmpeg local: fără `drawtext`; `geq` cu `T`, fără `clip()`; bloom doar pe luma (`c1_opacity=0:c2_opacity=0`).
- Subagenții nu accelerează randarea; Opus pe sarcini lungi consumă limita rapid.
