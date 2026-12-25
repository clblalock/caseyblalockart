"""Create a private photo workspace and a draft gallery entry for one artwork."""

import argparse
from pathlib import Path
import re


# Edit these settings to change where you work and which folders you use.
PHOTO_ROOT = Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs" / "Desktop" / "Birds and Butt Plugs" / "Images"
REPO_ROOT = Path.home() / "Library" / "Mobile Documents" / "com~apple~CloudDocs" / "Desktop" / "Birds and Butt Plugs" / "caseyblalockart"

FOLDERS = ("crops", "glaze-input", "glaze-output", "finished")

# {work_id} is filled in from the command line. Repeat the image block for details.
DRAFT = """---
layout: artwork
artwork_id: "{work_id}"
title:                 # Artwork title
description:           # Short gallery description
artist:
year:
medium:
dimensions:
series:                # printmaking, drawing-painting or sketchbook
collection_name:
tags: []
featured: false
published: false
copyright:
images:
  - image: /assets/artwork/{work_id}.jpg
    alt:               # Describe what someone would see in this image.
    caption:
---

<!-- Write the longer story of the piece here, if you like. -->
"""

ROOT = Path(__file__).resolve().parents[1]


def new_artwork(work_id: str) -> None:
    """Create missing folders and a new draft, preserving previous edits."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", work_id):
        raise ValueError("Use a name like work-001 with lowercase letters, digits, - or _.")

    workspace = PHOTO_ROOT / work_id
    if workspace.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a PHOTO_ROOT outside the website repository.")
    for name in FOLDERS:
        (workspace / name).mkdir(parents=True, exist_ok=True)
    print(f"Photo folder: {workspace}")

    draft = (workspace / f"{work_id}.md")
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.mkdir(parents=True, exist_ok=True)
    try:
        with draft.open("x", encoding="utf-8") as file:
            file.write(DRAFT.replace("{work_id}", work_id))
    except FileExistsError:
        print(f"Kept existing entry: {draft}")
    else:
        print(f"Created draft: {draft}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("work_id", help="Artwork name, for example work-001")
    try:
        new_artwork(parser.parse_args().work_id)
    except (OSError, ValueError) as error:
        parser.error(str(error))
