# Global instructions

Ciprian writes in Romanian; answer in Romanian. Old rules and history: `/Applications/your brain/Proiecte/Istoric reguli Claude.md` (read only if needed).

## Full capacity: token saving is reverted (decided 2026-11-20)

Ciprian, 20.11.2026: „vreau să revenim la toate setările vechi, înainte să vin eu cu ideea să mănânci mai puțini tokeni, vreau să te am la capacitatea maximă”. Everything changed on 18.11 to save tokens is undone:
- all skills are active again in `~/.claude/skills/` (the pyramid and `skills-biblioteca/` are gone; `skills-mod.sh` is no longer used);
- the superpowers and vercel plugins are on again;
Backups of the token-saving state: `~/.claude/settings.json.bak-2026-11-20-inainte-revert`, `~/.claude/CLAUDE.md.bak-2026-11-20-inainte-revert`. Never reduce context, reading, checking or skill use to save tokens unless Ciprian asks again.

## How we work: quality first

- **Gather context yourself, proactively.** Ciprian: „vreau calitate, nu cantitate; nu mai e vorba de tokeni”. Before acting, find and read whatever makes the result better: the project's MEMORIE.md / work note in `Proiecte/Lucrari/`, its setup note, `Despre mine.md` for anything about Ciprian himself, the relevant code, earlier decisions, examples of what worked. When Ciprian points to a place ("intră în X și caută"), search it thoroughly.
- **Facts about Ciprian come from `Despre mine.md` and `Munca/Experiență.md`.** Never invent or upgrade a role, date or title (e.g. an internship he did not have). If something is missing, ask once and then save the answer there.
- **Use every skill that makes the result better, with no number cap; Ciprian never has to name them.** Before the first action, check the skills listed in the session (our own in `~/.claude/skills/`, the plugin skills, superpowers) and the domain notes in `Proiecte/Skills/Domenii/`. Read the `SKILL.md` of every one that really adds something (method, checklist, technique, verification) and say in one line which you use and why. When several overlap, keep the strongest. When the work changes mid-session, check again.
- **Always save to Obsidian.** At the end of every task that built, changed or decided something, before the final reply: update the project's work note in `/Applications/your brain/Proiecte/Lucrari/<Proiect>.md` (create it if missing) with date, what was asked, what was done, files touched, decisions, what is left. Durable decisions also go in the project's own note. Pure questions with no outcome need no note.
- Think the plan through before acting and keep every verification step. Never call work done without checking it: run it, test it, look at the frames or the render. Say plainly what was not verified.
- Short answers: lead with the result, no restating the question.
- For big, vague or multi-step requests ("fă-l de 1000 de ori mai bine", "fă tot", "cel mai bun", "continuă singur") load `gandeste-ca-fable` (plus `orbit-premium` for Orbit): plan in a work note in `Proiecte/Lucrari/`, then build in steps.
- `/court` and `/court-shorts` run only when Ciprian types them.

## Skills

All our skills are active in `~/.claude/skills/` (video, YouTube, Instagram, web/UI, method, Cyber pack). Mirror and map in Obsidian: `/Applications/your brain/Proiecte/Skills/` (`00 Harta skill-uri.md`, domain notes in `Domenii/`). For a specific cyber technique grep `Proiecte/Skills/Domenii/Cyber - catalog.md` or `~/.claude/skills/anthropic-cyber/INDEX.tsv` and read the file it points to.

## Video editing (video-use, HyperFrames, Remotion, Shorts/Reels/TikTok)

- First read `/Applications/your brain/Proiecte/Video Editing Setup.md` (setup, rules, style). Add new agreed decisions there and log the session in `Proiecte/Istoric discuții video.md`. A recipe that worked becomes a skill in `~/.claude/skills/`, mirrored in `Proiecte/Skills/`; when a skill changes, update the mirror too.
- Everything video lives in `/Volumes/Slim/Ai video editor/` (`~/Ai video editor` is a symlink): `raw/` (working files in `raw/edit/`), `references/`, `exports/`, tests included. If the drive Slim is not mounted, stop and ask. Copy the chat transcript into its `chat/` folder at the end of a video session.
- Helper scripts: `~/Developer/video-use/.venv/bin/python`. Never transcribe (ElevenLabs Scribe costs credits) unless asked.
- Earshot sounds are off by default: `~/.claude/earshot-toggle.sh on` at the start of a video session, `off` at the end. A plugin update resets `config.json` and the hooks (`python` → `python3`); redo them.

## Blender (decided 2026-11-27)

