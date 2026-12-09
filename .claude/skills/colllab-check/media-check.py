#!/usr/bin/env python3
"""Check img/ against the site's media rules. Run from the repo root:
    python3 .claude/skills/colllab-check/media-check.py
Reports: files not mentioned in index.html, photo widths outside the rules,
films that are not 1280 px or still have sound, very large files, repo size.
Needs only macOS (uses `sips` for photo sizes)."""
import os, re, struct, subprocess, sys

ROOT = os.getcwd()
IMG = os.path.join(ROOT, "img")
html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()


def photo_width(path):
    """Long edge in px (portrait photos are sized by their height)."""
    out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", path], capture_output=True, text=True).stdout
    nums = [int(n) for n in re.findall(r"pixel(?:Width|Height): (\d+)", out)]
    return max(nums) if nums else None


def mp4_tracks(path):
    """Return list of (handler, width) for each track, reading mp4 boxes directly."""
    tracks = []
    with open(path, "rb") as f:
        data = f.read()

    def walk(start, end, trak=None):
        i = start
        while i + 8 <= end:
            size, kind = struct.unpack(">I4s", data[i:i + 8])
            hdr = 8
            if size == 1:
                size = struct.unpack(">Q", data[i + 8:i + 16])[0]; hdr = 16
            elif size == 0:
                size = end - i
            if size < hdr:
                break
            kind = kind.decode("latin1")
            body = i + hdr
            if kind == "trak":
                t = {"handler": None, "width": None}
                walk(body, i + size, t)
                tracks.append((t["handler"], t["width"]))
            elif kind in ("moov", "mdia", "minf", "stbl"):
                walk(body, i + size, trak)
            elif kind == "hdlr" and trak is not None:
                trak["handler"] = data[body + 8:body + 12].decode("latin1")
            elif kind == "tkhd" and trak is not None:
                w = struct.unpack(">I", data[i + size - 8:i + size - 4])[0] >> 16
                trak["width"] = w
            i += size

    walk(0, len(data))
    return tracks


problems, unused, total = [], [], 0
for dirpath, _, files in os.walk(IMG):
    for name in sorted(files):
        if name.startswith("."):
            continue
        path = os.path.join(dirpath, name)
        rel = os.path.relpath(path, ROOT)
        size = os.path.getsize(path); total += size
        stem = os.path.splitext(name)[0]
        if stem not in html:
            unused.append(rel)
        if size > 8 * 1024 * 1024:
            problems.append(f"{rel}: large file, {size/1048576:.1f} MB")
        if name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            w = photo_width(path)
            if w is None:
                continue
            if "/m/" in rel.replace(os.sep, "/"):
                want = (1100, 1300)          # phone copies ~1200
            elif name.startswith("o-"):
                want = (2000, 2600)          # outcome photos ~2400
            elif re.match(r"s-.*-(ect|ate|ive|sit|int|mat|dis|man|spa|whl|bam|tra|exh|doc)0\.", name):
                want = (1800, 2200)          # large chapter photo ~2000
            elif name.startswith("s-"):
                want = (1150, 1450)          # small chapter photos ~1300
            elif name.startswith(("pv-", "film-", "mk-")):
                want = (1100, 1400)          # film posters ~1280
            else:
                want = (1000, 2600)
            if not want[0] <= w <= want[1]:
                problems.append(f"{rel}: {w} px long edge (expected {want[0]}–{want[1]})")
        elif name.lower().endswith(".mp4"):
            tr = mp4_tracks(path)
            if any(h == "soun" for h, _ in tr):
                problems.append(f"{rel}: film still has a sound track")
            vw = [w for h, w in tr if h == "vide"]
            if vw and vw[0] != 1280:
                problems.append(f"{rel}: film is {vw[0]} px wide (expected 1280)")

print(f"img/ total: {total/1048576:.0f} MB in {sum(len(f) for _,_,f in os.walk(IMG))} files")
print("\nNot mentioned in index.html (maybe unused):" + ("".join("\n  " + u for u in unused) or " none"))
print("\nOutside the media rules:" + ("".join("\n  " + p for p in problems) or " none"))
