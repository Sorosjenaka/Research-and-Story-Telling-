#!/usr/bin/env python3
"""
Portable Key-Art & 4-Part Sequential Shorts End-Card Builder (B4++ Standard).

Builds:
1. `<ep-dir>/thumbs/T1_<EP>_FINAL.png` (1920x1080 stop-scroll thumbnail)
2. `<ep-dir>/thumbs/T1_<EP>_B_CLEAN_NOTEXT.png` (1920x1080 clean A/B variant)
3. `<ep-dir>/thumbs/SHORTS_<EP>_ENDCARD_P1.png` .. `P4.png` (1080x1920)
   with `WAIT FOR PART 2/3/4 (FINALE)` / `FULL CASE COMPLETE`
   and `WATCH THE FULL VIDEO ON YOUTUBE · LINK IN BIO` underneath.
4. `<ep-dir>/thumbs/SHORTS_<EP>_4_ENDCARDS_PREVIEW.jpg` (4-up preview strip)

Example:
    python build_key_art_and_4_endcards.py \
      --ep-dir "./EP_REBRAND04_slug" \
      --ep-tag "EP04" \
      --raw-thumb "thumbs/T1_EP04_RAW_2K.jpg" \
      --line1 "ONE TYPO" \
      --line2 "$1 BILLION" \
      --subtag "DHAKA · 2016" \
      --kicker-topic "SWIFT HEIST" \
      --endcard-shots S010 S024 S039 S055
"""

import argparse
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter


def load_font(candidates, size):
    for fp in candidates:
        if pathlib.Path(fp).exists():
            return ImageFont.truetype(fp, size)
    return ImageFont.load_default()


