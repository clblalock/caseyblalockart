"""Validate the Jekyll manifest or prepare a private review JPEG. Does not run Glaze."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
STATIC = {"robots.txt", "assets/site.css", "assets/site.js"}
STATIC.update(f"assets/design/{name}.svg" for name in ("mark", "hills", "fronds", "shapes", "stems"))
COPYRIGHT = 33432  # EXIF Copyright


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate(manifest):
    root = Path(manifest["source"])
    limit = manifest["limit"]
    require(type(limit) is int and limit > 0, "Invalid artwork_max_dimension")
    allowed = set(STATIC)
    for record in manifest["records"]:
        label = record["record"]
        require(record.get("published") is True and record.get("approved") is True,
                f"{label} needs explicit publication and approval")
        glaze = record.get("glaze") or {}
        require(glaze.get("confirmed") is True, f"{label} needs human confirmation of Glaze processing")
        owner = record.get("copyright")
        require(isinstance(owner, str) and owner.strip(), f"{label} needs a copyright owner")
        photos = record.get("images")
        require(isinstance(photos, list) and photos, f"{label} needs images")
        for photo in photos:
            src = photo.get("image", "")
            require(re.fullmatch(r"/assets/artwork/[a-z0-9_-]+\.jpg", src), f"Invalid image path in {label}")
            require(str(photo.get("alt") or "").strip(), f"Missing alt text for {src}")
            rel = src[1:]
            path = root / rel
            require(rel not in allowed and rel in manifest["files"] and path.is_file(),
                    f"Duplicate or missing artwork {src}")
            require(path.resolve() == path.absolute(), f"Symlink forbidden for {src}")
            require(digest(path) == photo.get("sha256"), f"File differs from approval for {src}")
            check_jpeg(path, owner, limit)
            allowed.add(rel)
    for rel in manifest["files"]:
        require(rel in allowed, f"Unapproved static file {rel}")
        require((root / rel).resolve() == (root / rel).absolute(), f"Symlink forbidden for {rel}")
    print(f'{len(manifest["records"])} approved artwork records')


def check_jpeg(path, owner, limit):
    from PIL import Image

    with Image.open(path) as photo:
        require(photo.format == "JPEG" and max(photo.size) <= limit, f"Wrong format or size for {path}")
        exif = photo.getexif()
        require(exif.get(COPYRIGHT) == owner, f"Copyright mismatch for {path}")
        require(set(exif) == {COPYRIGHT}, f"Unexpected EXIF metadata for {path}")
        require(not any(k in photo.info for k in ("xmp", "comment", "photoshop")),
                f"Unexpected image metadata for {path}")
        photo.load()


def prepare(args):
    import yaml
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    limit = yaml.safe_load((ROOT / "_config.yml").read_text())["artwork_max_dimension"]
    require(type(limit) is int and limit > 0, "Invalid artwork_max_dimension")
    for path in (args.input, args.output):
        require(ROOT not in path.resolve().parents, "Keep preparation files outside this repository")
    require(args.output.suffix == ".jpg", "Output must end in .jpg")
    require(args.owner.strip() and args.owner.isascii(), "Use a nonempty ASCII credit for EXIF")
    with Image.open(args.input) as original:
        image = ImageOps.exif_transpose(original).convert("RGB")
    image.thumbnail((limit, limit), Image.Resampling.LANCZOS)
    image.info.clear()
    if args.watermark:
        draw = ImageDraw.Draw(image, "RGBA")
        font = ImageFont.load_default(size=max(12, image.width // 36))
        bounds = draw.textbbox((0, 0), args.watermark, font=font)
        require(bounds[2] + 24 <= image.width and bounds[3] + 24 <= image.height,
                "Watermark too large for this image")
        draw.text((image.width - 12, image.height - 12), args.watermark, anchor="rb",
                  font=font, fill=(255, 255, 255, 190), stroke_width=1, stroke_fill=(0, 0, 0, 110))
    exif = Image.Exif()
    exif[COPYRIGHT] = args.owner
    with args.output.open("xb") as stream:
        image.save(stream, format="JPEG", quality=85, exif=exif)
    check_jpeg(args.output, args.owner, limit)
    print("Private review copy. Glaze processing and approval are not verified by this tool.")
    print("sha256:", digest(args.output))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("check", help="Read a build manifest from Jekyll on stdin")
    prep = sub.add_parser("prepare", help="Prepare a review copy from a private Glaze output")
    prep.add_argument("input", type=Path)
    prep.add_argument("output", type=Path)
    prep.add_argument("--owner", required=True)
    prep.add_argument("--watermark")
    options = parser.parse_args()
    try:
        if options.action == "check":
            validate(json.load(sys.stdin))
        else:
            prepare(options)
    except (ValueError, OSError, ImportError) as error:
        sys.exit(f"Artwork check failed: {error}")
