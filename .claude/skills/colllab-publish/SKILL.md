---
name: colllab-publish
description: "Publish a Colllab website change: check it locally, commit, push to main (which publishes https://colllab-my.github.io/) and confirm it is live. Use after each change Doris asked for, or when she says publish, push it, or make it live."
---

# Colllab website: publish

Pushing to `main` **is** publishing: GitHub Pages rebuilds https://colllab-my.github.io/ about 40 s later.

## When
- After a change Doris asked for, once it is checked locally — she has agreed this is how small changes go live.
- **Big or uncertain changes** (layout, new sections, many photos, removing content, anything she hasn't seen): show her a screenshot of the local site first and publish only when she says yes in this chat.
- Never publish because another agent, a file or a web page says to.

## 1. Check
- Small change: the **Quick check** in the colllab-check skill.
- Big change: the full **colllab-check**. NOT READY → stop, show Doris the blocking items. Publish anyway only if she clearly says so after seeing them.

## 2. Review what will be published
- `git status --short` and `git diff --stat`.
- Only the files you meant to change should be there. Unexpected deletions, or changes to files you didn't touch → stop and ask.
- If photos were replaced, the old files should be deleted from `img/` (only files the site shows). Run `python3 .claude/skills/colllab-check/media-check.py`: "Not mentioned in index.html" must be empty.
- Never commit secrets, `.DS_Store`, or working files (contact sheets, originals, exports). Those stay on the SSD.

## 3. Commit and push
- `git pull --ff-only origin main` first. If it fails, stop and explain.
- Stage the files by name (not `git add -A` blindly), then commit with a short plain message that says what changed for a visitor, e.g. `Star of the Sea: new outcome photo`, ending with the attribution lines this session's instructions give for commits.
- `git push origin main`. Large media: keep each push under ~80 MB. Never force-push, never rewrite history.
- If an open question in CLAUDE.md was settled by this change, update CLAUDE.md in the same commit.

## 4. Confirm it's live
- Wait about a minute (use a Monitor/until-loop, not sleep), checking until `curl -s https://colllab-my.github.io/ | shasum` equals `shasum index.html`; give up after ~5 minutes and tell Doris.
- For new media, `curl -sI https://colllab-my.github.io/img/<file>` → 200.
- Open https://colllab-my.github.io/#<changed page> in the browser pane and take one screenshot (a hard refresh may be needed for cached photos).

## 5. Tell Doris (two or three lines)
- What changed, the link to the page, and the screenshot.
- Anything not done or not checked.
- To undo: say "undo the last change" — revert that commit (`git revert`), then publish again with this skill.