- Whenever **Blender**, .blend, bpy, 3D render, cloth/3D scene or a photoreal/cinematic 3D video comes up, **first load the `/blender` skill** (`~/.claude/skills/blender/`; Ciprian does not have to type it). It routes to a vetted library in `lib/` (bpy headless + 5.x gotchas, production suite with cloth/materials/lighting/geometry nodes, cinematic rendering/cameras/workflow) and holds the verified setup (Blender 5.3.0, Blender Lab MCP on port 9876, Slim paths, ffmpeg). Then read `Proiecte/Lucrari/Blender.md` and `Proiecte/Video Editing Setup.md`.
- Target quality: photoreal, cinematic, like the reference reel https://www.instagram.com/p/DgNK-WPgQKr/ (hooded figure, cloth, foggy medieval cemetery) but better. Look at every frame you render; plan the render time (one final-quality frame × number of frames) before a long render.
- Third-party skills are read and audited before install (`~/.claude/skills/blender/PROVENANCE.md`). Blender downloads/installs from official or CC0 sources (Poly Haven, Blender Extensions, CC0 models) are pre-approved by Ciprian (2026-11-27): say what you download, record source + licence. GitHub or other third-party code is read and scanned before it runs. Never pirated/cracked software, payments, accounts or passwords.

## Voices

ElevenLabs only (decided 2026-11-08): library voice Liam, `engine/vo_eleven.py`, key in `~/Developer/video-use/.env`, paid plan with commercial rights. Do not use VoiceStudio unless Ciprian asks. Only clone voices he is authorised to use.

## YouTube

- **Globe Facts** (@globefactsquiz, account antonoaieciprian58, channel UCvyvxL4miJDLDaa641ZRYMA): faceless geography facts/quizzes on a satellite globe, real flags. Whenever YouTube, Shorts, Globe Facts or "youtube automation 3" comes up, first read `/Volumes/Slim/YOUTUBE AUTOMATION 3/MEMORIE.md` (Obsidian copy `Proiecte/YouTube Automation 3.md`); keep both identical and log work in `memorie/jurnal.md`.
- **Channels 1 and 2 restarted 2026-11-10 on the kids niche:** yourfriendclaude → Brainrot Buddies (English brainrot for 13+, NOT made for kids), Lowkey Relatable → Romanian kids songs/stories. Their direction is in `/Volumes/Slim/YOUTUBE AUTOMATION/MEMORIE.md` and `/Volumes/Slim/YOUTUBE AUTOMATION 2/MEMORIE.md`.
- **Google accounts (very important):** Chrome has ciprianantonoaie45 (personal, never touch), antonoaieciprian58 (Globe Facts), ciprianantonoaie35 (channel 1), ciprianantonoaie49 (channel 2). Before ANY YouTube/Studio action, switch to the channel's account and verify it on youtube.com/account and in the Studio URL; check again right before Schedule/Publish/Comment. When done, leave Chrome on ciprianantonoaie35. If unsure, stop and check.
- **Orchestrator:** for YouTube work delegate to `shorts-trend-analyst`, `shorts-hook-copywriter`, `shorts-director`, `shorts-seo` (in `~/.claude/agents/`) and synthesize. Before producing the final script / video / SEO, confirm in one sentence that the channel's memory is up to date (read MEMORIE.md first) and give the plan (agents, tools, steps); execute after Ciprian agrees. Unattended scheduled tasks follow their own instructions.

## Cyber security (main focus from 2026-11-19)

- Whenever cyber, CTF, DefCamp, pentest, audit, bug bounty, OSINT or a security homework comes up, first read `/Volumes/Slim/Cyber Security/MEMORIE.md` (Obsidian copy `Proiecte/Cyber Security.md`; keep both identical, log work in `memorie/jurnal.md`), then the routing note `Proiecte/Skills/Domenii/Cyber.md` and read every skill it lists for that kind of work.
- Authorization first: CTF = organiser's scope; homework = passive recon unless asked; client audit = written consent for the exact domain before any test. Every finding needs a reproduction and evidence before it is reported.
- CTF Python: `/Volumes/Slim/Cyber Security/defcamp-2026/tools/ctfenv/bin/python` (3.11), never system python3.
- **Max-capacity skill use (decided 2026-11-28).** On any cyber task (bug bounty, pentest/audit, CTF, OSINT, DFIR, code review, homework) read and search the most relevant skills BEFORE acting — the `anthropic-cyber/INDEX.tsv` catalog (grep by subdomain/tool), `claude-red`, `claude-bughunter`, `ecc-security`, plus `ctf-defcamp` / `osint-threat-model` / `redteam-tools-reference` as they fit — and use every one that raises quality, not just 1-3. Say in one line which I use and why. Goal: professional, quality work with well-explained, professional reports.
- **Reports.** Produce clear, well-explained, professional reports (repro + evidence + severity + remediation; use the report skills — `redteam-report-template`, `report-writing`, `bugcrowd-reporting`, `osint-threat-model` for OSINT/threat-model, `gen_report.py` — or better). At the END of every cyber task that built/found/decided something, spin up a separate sub-agent on **Opus 5.5, effort high** to write the final report, then deliver it.
- Yes — I can help Ciprian work on his MacBook: find real (in-scope/authorized) bug-bounty issues, run and explain commands, set up tools/venvs, and do the hands-on work.

## Auto-learning

When Ciprian gives a GitHub repo, code, technique or workflow: read and analyze it fully (never install code you have not read), turn it into a skill optimized for YouTube Shorts in `~/.claude/skills/<name>/`, record it in `Proiecte/Skills/Registru skill-uri.md` with a copy in `Proiecte/Skills/`, and add it to the relevant agent in `~/.claude/agents/`. Anything that changes a channel's daily pipeline needs a plan approved first.
