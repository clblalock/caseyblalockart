"""Export website photos, thumbnails and shop photos, make Glaze inputs, or check site files."""

import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
STATIC = {"robots.txt", "assets/site.css", "assets/site.js"}
STATIC.update(f"assets/design/{name}.svg" for name in ("mark", "hills", "fronds", "shapes", "stems"))
COPYRIGHT = 33432  # EXIF Copyright
# Long-edge presets in pixels. The website size comes from _config.yml.
TARGET_SIZES = {"thumbnail": 320, "etsy": 2700, "bigcartel": 1000, "shopify": 2048}


def require(condition: object, message: str) -> None:
    """Raise ValueError when a condition is false, including an empty string or list."""
    if not condition:
        raise ValueError(message)


def validate(manifest: dict[str, Any]) -> None:
    """Match Jekyll's selected artwork records to the files it will publish.

    The plugin sends paths relative to the site source. Start with the theme
    assets and add each gallery JPEG once, so unreferenced files stand out.
    """
    root = Path(manifest["source"])
    limit = manifest["limit"]
    require(type(limit) is int and limit > 0, "Invalid artwork_max_dimension")
    allowed = set(STATIC)
    for record in manifest["records"]:
        label = record["record"]
        photos = record.get("images")
        require(isinstance(photos, list) and photos, f"{label} needs images")
        for photo in photos:
            src = photo.get("image", "")
            require(re.fullmatch(r"/assets/artwork/[a-z0-9_-]+\.jpg", src), f"Invalid image path in {label}")
            require(str(photo.get("alt") or "").strip(), f"Missing alt text for {src}")
            # Gallery URLs start with a slash. Jekyll lists files relative to the source.
            rel = src[1:]
            path = root / rel
            require(rel not in allowed and rel in manifest["files"] and path.is_file(),
                    f"Duplicate or missing artwork {src}")
            require(path.resolve() == path.absolute(), f"Symlink forbidden for {src}")
            check_jpeg(path, limit)
            allowed.add(rel)
    for rel in manifest["files"]:
        require(rel in allowed, f"Unexpected static file {rel}")
        require((root / rel).resolve() == (root / rel).absolute(), f"Symlink forbidden for {rel}")
    print(f'{len(manifest["records"])} artwork records')


def check_jpeg(path: Path, limit: int) -> None:
    """Read a gallery JPEG and check its long edge and metadata before publication."""
    from PIL import Image

    with Image.open(path) as photo:
        require(photo.format == "JPEG" and max(photo.size) <= limit, f"Wrong format or size for {path}")
        exif = photo.getexif()
        require(set(exif) <= {COPYRIGHT}, f"Unexpected EXIF metadata for {path}")
        require(not any(k in photo.info for k in ("xmp", "comment", "photoshop")),
                f"Unexpected image metadata for {path}")
        # Image.open reads the header first. Decode the pixels to catch corrupt data.
        photo.load()


def photo_limit(target: str) -> int:
    """Return the maximum long edge in pixels for the chosen destination."""
    import yaml

    if target in TARGET_SIZES:
        return TARGET_SIZES[target]
    limit = yaml.safe_load((ROOT / "_config.yml").read_text())["artwork_max_dimension"]
    require(type(limit) is int and limit > 0, "Invalid artwork_max_dimension")
    return limit


def prepare(args: argparse.Namespace) -> None:
    """Write a sized copy beside the input or at the requested output path.

    `glaze-input` creates the PNG to open in the separate Glaze app.
    `prepare` writes a JPEG from either the original crop or the app's
    output. Both commands assume the colors are already in sRGB.
    """
    from PIL import Image, ImageDraw, ImageFont, ImageOps

    before_glaze = args.action == "glaze-input"
    limit = photo_limit(args.target)
    if args.output is None:
        suffix = "-glaze-input.png" if before_glaze else ".jpg"
        args.output = args.input.with_name(f"{args.input.stem}-{args.target}{suffix}")
    for path in (args.input, args.output):
        require(ROOT not in path.resolve().parents, "Keep preparation files outside this repository")
    if before_glaze:
        require(args.output.suffix == ".png", "Glaze input must end in .png")
        if args.max_side is not None:
            require(0 < args.max_side <= limit, f"Choose --max-side between 1 and {limit}")
            limit = args.max_side
    else:
        require(args.output.suffix == ".jpg", "Output must end in .jpg")
        if args.owner is not None:
            require(args.owner.strip() and args.owner.isascii(), "Use a nonempty ASCII credit for EXIF")
    with Image.open(args.input) as original:
        if before_glaze:
            require(original.format == "PNG" and original.mode == "RGB" and
                    "transparency" not in original.info,
                    "Export a flattened RGB PNG from GIMP")
        # Apply the camera's orientation to the pixels before discarding its metadata.
        image = ImageOps.exif_transpose(original).convert("RGB")
    # A square bounding box limits either orientation without cropping or enlarging.
    image.thumbnail((limit, limit), Image.Resampling.LANCZOS)
    image.info.clear()
    if args.watermark:
        # Draw at the final size so the margin stays 12 pixels on every export.
        draw = ImageDraw.Draw(image, "RGBA")
        font = ImageFont.load_default(size=max(12, image.width // 36))
        bounds = draw.textbbox((0, 0), args.watermark, font=font)
        require(bounds[2] + 24 <= image.width and bounds[3] + 24 <= image.height,
                "Watermark too large for this image")
        draw.text((image.width - 12, image.height - 12), args.watermark, anchor="rb",
                  font=font, fill=(255, 255, 255, 190), stroke_width=1, stroke_fill=(0, 0, 0, 110))
    # Exclusive creation ("xb") keeps an earlier export intact if the name is reused.
    if before_glaze:
        with args.output.open("xb") as stream:
            image.save(stream, format="PNG")
        print("PNG for Glaze. This command does not run Glaze.")
    else:
        # Build fresh EXIF so a credit can travel with the JPEG without camera details.
        exif = Image.Exif()
        if args.owner:
            exif[COPYRIGHT] = args.owner
        with args.output.open("xb") as stream:
            image.save(stream, format="JPEG", quality=85, exif=exif if args.owner else b"")
    print(f"{args.target}: {args.output} ({image.width} x {image.height} px, "
          f"{args.output.stat().st_size:,} bytes)")
    if args.target == "etsy" and min(image.size) < 2000:
        print("Below Etsy's recommended 2000 pixels on both sides. Check the crop and source size.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    sub.add_parser("check", help="Read a build manifest from Jekyll on stdin")
    png = sub.add_parser("glaze-input", help="Size a private sRGB PNG for optional Glaze processing")
    prep = sub.add_parser("prepare", help="Export a JPEG directly from a photo or a Glaze result")
    for command in (png, prep):
        command.add_argument("input", type=Path)
        command.add_argument("--watermark", help="Optional visible credit")
        command.add_argument("--target", choices=("website", *TARGET_SIZES), default="website")
        command.add_argument("output", type=Path, nargs="?",
                             help="Default: save beside the input with the destination in the name")
    png.add_argument("--max-side", type=int, help="Try a smaller long edge in pixels")
    prep.add_argument("--owner", help="Optional ASCII credit for EXIF")
    options = parser.parse_args()
    try:
        if options.action == "check":
            validate(json.load(sys.stdin))
        else:
            prepare(options)
    except (ValueError, OSError, ImportError) as error:
        sys.exit(f"Artwork check failed: {error}")
