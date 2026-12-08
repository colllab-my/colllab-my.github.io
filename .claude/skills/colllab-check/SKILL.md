---
name: colllab-check
description: "Check the Colllab website: a fresh reviewer agent tests every page, photo and film, phone layout, console errors, placeholders and the media size rules, and writes a report to the SSD. Use when Doris says check the site, and before publishing a big change."
---

# Colllab website: site check

The check is done by a **fresh agent that hasn't seen this session's work**, so the chat that made the changes isn't the one grading them. The reviewer only reports: it never edits, commits or pushes.

For a small change (a word, one photo) you don't need the full check: run `page-check.js` and `media-check.py` yourself (step "Quick check" below). Use the full check when Doris asks, or before publishing a big change.

## Before starting the agent
1. Make sure the local server runs on port 8765 (see colllab-start step 4).
2. Note `git rev-parse --short HEAD`, and whether there are uncommitted changes (`git status --short`) — the check covers the files as they are on disk now.
3. Check the SSD is connected (`/Volumes/DQ Archive`). If not, the report goes to the session's scratchpad instead; tell Doris.

## Start the reviewer
Agent tool, `subagent_type: general-purpose`, in the foreground. Fill in the placeholders and give it this prompt as it is:

```
You are reviewing the Colllab website before it is published. You have NOT seen how it was changed. Do not edit, commit, push or delete anything. Only report.

REPO: <REPO_PATH> (index.html is the whole site; img/ holds every photo and film). Read CLAUDE.md there first: design rules, file names, open questions.
LOCAL SITE: http://localhost:8765/ (already running). Commit <COMMIT>, uncommitted changes: <YES/NO>.
LIVE SITE: https://colllab-my.github.io/
BROWSER: use the browser pane tools (mcp__Claude_Browser__*; load with ToolSearch if deferred).

CHECK
1. Pages and media. In the browser, open http://localhost:8765/ and run the script in <REPO_PATH>/.claude/skills/colllab-check/page-check.js with javascript_tool (read the file, pass its text). It visits all 13 pages (home, #about, #timeline, 10 projects) and lists broken or missing media, sideways overflow and placeholder words. Then read console messages (errors only).
2. Phone. resize_window preset "mobile", reload, run page-check.js again (it also lists text under 14 px). Take screenshots of the home page, #timeline and two project pages (one with a hero film, e.g. #keramat, one without). Report overlap, cut-off or wrapping text, and anything that breaks CLAUDE.md's design rules. Reset with preset "desktop" when done.
3. Desktop look. Screenshots of home, #about and one project page at desktop width; check against CLAUDE.md's design rules (black ground, fonts, the 45° bottom-right cut, project page order).
4. Media rules. From the repo folder run: python3 .claude/skills/colllab-check/media-check.py
   It lists unused files and photos/films outside the size rules.
5. Leftovers visitors would see: placeholder or to-confirm text, empty sections, "add email", links that don't start with https:// or mailto:, links to the old Wix site.
6. Since the live site: run `git diff --stat origin/main` and `git status --short` and list what will change when published.

REPORT
Write "/Volumes/DQ Archive/00 Master/_Reports/<YYMMDD> Colllab site check.md" (add HHMM if that name exists; if the SSD isn't mounted, write to <SCRATCHPAD>).
Start with one line: PASS (nothing blocks publishing) or NOT READY (something visitors would see broken). Then:
  - Blocking: broken pages, missing media, script errors. Each with page, what's wrong, suggested fix.
  - Should fix: phone layout, design-rule breaks, media outside the size rules.
  - Placeholders still showing, by page.
  - What will change when published.
Final reply: the PASS/NOT READY line, blocking items, counts per section, the report path. Under 250 words.
```

## Quick check (small changes, do it yourself)
1. Browser pane on http://localhost:8765/, `javascript_tool` with the text of `.claude/skills/colllab-check/page-check.js`. Expect `missing: []` and every `broken: []`.
2. `read_console_messages` with `onlyErrors: true` → none.
3. Look at the changed page at desktop and at `resize_window` preset "mobile" (screenshot); reset to "desktop" after.
4. If `img/` changed: `python3 .claude/skills/colllab-check/media-check.py` and check the new files aren't in its lists.

## After a full check
- Show Doris the PASS / NOT READY line, the blocking items and the number of other items, with a screenshot if something looks wrong. Say the report is in `00 Master/_Reports/`. Don't paste the whole report.
- Fix nothing automatically. Ask which items to fix.
- A passed check is not permission to publish a big change; Doris says yes to that.

## Known items (8 Dec 2026, so they aren't reported as new)
- Many chapter photos are smaller than the rule (720–1080 px, from small originals). `s-unreel-ate0.jpg` (the large Collate photo on Unreel) is only 469 px.
- `mk-keramat-film.mp4` still has a sound track (it plays with controls, muted) and is 15.7 MB; `mk-keramat-assembly.mp4` is 960 px.
- On phones: captions 12.5 px, chapter numbers 13 px, timeline counts 11 px; 社计手 wraps onto two lines in the header.
- Timeline shows "Details to confirm" (an open entry, see CLAUDE.md Still open).
Remove a line here when it's fixed.
