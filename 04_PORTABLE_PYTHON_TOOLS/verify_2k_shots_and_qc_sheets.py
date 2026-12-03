#!/usr/bin/env python3
"""
Portable 2K Shot Verifier & Forensic QC Contact Sheet Builder (B4++ Standard).

Usage:
    python verify_2k_shots_and_qc_sheets.py --ep-dir "./EP_REBRAND04_slug" --total 56

Checks:
1. All S001.jpg..S0XX.jpg exist inside `<ep-dir>/shots/`.
2. Every shot meets native 2K width gate (`>= 2500 px`, expected `2752x1536`).
3. Every shot has a unique SHA256 hash (`0` duplicates).
4. Optional `<ep-dir>/thumbs/T1_*_RAW_2K.jpg` is also checked if present.
5. Writes `<ep-dir>/log_shots.csv` and builds crisp `1920x1800` QC contact sheets
   inside `<ep-dir>/qc_sheets/` for full-res limb, skin-tone & text audits.
"""

import argparse
import csv
import glob
import hashlib
import pathlib
import sys
from PIL import Image, ImageDraw, ImageFont


def main():
    parser = argparse.ArgumentParser(description="Verify native 2K shots and build QC contact sheets.")
    parser.add_argument("--ep-dir", required=True, help="Episode directory containing shots/ and thumbs/")
    parser.add_argument("--total", type=int, default=56, help="Total expected shots (default: 56)")
    parser.add_argument("--min-width", type=int, default=2500, help="Minimum width in px for 2K gate (default: 2500)")
    args = parser.parse_args()

    ep_dir = pathlib.Path(args.ep_dir).resolve()
    shots_dir = ep_dir / "shots"
    thumbs_dir = ep_dir / "thumbs"
    qc_dir = ep_dir / "qc_sheets"
    qc_dir.mkdir(parents=True, exist_ok=True)

    hashes = {}
    rows = []
    errors = []
    all_items = []

    for i in range(1, args.total + 1):
        sid = f"S{i:03d}"
        p = shots_dir / f"{sid}.jpg"
        if not p.exists():
            errors.append(f"MISSING: {sid}")
            continue
        with Image.open(p) as im:
            w, h = im.size
        if w < args.min_width:
            errors.append(f"LOW_RES: {sid} ({w}x{h} < {args.min_width}px)")
        sha = hashlib.sha256(p.read_bytes()).hexdigest()
        if sha in hashes:
            errors.append(f"DUPLICATE: {sid} == {hashes[sha]}")
        else:
            hashes[sha] = sid
        rows.append([sid, f"shots/{sid}.jpg", w, h, p.stat().st_size, sha[:12], "PASS_2K_B4PP"])
        all_items.append((sid, p))

    # Optional hero raw thumbnail
    raw_thumbs = sorted(glob.glob(str(thumbs_dir / "*RAW_2K*.jpg")))
    for rt in raw_thumbs:
        rp = pathlib.Path(rt)
        with Image.open(rp) as im:
            if im.width < args.min_width:
                errors.append(f"LOW_RES_THUMB: {rp.name} ({im.width}x{im.height})")
        all_items.append(("T1_RAW", rp))

    log_path = ep_dir / "log_shots.csv"
    with open(log_path, "w", newline="", encoding="utf-8") as f:
        wr = csv.writer(f)
        wr.writerow(["shot_id", "file", "width", "height", "bytes", "sha256_12", "status"])
        wr.writerows(rows)

    # Build 3x5 high-res contact sheets (640x360 per tile -> 1920x1800)
    font = ImageFont.load_default()
    chunk_size = 15
    for idx_sheet, start in enumerate(range(0, len(all_items), chunk_size), 1):
        items = all_items[start : start + chunk_size]
        cols = 3
        rows_n = (len(items) + cols - 1) // cols
        tw, th = 640, 360
        canvas = Image.new("RGB", (cols * tw, rows_n * th), (12, 16, 23))
        draw = ImageDraw.Draw(canvas)
        for idx, (label, path) in enumerate(items):
            r, c = divmod(idx, cols)
            with Image.open(path) as im:
                tile = im.resize((tw, th), Image.Resampling.LANCZOS)
            x, y = c * tw, r * th
            canvas.paste(tile, (x, y))
            draw.rectangle([x + 6, y + 6, x + 110, y + 30], fill=(0, 0, 0))
            draw.text((x + 12, y + 12), label, fill=(255, 220, 80), font=font)
        out_p = qc_dir / f"QC_SHEET_{idx_sheet:02d}.jpg"
        canvas.save(out_p, quality=94)
        print(f"SAVED QC SHEET: {out_p} ({canvas.size[0]}x{canvas.size[1]})")

    print(f"Verified shots: {len(rows)}/{args.total} | Unique 2K hashes: {len(hashes)} | Log: {log_path}")
    if errors:
        print("ERRORS FOUND:")
        for e in errors:
            print(" -", e)
        sys.exit(1)
    print("ALL 2K CHECKS PASSED!")


if __name__ == "__main__":
    main()
