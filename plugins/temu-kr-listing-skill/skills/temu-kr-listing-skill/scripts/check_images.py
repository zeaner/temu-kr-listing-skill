#!/usr/bin/env python3
"""Technical preflight only; requires Pillow."""
import argparse
import json
import sys
from pathlib import Path
from PIL import Image, ImageOps

def inspect(p, kind):
    issues = []
    result = {"file": str(p), "kind": kind}
    try:
        result["bytes"] = p.stat().st_size
        if result["bytes"] > 3_000_000:
            issues.append("file exceeds conservative 3 MB limit")
        with Image.open(p) as im:
            im.verify()
        with Image.open(p) as im:
            w, h = ImageOps.exif_transpose(im).size
            result.update(width=w, height=h, format=im.format)
            if getattr(im, "n_frames", 1) != 1:
                issues.append("not a single static image")
        if kind == "non-apparel":
            if w != h or min(w, h) <= 800:
                issues.append("requires 1:1 and both dimensions >800 px")
        elif kind == "apparel":
            if w * 4 != h * 3 or w <= 1340 or h <= 1785:
                issues.append("requires 3:4, width >1340 and height >1785 px")
        elif w <= 480 or h < 100 or w * 3 < h:
            issues.append("requires width >480, height >=100, width:height >=1:3")
    except Exception as exc:
        issues.append(f"image unreadable: {exc}")
    result.update(technical_pass=not issues, issues=issues,
                  visual_and_factual_check="manual review required")
    return result

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--kind", choices=["non-apparel", "apparel", "detail"], required=True)
    ap.add_argument("--carousel", action="store_true", help="check 3–10 images for one SKU")
    ap.add_argument("files", nargs="+", type=Path)
    args = ap.parse_args()
    if args.carousel and args.kind == "detail":
        ap.error("--carousel applies to SKU carousel images only")
    results = [inspect(p, args.kind) for p in args.files]
    count_pass = (3 <= len(args.files) <= 10 and len({p.resolve() for p in args.files}) == len(args.files)) if args.carousel else None
    passed = all(x["technical_pass"] for x in results) and count_pass is not False
    print(json.dumps({"technical_pass": passed, "carousel_count_pass": count_pass, "files": results,
        "note": "Technical checks only; verify actual SKU, visual compliance and live upload requirements separately."},
        ensure_ascii=False, indent=2))
    return 0 if passed else 1

if __name__ == "__main__":
    sys.exit(main())