FONT_IMP = [
    r"C:\Windows\Fonts\impact.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Impact.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]
FONT_BLD = [
    r"C:\Windows\Fonts\bahnschrift.ttf",
    r"C:\Windows\Fonts\arialbd.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
]


def draw_centered(draw_obj, y, text, font, fill, width=1080):
    bb = draw_obj.textbbox((0, 0), text, font=font)
    w = bb[2] - bb[0]
    draw_obj.text(((width - w) // 2, y), text, font=font, fill=fill)


def main():
    parser = argparse.ArgumentParser(description="Build 16:9 Hero Thumbnail + 4 Sequential 9:16 End-Cards.")
    parser.add_argument("--ep-dir", required=True, help="Episode directory")
    parser.add_argument("--ep-tag", required=True, help="Short tag like EP04")
    parser.add_argument("--raw-thumb", required=True, help="Relative path to 2K raw hero thumbnail inside ep-dir")
    parser.add_argument("--line1", required=True, help="Thumbnail top line (e.g. 'NO BULLETS')")
    parser.add_argument("--line2", required=True, help="Thumbnail main gold line (e.g. '3 MINUTES')")
    parser.add_argument("--subtag", required=True, help="Thumbnail archival tag (e.g. 'TOKYO · 1968')")
    parser.add_argument("--kicker-topic", required=True, help="Short series label on endcards (e.g. '300M YEN HEIST')")
    parser.add_argument("--endcard-shots", nargs=4, required=True, help="4 shot IDs for P1..P4 (e.g. S010 S024 S039 S055)")
    args = parser.parse_args()

    ep_dir = pathlib.Path(args.ep_dir).resolve()
    shots_dir = ep_dir / "shots"
    thumbs_dir = ep_dir / "thumbs"
    thumbs_dir.mkdir(parents=True, exist_ok=True)

    # 1. Hero Thumbnail (1920x1080) + Clean Variant
    raw = Image.open(ep_dir / args.raw_thumb).convert("RGBA")
    clean = raw.resize((1920, 1080), Image.Resampling.LANCZOS)
    clean_path = thumbs_dir / f"T1_{args.ep_tag}_B_CLEAN_NOTEXT.png"
    clean.convert("RGB").save(clean_path, optimize=True)

    thumb = clean.copy()
    grad = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for x in range(0, 920):
        alpha = int(155 * (1.0 - (x / 920.0)) ** 1.55)
        gd.line([(x, 0), (x, 620)], fill=(8, 11, 16, alpha))
    thumb = Image.alpha_composite(thumb, grad)

    f_top = load_font(FONT_IMP, 140)
    f_big = load_font(FONT_IMP, 212)
    f_sub = load_font(FONT_BLD, 46)

    x0, y0 = 86, 86
    shad = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shad)
    sd.text((x0 + 8, y0 + 10), args.line1, font=f_top, fill=(0, 0, 0, 235))
    sd.text((x0 + 10, y0 + 150), args.line2, font=f_big, fill=(0, 0, 0, 240))
    sd.text((x0 + 6, y0 + 422), args.subtag, font=f_sub, fill=(0, 0, 0, 220))
    shad = shad.filter(ImageFilter.GaussianBlur(radius=10))
    thumb = Image.alpha_composite(thumb, shad)

    txt = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    td = ImageDraw.Draw(txt)
    td.text((x0, y0), args.line1, font=f_top, fill=(246, 243, 236, 255), stroke_width=8, stroke_fill=(14, 16, 20, 255))
    td.text((x0, y0 + 140), args.line2, font=f_big, fill=(244, 188, 58, 255), stroke_width=10, stroke_fill=(14, 16, 20, 255))
    td.line([(x0 + 4, y0 + 394), (x0 + 400, y0 + 394)], fill=(244, 188, 58, 225), width=4)
    td.text((x0 + 4, y0 + 414), args.subtag, font=f_sub, fill=(236, 232, 222, 242), stroke_width=4, stroke_fill=(14, 16, 20, 255))

    thumb = Image.alpha_composite(thumb, txt)
    final_path = thumbs_dir / f"T1_{args.ep_tag}_FINAL.png"
    thumb.convert("RGB").save(final_path, optimize=True)

    # 2. 4 Sequential 9:16 End-Cards
    f_kicker = load_font(FONT_BLD, 36)
    f_part = load_font(FONT_IMP, 94)
    f_part_sm = load_font(FONT_IMP, 80)
    f_sub1 = load_font(FONT_BLD, 40)
    f_sub2 = load_font(FONT_BLD, 46)
    f_bio = load_font(FONT_IMP, 54)

    s1, s2, s3, s4 = args.endcard_shots
    cards = [
        (f"SHORTS_{args.ep_tag}_ENDCARD_P1.png", f"{s1}.jpg", f"PART 1 OF 4  ·  {args.kicker_topic}", "WAIT FOR PART 2", f_part, "CAN'T WAIT FOR THE NEXT PART?", "WATCH THE FULL VIDEO ON YOUTUBE", "LINK IN BIO"),
        (f"SHORTS_{args.ep_tag}_ENDCARD_P2.png", f"{s2}.jpg", f"PART 2 OF 4  ·  {args.kicker_topic}", "WAIT FOR PART 3", f_part, "CAN'T WAIT FOR THE NEXT PART?", "WATCH THE FULL VIDEO ON YOUTUBE", "LINK IN BIO"),
        (f"SHORTS_{args.ep_tag}_ENDCARD_P3.png", f"{s3}.jpg", f"PART 3 OF 4  ·  {args.kicker_topic}", "WAIT FOR PART 4 (FINALE)", f_part_sm, "CAN'T WAIT FOR THE FINALE?", "WATCH THE FULL VIDEO ON YOUTUBE", "LINK IN BIO"),
        (f"SHORTS_{args.ep_tag}_ENDCARD_P4.png", f"{s4}.jpg", "PART 4 OF 4  ·  FINALE", "FULL CASE COMPLETE", f_part_sm, "WANT EVERY DETAIL & TIMELINE?", "WATCH THE FULL VIDEO ON YOUTUBE", "LINK IN BIO"),
    ]

    strip = Image.new("RGB", (1080, 960), (10, 13, 18))
    for idx, (fname, shot_name, kicker, headline, hfont, alt1, alt2, bio) in enumerate(cards):
        ec = Image.new("RGBA", (1080, 1920), (10, 13, 18, 255))
        im = Image.open(shots_dir / shot_name).convert("RGBA").resize((960, 540), Image.Resampling.LANCZOS)
        ec.paste(im, (60, 410))
        ed = ImageDraw.Draw(ec)
        ed.rectangle([58, 408, 1022, 952], outline=(244, 188, 58, 210), width=3)
        draw_centered(ed, 238, kicker, f_kicker, (186, 196, 210, 225))
        draw_centered(ed, 298, headline, hfont, (244, 188, 58, 255))
        draw_centered(ed, 1025, alt1, f_sub1, (195, 204, 218, 230))
        draw_centered(ed, 1085, alt2, f_sub2, (246, 243, 236, 255))
        ed.line([(310, 1185), (770, 1185)], fill=(244, 188, 58, 210), width=3)
        draw_centered(ed, 1222, bio, f_bio, (244, 188, 58, 255))
        out_p = thumbs_dir / fname
        ec.convert("RGB").save(out_p, optimize=True)
        strip.paste(ec.convert("RGB").resize((270, 480), Image.Resampling.LANCZOS), (idx * 270, 240))

    preview_p = thumbs_dir / f"SHORTS_{args.ep_tag}_4_ENDCARDS_PREVIEW.jpg"
    strip.save(preview_p, quality=92)
    print(f"OK! Built {final_path.name}, {clean_path.name}, 4 End-Cards, and {preview_p.name}")


if __name__ == "__main__":
    main()
