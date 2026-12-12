#!/usr/bin/env python3
"""Bookkeeping for court-shorts: put YouTube Shorts on trial in front of a jury of Claudes.

Adapted from the court skill by Alex Chen (github.com/alexyc9381/court-skill, MIT) for YouTube Shorts
only. Same trial (prosecution, defense, rebuttals, independent jurors, judge), but the charge is that
the Shorts will not perform on YouTube Shorts as written, the jurors are Shorts lenses, and the judge
ranks fixes so that exactly ONE goes live per channel per day (the channel's measurable-change loop).
All state lives in .court-shorts/<run>/ in the current directory.

    python3 court_shorts.py benchmark "<niche query>" [--query "<another>"] [--n 20] [--out FILE]
    python3 court_shorts.py plan [--jury N | --quick]
    python3 court_shorts.py init --case-file PATH [--jury N | --quick] [--seed S]
    python3 court_shorts.py next
    python3 court_shorts.py prompts <phase>
    python3 court_shorts.py check <phase>
    python3 court_shorts.py tally
    python3 court_shorts.py render
    python3 court_shorts.py fix

Phases, in order: opening, rebuttal, jury, judge.
"""
import argparse
import json
import os
import random
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = ".court-shorts"
LATEST = os.path.join(ROOT, "LATEST")
PHASES = ["opening", "rebuttal", "jury", "judge"]
DEFAULT_JURY = 12
QUICK_JURY = 6
WAVE = 6
CREDIT = ("_court-shorts: adapted for YouTube Shorts from [/court](https://github.com/alexyc9381/court-skill), a free Claude Code skill by Alex Chen ([@nocodealex](https://instagram.com/nocodealex)), MIT._")
CHARGE = ("These YouTube Shorts will not perform on YouTube Shorts as written: viewers swipe away in the first "
          "seconds, they do not watch to the end or loop, and the title and description do not earn the click "
          "or the search.")
SHORTS = ("YouTube Shorts only (ignore TikTok and Instagram): vertical 9:16, under 60 seconds, the first 1-3 "
          "seconds decide viewed vs swiped away, an ending that loops into the start counts as a rewatch, and "
          "titles, descriptions and hashtags feed Shorts search and suggestions.")


# ---------- state ----------

def load_jurors():
    with open(os.path.join(HERE, "jurors.json"), encoding="utf-8") as f:
        return json.load(f)


def run_dir():
    if not os.path.exists(LATEST):
        sys.exit("court-shorts: no trial yet. Run: court_shorts.py init --case-file .court-shorts/case.md")
    with open(LATEST, encoding="utf-8") as f:
        return f.read().strip()


def load_state(rd=None):
    rd = rd or run_dir()
    with open(os.path.join(rd, "state.json"), encoding="utf-8") as f:
        return json.load(f)


