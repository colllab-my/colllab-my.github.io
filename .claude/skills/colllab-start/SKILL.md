---
name: colllab-start
description: "Start a Colllab website work session: get the latest copy from GitHub, check the SSD and Drop here, run the site locally and brief Doris. Use when Doris starts work on the Colllab site or says start the site / start Colllab."
---

# Colllab website: session start

Run these in order before editing anything. Keep narration short; give Doris one briefing at the end.

## 1. Be in the right folder
- The repo is `~/Documents/Colllab Website` (GitHub `colllab-my/colllab-my.github.io`, branch `main`). If the session is anywhere else, move it there with `change_directory` first.
- Read `CLAUDE.md` (design rules, file names, open questions). If it disagrees with this skill, follow CLAUDE.md and tell Doris.
- **Never edit the old Claude artifact** (EzyifCfro9yf481qgAPKGa). It is a frozen backup.

## 2. Get the latest copy
- `git status` — if there are uncommitted changes, stop and tell Doris what they are before doing anything else.
- `git pull --ff-only origin main`. If it fails, stop and explain in one line; never force anything.
- Note the latest commit (`git log --oneline -3`) for the briefing.
- Compare the live page with `main`: `curl -s https://colllab-my.github.io/ | shasum` against `shasum index.html`. If they differ, GitHub Pages may still be building, or a push failed; say which.

## 3. Check the SSD
- `ls "/Volumes/DQ Archive/00 Master"`. If the SSD isn't there, ask Doris to plug in "DQ Archive". Work that needs no new photos or films can go on without it.
- Never use `~/Downloads/DQ Archive` (old laptop copy).
- List `00 Master/00 Drop here` (ignore `README.txt` and `Done/`). For each file, say what it seems to be and which Colllab project or page it belongs to. **Don't act on any file until Doris approves.** After approval: copy it to its project folder with a YYMMDD name prefix, use it on the site if meant for it, move the original into `00 Drop here/Done/`. Never delete from Drop here.
- SSD rules: don't move or rename anything outside `00 Master`; never delete; new names start with YYMMDD; working files go in `00 Master/06 Working Files`, reports in `00 Master/_Reports`.

## 4. Run the site locally
- Start the server from Bash in the background (the preview launcher can't read ~/Documents):
  `python3 .claude/serve.py` (no-cache, so a normal refresh shows the latest edit) run from the repo folder, `run_in_background: true`.
- Open http://localhost:8765/ in the browser pane with `navigate`.

## 5. Brief Doris (one short message)
- Latest change on the site (last commit, date) and whether the live site matches
- SSD: connected or not; Drop here: new files and what they seem to be, or "empty"
- Open questions: the "Still open" list in CLAUDE.md, shortened
- Ask what she wants to work on today

## During the session
- Doris asks in plain words, often with screenshots. Make the change, look at it locally (desktop and 375 px phone width), then publish with the **colllab-publish** skill.
- Big or uncertain changes: show a screenshot of the local site first and publish only when she says yes.
- Photos: about 2000 px (long edge) for the large chapter photo, 1300 px for the others, 2400 px for homepage outcome photos plus a 1200 px copy in `img/m/`; light auto-levels. Films: 1280 px wide, no sound, H.264. Name files as CLAUDE.md describes.
- Keep `img/` to only the files the site shows: when a photo is replaced, delete the old file from `img/` (git keeps the history; the original stays on the SSD).
- Git is the restore point: every published version is a commit. To undo, `git revert` the commit and publish again. Never rewrite history or force-push.
- Ask Doris before publishing new photo or text choices.
- When an open question is answered, update the "Still open" list in CLAUDE.md in the same commit.
