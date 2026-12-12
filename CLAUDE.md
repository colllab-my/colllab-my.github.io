# Colllab 社计手 website — guide for Claude Code

This repository **is** the Colllab website, live at **https://colllab-my.github.io/** (GitHub Pages, built from `main`, root folder, about 40 s after each push). Owner: Doris Quek (GitHub `DorisQuek`), founder of Colllab, a collective for participatory architecture in Malaysia (registered as Persatuan Penyelidikan Seni Bina Kolaborasi, PPM-003-14-03102022).

## How Doris works with it
- She asks for changes in plain words, often with screenshots. Make the change, check it, then **commit and push to `main`** — pushing is publishing. If a change is large or uncertain, show it first (screenshot of a local run) and push when she says so.
- After pushing, open https://colllab-my.github.io/ to confirm it went live (refresh may be needed for a minute or two).
- Moved here from a Claude artifact on 8 Dec 2026 (https://claude.ai/artifact/EzyifCfro9yf481qgAPKGa, last version 1796721611-a156). **That artifact is now a frozen backup — do not edit it.** This repository is the only working copy.
- Keep replies short and visual; Doris is an architect, not a developer.

## Start, check, publish
Three project skills in `.claude/skills/` (Doris can just say the words):
- **colllab-start** — "start the site": pull the latest, check the SSD and Drop here, run the site at http://localhost:8765 (`python3 .claude/serve.py` from Bash in the background; it tells the browser not to keep old copies), brief Doris.
- **colllab-check** — "check the site": a fresh reviewer agent tests every page, photo, film and the phone layout; report to `00 Master/_Reports/`. Its `page-check.js` and `media-check.py` also do the quick check after small changes.
- **colllab-publish** — after each change, or "publish": review, commit, push to `main`, confirm it's live.

## Files
- `index.html` — the whole site: one page, one `<style>` block in `<head>`, scripts at the end. Pages by hash: home, `#about`, `#timeline`, one per project id (`#keramat`, `#playscape`, `#duologue`, `#bamboo`, `#flowscape`, `#paws-eden`, `#star-of-the-sea`, `#unreel`, `#gap-space`, `#charcoal`, `#reel-life`, `#shoka`, `#rezeki`, `#sinmin`, `#cambodia`, `#light-up` (Sinderut 2024 and Nyamok 2025 as one page, Doris 10 Dec), `#new-villages` (photos Douglas Ho), `#renrenji` (之索椅亲, Xiao En Memorial Park)).
- `img/` — every photo and film the site shows, nothing else. Keep it that way (GitHub Pages limit ~1 GB; repo now ~140 MB).
  - `o-<id>.jpg` homepage card = final outcome photo (2400 px); `img/m/<name>.jpg` 1200 px phone copies used through `srcset` (list `SM`).
  - `c-<id>.jpg` project hero photo; `pv-<id>.mp4/.jpg` and `film-unreel.mp4/.jpg` project films + posters (1280 px, no sound, H.264 crf 23).
  - `s-<id>-<ect|ate|ive><n>.jpg` chapter photos for Collect / Collate / Collective (n=0 is the large one, 2000 px; others 1300 px).
  - `b-*`, plain `<id>.jpg`, `x-*` older gallery photos (only Duologue still shows a gallery).
  - `hbp-<id>-<n>.jpg` every page of the flippable books (Keramat, Playscape, Paw's Eden handbooks; Rezeki exhibition booklet from Canva "Rezeki_A3"), rendered from `doc/handbook-<id>.pdf` / `doc/booklet-rezeki.pdf`; `duo-v<n>.jpg` / `duo-sp<n>.jpg` Duologue 2021 video posters and speaker portraits.
  - `rla-*` Reel-life Archival drawings and GIFs from reellifearchival.com, grouped XL→XS, shown inverted (`filter:invert(.957)`, white lines on the black ground); `rz-w<n>.jpg/.mp4` the six Rezeki works.
  - `lm-<id>-<n>.jpg` the bottom outcome gallery of each built project (list `SLD`); Sho'ka's are workshop photos.
  - `tl-<id>-<n>.jpg` photos for the project timelines (Gap Space, Charcoal; list `PH`).
  - `rl6-<trade>.jpg` covers of the six trade films (Instagram @reellife_archival); `rl6p-<trade>-<n>.jpg` the posters/exhibits beside each film (Eslite, Aug 2023; no trawler poster found yet).
  - `shk-kit-<n>.webp` Sho'ka cards and play boards, white paper cut away, with the print PDFs `doc/shoka-*.pdf` (from OneDrive Col 12_Village Vision Workshop/Graphic Info/USR).
  - `mk-lab.mp4/.jpg` the About lab film (25 s loop): Keramat bent ply (from SSD `00 Master/03 Media/keramat/v00`, 54–64 s) → mixing and ramming earth bricks (Re-imagining Charcoal, April 19 Ram Earth Workshop DSCF4937 4–10 s, IMG_2916 6–15 s).
- `.nojekyll` keeps GitHub from processing the files.

## Data inside index.html
- `P` — the projects (18, in order of start date; Creative Archival was replaced by Reel-life Archival on 9 Dec 2026, Rezeki, 14 Days with Bamboo and Flowscape added). Flowscape uses its own step names (Bending the pipe / Stringing / Assembly on site); its photos are in SSD `05 Photo Albums/2509 KL Kuchai Lama/250922` — never show the factory space, its workers or the flyover river bank (not ours): `id, co` (1 = started by a partner: Sin Min, Cambodia, Sho'ka, Light-Up, Lighthouse, New Villages, Renrenji; shown behind the "Collaborative projects" arrow at the end of the homepage strip), `cat, n` (name), `y` (years), `place, fmt, with, img` (card), `hero, gal, fit, t` (lede text), `q`.
- `SEC[id]` — the three chapter texts `[heading, 中文, text]`. `SP[id] = {ect, ate, ive}` — chapter photos `[file, caption]`. Drawn by `chapters(p)`; projects without `SP` show text + `gal`.
- `CHX[id]` — extra HTML after each chapter (`null` to skip). `SLD[id]` — bottom outcome gallery (not on Sho'ka, Reel-life, Duologue: publishing/game projects). `PTL`/`PTX`/`PH` — a project's own timeline ("Along the way", Gap Space, Reel-life, Charcoal) with photo rows. `SIX` — six trade films with their posters (Reel-life). `SITE` — blinking project-site button in the hero (Charcoal). `KIT` — Sho'ka's seven stages as a timeline with the cards (Sho'ka has no Collect/Collate chapters). `HB` — flippable books (`nolk:1` hides the PDF link).
- `PPL[id]` — people involved (names only; Light-Up from the 2025 registration sheet). `SPON[id]` — "With support from" logo strip (Star of the Sea, Unreel), files `img/sp-<name>.png`: white on transparent, from OneDrive Colllab Home › 261207 Google Drive copy – col.08 + col.09 reel life pangkor › Logo. `FILMS` — project films (`src, poster, a, b` in/out seconds, `id, cap`). `TL={2020:[…],…,2026:[…]}` — timeline entries, drawn by `drawTL(y)`: newest year first; in a year, undated ("Through the year") on top, then December back to January. One entry per project per year (month ranges like `Apr – Jun`). Fields: `ig` = key Instagram post code (from @colllab.my, @gap__space or @doris_____q); `k:'co'` = with partners (dark-grey label), `ft` = featured (outline), `k:'plan'` = not yet held (dashed); Colllab's own = white. Don't bulk-read Instagram through Doris's Chrome: it got her session rate-limited (HTTP 429) on 9 Dec.
- Opening film: `STAGE.play(done)`; `#what` moved into `#top` with class `wst`; plays once and stays on its last scene (class `fin`); a refresh always starts at the top (`scrollRestoration='manual'`, homepage hashes dropped on load).

## Design rules (agreed with Doris)
- Black ground `--bg:#0b0b0b` everywhere (no pure #000 sections — it shows a seam), white ink `--ink:#f5f5f2`, muted `--mute:#a3a39c`.
- Type: titles **Archivo** font-stretch 62%, weight 800; text **Atkinson Hyperlegible Next**; Chinese **Noto Sans SC** (Google Fonts). Project reading text 14 px / 1.65 (Doris's own site is ~13.7 px). Nothing below 14 px on phones in scenes.
- **The L cut:** the third L of the wordmark ends in a 45° cut at its bottom-right foot. Every cut corner on the site is that same corner — bottom-right, 45°, `--k: clamp(28px,3.2vw,48px)`.
- Wordmark paths `#wm` match the official logo exactly (logo PDF: `03 Colllab/Past/2020 Keramat Garden Library/05 Text/01_About Us/02_Graphic Representation [Branding]/Logos/colllab logo/colllab_logo.pdf`). The "co" opening animation is drawn from the logo's own c/ɔ letters — never replace with a font.
- Homepage: opening film → "Scroll down for our selected projects" (lands on the project strip, full screen) → project strip (hover/tap opens a project; outcome photo or film) → "Know more about us" band → "Interested in collaborating?" + footer. 20 : 80 and 50 : 50 live on About (`#how-we`, `#how-80`, `#how-5050`).
- Project page: full-screen hero (film where there is one) → facts → people → lede → three chapters (Collect 收集 / Collate 整合 / Collective 凝聚, or the project's own phase names), each text beside one large 3:2 photo plus a row of 2–3 smaller 4:3 photos with "what, when" captions; chapters alternate sides → outcome photo full-bleed → Next project.
- Timeline: quiet, like an archive register; one line per entry, type filter.
- The Colllab site must look different from Doris's own portfolio site (dorisquek.github.io).

## Where the material is
Doris's SSD "DQ Archive" (on her Mac at `/Volumes/DQ Archive`): project folders `03 Colllab/Past/<year> <project>/01 Photos|03 Video|05 Text`, current work `03 Colllab/CL 25xx …`, shared media `00 Master/03 Media/`, working files `00 Master/06 Working Files/` (e.g. "261208 Colllab project page curation" — contact sheets, chosen photos and captions JSON; "261208 Colllab film cut picker/cuts" — the film cuts). Prepare photos at 2000/1300 px with light auto-levels; films 1280 px, no sound.

## Still open (ask Doris before guessing)
- Check the project texts (written by Claude from her documents), esp. Star of the Sea, Gap_Space, Creative Archival; Keramat on-site days (photo folders say 7–19 Dec 2020, a write-up says 6 days).
- Star of the Sea has no finished-outcome photo yet; Duologue has no photos of its own (only the speaker illustrations).
- Contact email for the site; 社计手 and "Duologue" spelling to confirm; categories per project.
- Timeline: Renrenji moved to Aug 2026 from Instagram (to confirm). Settled 11 Dec 2026: TEDx removed (Doris); Muar 4–6 Aug 2023 and Weave Taoyuan Jun – Jul 2024 (25 Jun – 2 Jul) from photo dates on the SSD; Light-Up Nyamok text from the Light-Up page; Flowscape 2026 not started yet (`k:'plan'`); KL Republic was not in the 2026 NUS workshop; Rezeki set-up 11–30 Jun, on show 1 Jul – 1 Nov 2026 (Asia MoMA contract, SSD `CL 2600 Rezeki/05 Text`).
- Rezeki: photographer of the best gallery photos (r001/r007/r009) and permission; workers' faces in "Can We Play?".
- Later: point the domain **colllab.my** at this site (Settings → Pages → Custom domain + DNS at the registrar).