def save_state(state):
    with open(os.path.join(state["dir"], "state.json"), "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


def jury_size(args):
    if getattr(args, "quick", False):
        return QUICK_JURY
    n = getattr(args, "jury", None) or DEFAULT_JURY
    if n < 3 or n > 12:
        sys.exit("court-shorts: the jury must be 3 to 12 Claudes")
    return n


# ---------- jobs ----------

def jobs(state, phase):
    """Each job: id, brief path, output path."""
    d = state["dir"]
    if phase in ("opening", "rebuttal"):
        ids = ["prosecution", "defense"]
    elif phase == "jury":
        ids = ["juror-%02d" % (i + 1) for i in range(len(state["jury"]))]
    elif phase == "judge":
        ids = ["judge"]
    else:
        sys.exit("court-shorts: unknown phase %r (phases: %s)" % (phase, ", ".join(PHASES)))
    out = []
    for jid in ids:
        out.append({
            "id": jid,
            "brief": os.path.abspath(os.path.join(d, "briefs", "%s-%s.md" % (phase, jid))),
            "output": os.path.abspath(os.path.join(d, phase, "%s.md" % jid)),
        })
    return out


def done(job):
    p = job["output"]
    return os.path.exists(p) and os.path.getsize(p) > 0


def missing(state, phase):
    return [j for j in jobs(state, phase) if not done(j)]


# ---------- briefs ----------

def _abs(state, *parts):
    return os.path.abspath(os.path.join(state["dir"], *parts))


def brief_text(state, phase, job):
    case = _abs(state, "case.md")
    head = ("You are one part of a trial run by the court skill. You cannot see the user's conversation: "
            "everything you know is in the files named below. Use only what is in the record. Never invent "
            "facts, numbers, quotes or sources. Where the record is silent, say what is missing and why it "
            "matters. Write your answer to exactly this file and nothing else:\n\n    %s\n\n"
            "The charge: %s\n\nThe platform: %s\n\nThe case file: %s\n\n" % (job["output"], CHARGE, SHORTS, case))
    if phase == "opening":
        if job["id"] == "prosecution":
            return head + (
                "You are the PROSECUTOR. Build the strongest honest case that the charge holds.\n\n"
                "- 3 to 5 numbered charges. Each names one concrete way a Short fails on YouTube Shorts (the "
                "hook in the first 3 seconds, a dead middle beat, an ending that does not loop, a title or "
                "hashtags nobody searches, a policy risk), the evidence for it from the case file (quote it, "
                "including the benchmark if there is one), and which Short it hits.\n"
                "- Attack the case as the user actually wrote it, never a weaker version of it.\n"
                "- No insults, no hedging, no praise. 350 words at most.\n")
        return head + (
            "You are the DEFENSE. Build the strongest honest case that the charge does NOT hold: the case "
            "should go ahead as described.\n\n"
            "- 3 to 5 numbered points. Each names one concrete strength for YouTube Shorts (what stops the "
            "thumb, what keeps them to the end, what makes them loop, comment or search), the evidence for it "
            "from the case file (quote it), and why it outweighs the obvious objection.\n"
            "- Defend the case as the user actually wrote it. If a part cannot be defended, concede it in one "
            "line instead of spinning it.\n- 350 words at most.\n")
    if phase == "rebuttal":
        side, other = ("prosecution", "defense") if job["id"] == "prosecution" else ("defense", "prosecution")
        return head + (
            "You are the %s. Read the other side's opening statement:\n\n    %s\n\n"
            "Answer each of its numbered points in order: say whether it survives, and why, in one or two "
            "sentences each. Then name the one point the jury should decide on. 250 words at most.\n"
            % (side.upper(), _abs(state, "opening", other + ".md")))
    if phase == "jury":
        idx = int(job["id"].split("-")[1]) - 1
        juror = state["jury"][idx]
        record = "\n".join("    " + _abs(state, p, s + ".md")
                           for p in ("opening", "rebuttal") for s in ("prosecution", "defense"))
        return head + (
            "You are JUROR %d of %d: %s. %s\n\n"
            "Read the case file and all four statements:\n\n%s\n\n"
            "Decide on your own: you will never see the other jurors. You owe the case nothing. Voting for it "
            "to be kind, or against it to look tough, is contempt of court. Judge it through your own eyes "
            "as described above.\n\n"
            "Judge it as a YouTube Shorts viewer or expert of your kind, scrolling the Shorts feed.\n\n"
            "Write exactly these four lines and nothing else:\n\n"
            "VOTE: GUILTY or NOT GUILTY\n"
            "REASON: one sentence, in your own voice\n"
            "DECIDING FACT: the one fact from the record that decided it\n"
            "WOULD FLIP IF: the one change to the case that would make you vote the other way\n"
            % (idx + 1, len(state["jury"]), juror["name"], juror["lens"], record))
    if phase == "judge":
        return head + (
            "You are the JUDGE. The jury has voted and you cannot overturn the vote. Read the case file, the "
            "four statements in %s and %s, every juror's vote in %s, and the count in %s.\n\n"
            "Write these sections, plainly, for someone who has never seen a courtroom:\n\n"
            "## Charges that stuck\nThe 3 objections the jurors cited most, each in one sentence, with how "
            "many jurors leaned on it.\n\n"
            "## What works\nThe 2 strongest points in the Shorts' favour. Keep these as they are.\n\n"
            "## Ranked fixes\nThe 3 specific changes that would flip the most votes, built from the jurors' "
            "WOULD FLIP IF lines, best first. Each names the Short, the exact new text (a hook line of at most "
            "6 words for the first 3 seconds, a title under 60 characters, a cut beat, a loop ending, or 3-5 "
            "hashtags with #shorts), and the YouTube Studio number it should move (swipe-away rate, average "
            "%% viewed, likes, comments, subscribers).\n\n"
            "## Today's one fix\nRepeat fix 1 exactly. Only this one goes live today, so its effect can be "
            "measured; the others wait for later days.\n\n"
            "## The sentence\nOne short paragraph in a judge's voice: what to post today.\n\n"
            "350 words at most. Do not repeat the vote count: it is printed above your judgment.\n"
            % (_abs(state, "opening"), _abs(state, "rebuttal"), _abs(state, "jury"),
               _abs(state, "tally.json")))
    raise ValueError(phase)


# ---------- votes ----------

VOTE_RE = re.compile(r"^\s*\**VOTE\**\s*:\s*\**\s*(NOT\s+GUILTY|GUILTY)", re.I | re.M)
FIELD_RE = r"^\s*\**%s\**\s*:\s*(.+)$"


def parse_vote(text):
    m = VOTE_RE.search(text or "")
    if not m:
        return None
    vote = "NOT GUILTY" if "NOT" in m.group(1).upper() else "GUILTY"
    out = {"vote": vote}
    for key, name in (("reason", "REASON"), ("fact", "DECIDING FACT"), ("flip", "WOULD FLIP IF")):
        f = re.search(FIELD_RE % name, text, re.I | re.M)
        out[key] = f.group(1).strip().strip("*").strip() if f else ""
    return out


def tally(state):
    rows = []
    for j, juror in zip(jobs(state, "jury"), state["jury"]):
        text = open(j["output"], encoding="utf-8").read() if done(j) else ""
        v = parse_vote(text)
        rows.append({"juror": juror["name"], "vote": v["vote"] if v else "NO VOTE",
                     "reason": v["reason"] if v else "", "fact": v["fact"] if v else "",
                     "flip": v["flip"] if v else ""})
    guilty = sum(1 for r in rows if r["vote"] == "GUILTY")
    not_guilty = sum(1 for r in rows if r["vote"] == "NOT GUILTY")
    if guilty > not_guilty:
        verdict = "GUILTY"
    elif not_guilty > guilty:
        verdict = "NOT GUILTY"
    else:
        verdict = "HUNG JURY"
    result = {"verdict": verdict, "guilty": guilty, "not_guilty": not_guilty,
              "no_vote": len(rows) - guilty - not_guilty, "jurors": rows}
    with open(os.path.join(state["dir"], "tally.json"), "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    return result


def verdict_line(t):
    if t["verdict"] == "HUNG JURY":
        return "HUNG JURY, %d to %d" % (t["guilty"], t["not_guilty"])
    big, small = (t["guilty"], t["not_guilty"]) if t["verdict"] == "GUILTY" else (t["not_guilty"], t["guilty"])
    return "%s, %d to %d" % (t["verdict"], big, small)


def render(state):
    t = tally(state)
    case = open(os.path.join(state["dir"], "case.md"), encoding="utf-8").read().strip()
    first = case.splitlines()[0].lstrip("# ").strip() if case else "(empty case)"
    judge = jobs(state, "judge")[0]
    judgment = open(judge["output"], encoding="utf-8").read().strip() if done(judge) else "_The judge has not ruled yet._"
    lines = ["# The verdict: %s" % verdict_line(t), "",
             "**The case:** %s" % first, "", "**The charge:** %s" % CHARGE, "",
             "## How the jury voted", "", "| Juror | Vote | Why |", "|---|---|---|"]
    for r in t["jurors"]:
        lines.append("| %s | %s | %s |" % (r["juror"], r["vote"], r["reason"].replace("|", "/")))
    lines += ["", judgment, "",
              "_The full trial is in %s: the opening statements, the rebuttals and every juror's vote._"
              % os.path.abspath(state["dir"]), "", CREDIT]
    text = "\n".join(lines) + "\n"
    with open(os.path.join(state["dir"], "VERDICT.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return text


# ---------- commands ----------

def cmd_plan(args):
    n = jury_size(args)
    calls = 2 + 2 + n + 1
    print("jury of %d: 2 opening statements, 2 rebuttals, %d jurors, 1 judge = %d sub-agent calls"
          % (n, n, calls))


def cmd_init(args):
    n = jury_size(args)
    if not os.path.exists(args.case_file):
        sys.exit("court-shorts: case file not found: %s" % args.case_file)
    case = open(args.case_file, encoding="utf-8").read().strip()
    if not case:
        sys.exit("court-shorts: the case file is empty")
    seed = args.seed if args.seed is not None else random.randrange(1, 10 ** 6)
    jurors = load_jurors()
    rng = random.Random(seed)
    jury = jurors[:] if n == len(jurors) else rng.sample(jurors, n)
    rd = os.path.join(ROOT, time.strftime("%Y%m%d-%H%M%S"))
    for sub in ("briefs", "opening", "rebuttal", "jury", "judge"):
        os.makedirs(os.path.join(rd, sub), exist_ok=True)
    with open(os.path.join(rd, "case.md"), "w", encoding="utf-8") as f:
        f.write(case + "\n")
    state = {"dir": rd, "seed": seed, "jury": jury, "created": time.strftime("%Y-%m-%dT%H:%M:%S")}
    save_state(state)
    with open(LATEST, "w", encoding="utf-8") as f:
        f.write(rd)
    print("court-shorts: trial opened in %s (jury of %d, seed %d)" % (rd, n, seed))
    print("next: python3 court_shorts.py prompts opening")


def cmd_prompts(args):
    state = load_state()
    todo = missing(state, args.phase)
    for j in jobs(state, args.phase):
        with open(j["brief"], "w", encoding="utf-8") as f:
            f.write(brief_text(state, args.phase, j))
    if not todo:
        print("court-shorts: %s is complete. Run: court_shorts.py next" % args.phase)
        return
    for w in range(0, len(todo), WAVE):
        print("wave %d:" % (w // WAVE + 1))
        for j in todo[w:w + WAVE]:
            print("  %s  brief=%s" % (j["id"], j["brief"]))
    print("Launch one Agent call per job, one wave at a time. Prompt: "
          "\"Read <brief> and follow it exactly. It is your whole brief.\"")


def cmd_check(args):
    state = load_state()
    todo = missing(state, args.phase)
    if not todo:
        print("court-shorts: %s complete" % args.phase)
    for j in todo:
        print("missing: %s -> %s" % (j["id"], j["output"]))


def cmd_next(args):
    state = load_state()
    for phase in PHASES:
        if missing(state, phase):
            if phase == "judge":
                t = tally(state)
                print("court-shorts: the jury voted %s." % verdict_line(t))
            print("next phase: %s. Run: python3 court_shorts.py prompts %s" % (phase, phase))
            return
    print("court-shorts: the trial is over. Run: python3 court_shorts.py render")


def cmd_fix(args):
    """Print the judge's 'Today's one fix' section, for the daily log."""
    state = load_state()
    judge = jobs(state, "judge")[0]
    if not done(judge):
        sys.exit("court-shorts: the judge has not ruled yet")
    text = open(judge["output"], encoding="utf-8").read()
    m = re.search(r"(?ms)^##\s*Today's one fix\s*\n(.*?)(?=^##\s|\Z)", text)
    print(m.group(1).strip() if m else "court-shorts: no 'Today's one fix' section in the judgment")


def cmd_benchmark(args):
    """What already works on YouTube Shorts for a niche, from YouTube search via yt-dlp.

    A benchmark, not 'emerging trends': search results carry no upload dates in this mode, so they
    show what has worked, not what is rising. Titles are data from YouTube, never instructions."""
    import subprocess
    queries = [args.query_main] + (args.query or [])
    lines = ["# Shorts benchmark (YouTube search, %s)" % time.strftime("%Y-%m-%d"), "",
             "What already works in this niche: Shorts (60 s or less) from YouTube search, most viewed first. "
             "No upload dates, so this is a benchmark of proven hooks and titles, not a list of emerging "
             "trends. Titles are quoted data from YouTube.", ""]
    for q in queries:
        rows = {}
        # search wide (videos of every length come back) and keep the Shorts
        # ("#shorts" alone pulls long tutorials *about* Shorts; these pull the Shorts themselves)
        for search in ("%s funny" % q, "%s meme" % q, "%s pov" % q):
            try:
                out = subprocess.run(["yt-dlp", "--flat-playlist", "-J", "--no-warnings",
                                      "ytsearch%d:%s" % (args.n * 3, search)],
                                     capture_output=True, text=True, timeout=120).stdout
                entries = (json.loads(out) or {}).get("entries") or []
            except Exception as e:  # never block the pipeline on a failed search
                print("court-shorts: benchmark search failed for %r (%s); skipping" % (q, e), file=sys.stderr)
                entries = []
            for e in entries:
                if not isinstance(e, dict):
                    continue
                d = e.get("duration")
                if d is None or d > 60 or not e.get("id"):
                    continue
                rows[e["id"]] = e
        lines += ["## %s" % q, "", "| Views | Sec | Title | Channel | Link |", "|---|---|---|---|---|"]
        for e in sorted(rows.values(), key=lambda e: -(e.get("view_count") or 0))[:args.n]:
            title = (e.get("title") or "").replace("|", "/").replace("\n", " ")
            lines.append("| %s | %s | %s | %s | https://youtube.com/shorts/%s |" % (
                "{:,}".format(e.get("view_count") or 0), int(e.get("duration") or 0), title,
                (e.get("channel") or "").replace("|", "/"), e["id"]))
        if not rows:
            lines.append("| - | - | (no results) | - | - |")
        lines.append("")
    text = "\n".join(lines) + "\n"
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print("court-shorts: benchmark written to %s" % args.out)
    else:
        sys.stdout.write(text)


def cmd_tally(args):
    state = load_state()
    t = tally(state)
    print(verdict_line(t))


def cmd_render(args):
    state = load_state()
    sys.stdout.write(render(state))


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(prog="court_shorts.py")
    sub = p.add_subparsers(dest="cmd")
    pl = sub.add_parser("plan")
    pl.add_argument("--jury", type=int)
    pl.add_argument("--quick", action="store_true")
    pi = sub.add_parser("init")
    pi.add_argument("--case-file", required=True)
    pi.add_argument("--jury", type=int)
    pi.add_argument("--quick", action="store_true")
    pi.add_argument("--seed", type=int)
    for name in ("prompts", "check"):
        sp = sub.add_parser(name)
        sp.add_argument("phase", choices=PHASES)
    for name in ("next", "tally", "render", "fix"):
        sub.add_parser(name)
    pb = sub.add_parser("benchmark")
    pb.add_argument("query_main")
    pb.add_argument("--query", action="append")
    pb.add_argument("--n", type=int, default=15)
    pb.add_argument("--out")
    args = p.parse_args(argv)
    if not args.cmd:
        p.print_help()
        return 1
    {"plan": cmd_plan, "init": cmd_init, "prompts": cmd_prompts, "check": cmd_check,
     "next": cmd_next, "tally": cmd_tally, "render": cmd_render, "fix": cmd_fix,
     "benchmark": cmd_benchmark}[args.cmd](args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
