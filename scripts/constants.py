"""Shared settings and command-line parsers for the local website tools."""

from __future__ import annotations

import argparse
from pathlib import Path


# Each artwork gets its own folder under Images on the iCloud Desktop.
PHOTO_ROOT = (
    Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs"
    / "Desktop" / "Birds and Butt Plugs" / "Images"
)
FOLDERS = ("crops", "glaze-input", "glaze-output", "finished")

# Use the checkout containing these scripts for Jekyll and repository safeguards.
REPO_ROOT = Path(__file__).resolve().parents[1]

# Long-edge presets in pixels. The website size comes from _config.yml.
TARGET_SIZES = {"thumbnail": 320, "etsy": 2700, "bigcartel": 1000, "shopify": 2048}


def parse_new_artwork_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Read the single artwork ID used for the workspace and Markdown draft."""
    parser = argparse.ArgumentParser(description="Create an artwork folder and a draft gallery entry.")
    parser.add_argument("work_id", help="Artwork name, for example work-001")
    return parser.parse_args(argv)


def parse_artwork_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Read the Jekyll check command or the options for an image export."""
    parser = argparse.ArgumentParser(description="Export artwork photos or check gallery files.")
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
    return parser.parse_args(argv)


def parse_audit_args(argv: list[str] | None = None) -> argparse.Namespace:
    """Read the directory containing the generated site."""
    parser = argparse.ArgumentParser(description="Audit the generated site without network requests.")
    parser.add_argument("directory", type=Path, nargs="?", default=Path("_site"),
                        help="Jekyll output directory (default: _site)")
    return parser.parse_args(argv)
