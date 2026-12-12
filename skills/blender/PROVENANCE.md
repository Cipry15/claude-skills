# Proveniență și audit (2026-11-27)

Toate sursele au fost clonate superficial într-un folder izolat, citite, scanate (apeluri de rețea, `subprocess`,
`eval/exec`, base64, URL-uri, fraze de injecție de prompt, binare/executabile) și abia apoi copiate.
Nimic din ele nu a fost rulat. Doar fișierele text și scripturile citite au fost copiate (fără `.git`, imagini demo, teste, CI).

| Folder `lib/` | Sursă | Commit | Licență | Verdict |
|---|---|---|---|---|
| `bpy-scripting/` | https://github.com/MartinRapcan/blender-claude-skill (`blender/`) | ae55304 (2026-11-13) | MIT (în `lib/licenses/`) | PRIMIT. Rezolvă exact problemele Blender 5.x întâlnite; scripturi bpy pure; `exec` doar în testele lor (nu copiate). |
| `production-suite/` | https://github.com/XliuXjianX/blender-production-skills | 0da9726 (2026-08-15) | FĂRĂ fișier de licență în origine (drepturi rezervate de autor) → folosit doar local, personal; NU redistribui | PRIMIT (cu rezerva licenței). 15 skill-uri; rețea doar `urllib` către `docs.blender.org` (citire), `subprocess` doar în teste/probe locale. Fără imagini (`assets/` exclus). |
| `cinematic/skills/*` (7) | https://github.com/RobLe3/cc-blender-skill, prin https://github.com/MAX-786/claude-3d-harness (`library/cc`) | ba55654 (2026-09-21) | MIT (în `lib/licenses/`) | PRIMIT, modificat: scos `allowed-tools:` (pre-aproba Bash), prefix MCP `mcp__blender__` → `mcp__Blender__`. |
| `cinematic/workflows/*.yaml`, `cinematic/lessons.md` | MAX-786/claude-3d-harness | ba55654 | MIT | PRIMIT ca documentație (nu orchestratorul). |
| `arjun988-blender-skills/` (selecție) | https://github.com/arjun988/blender-skills (`.claude/skills/`) | 904f095 | MIT (în `lib/licenses/LICENSE.blender-skills-arjun988.MIT`) | PRIMIT PARȚIAL (auditat 2026-11-27). Repo legitim: 94 skill-uri doar markdown, zero scripturi (singurele .js sunt configurările site-ului Next.js, ne-copiate), fără ZIP/Release/binare, fără fraze de injecție. Preluat: `references/{reference-image-match,reference-analysis-template,visual-match-checklist,validation-checklist}.md` + `lookdev, horror-style, folk-horror-style, dark-gritty-mood, noir-style, compositing`. Nume de unelte MCP (ahujasid) adaptate la `mcp__Blender__*`. |

## Respinse / nepreluate (și de ce)
- `credoksopho1984/blender-ai-copilot-studio` (518 ★) și `fumbdendade19718/blender-ai-copilot-desk` (509 ★): repo-uri cu 3 fișiere,
  README care cere să descarci un ZIP „Releases", doar Windows, nume de cont aleatoriu, stele disproporționate → tipar de momeală cu
  malware. **Respinse, nimic descărcat.**
- Pluginul/serverul MCP `claude-3d-harness` (orchestrator + MCP propriu): al doilea MCP pe portul 9876 ar intra în conflict cu Blender Lab
  și execută cod; nu e necesar.
- `newo-ether/blender-mcp`, `ahujasid/blender-mcp` (alt MCP; alte nume de unelte): avem MCP-ul oficial Blender Lab. De reconsiderat doar
  dacă ne trebuie Poly Haven/Sketchfab integrate.
- `cafe3310/public-agent-skills` → `blender-skills` (14 sub-skill-uri): orientat pe fotografie de produs (turntable, packshot, Three.js) și pe
  un alt transport (WebSocket + scripturi Node); utile doar ideile de mișcări de cameră (acoperite de `blender-cameras`).
- `jithinolickal/blender`, `Mindrally/skills` (blender-python-addon), `aliahmed81872-stack/blender-claude-skills` (3 fișiere),
  `rafadesuyo/Blender-Claude-Skills` (low-poly game props), `BradyAJohnston/MolecularNodes` (molecule/științific, 341 MB),
  `arthen97/blender-geometry-workflow` (Geometry Nodes, în chineză, acoperit de production-suite), `Evolink-AI/Awesome-Blender-Seedance...`
  (listă pentru fluxuri AI-video): nepotrivite sau redundante.
- Liste de referință (doar cercetare): `agmmnn/awesome-blender` (7,7k ★).

## arjun988/blender-skills: ce NU s-a preluat (2026-11-27)
- Foarte generic și orientat pe **game assets** (polycount, LOD, export Unity/Unreal/Godot, hard-surface, hair cards, stiluri pixel/anime/PSX etc.): ~70 din 94 de skill-uri irelevante pentru randări foto-realiste cinematice.
- Skill-urile tehnice (`lighting`, `rendering`, `materials`, `cloth-sim`, `geometry-nodes`, `vfx-fx`, `camera-cinematography`, `physics-sim`) sunt mai subțiri decât ce avem deja (bpy-scripting, production-suite, cinematic): fără cod bpy, setări vechi („Eevee Next / Blender 4+" → în 5.x e `BLENDER_EEVEE`), fără 5.x. Redundante, nepreluate.
- Aproape fiecare SKILL.md are tabel „Reference Guide" către fișiere `references/*.md` care nu există în repo (stub-uri generate).
- `blender-director` (orchestrator) dublează `blender-production-router`; `.mcp.json` (cmd /c uvx blender-mcp, Windows) și `references/mcp-tools.md` (ahujasid) nu se aplică MCP-ului oficial Blender Lab; nepreluate.
- Directorul `site/` (Next.js), `.cursor/` (duplicat), imagini: excluse.
