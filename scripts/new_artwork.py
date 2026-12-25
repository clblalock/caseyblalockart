"""Create a private photo workspace and a draft gallery entry for one artwork."""

import re
import sys

if __package__:
    from . import constants
else:
    import constants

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


def new_artwork(work_id: str) -> None:
    """Create missing folders and a new draft, preserving previous edits."""
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", work_id):
        raise ValueError("Use a name like work-001 with lowercase letters, digits, - or _.")

    workspace = constants.PHOTO_ROOT / work_id
    if workspace.resolve().is_relative_to(constants.REPO_ROOT):
        raise ValueError("Choose a PHOTO_ROOT outside the website repository.")
    for name in constants.FOLDERS:
        (workspace / name).mkdir(parents=True, exist_ok=True)
    print(f"Photo folder: {workspace}")

    draft = workspace / f"{work_id}.md"
    if draft.is_dir():
        raise IsADirectoryError(f"A folder occupies the draft path: {draft}")
    try:
        with draft.open("x", encoding="utf-8") as file:
            file.write(DRAFT.replace("{work_id}", work_id))
    except FileExistsError:
        print(f"Kept existing entry: {draft}")
    else:
        print(f"Created draft: {draft}")


if __name__ == "__main__":
    options = constants.parse_new_artwork_args()
    try:
        new_artwork(options.work_id)
    except (OSError, ValueError) as error:
        sys.exit(f"Could not create artwork: {error}")
