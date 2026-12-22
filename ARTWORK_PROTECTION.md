# Artwork protection

No original artwork belongs anywhere in this repository, including ignored directories, issue attachments or Git history. A public repository can expose a file even if Jekyll never renders it. Keep raw scans, originals, intermediate Glaze outputs, private drafts and review material in a separate private location. Never add a raster image to `assets/design`. Its reviewed SVG graphics are decorative placeholders and site identity elements.

## Prepare a review copy

1. Confirm ownership and permission to publish. Keep a private record of the source and rights.
2. Use Glaze privately for **each** artwork image, including details and alternate images. Follow the [Glaze project guidance](https://glaze.cs.uchicago.edu/faq.html). Save the processing evidence and version privately. If any image has uncertain status, stop and leave the work unpublished.
3. Set `artwork_max_dimension` in `_config.yml` if necessary. The default longest side is 1,000 pixels. Activate the project virtual environment. Use a private Glaze output and a new private destination outside the checkout.

```sh
python3 scripts/artwork.py prepare "$HOME/Private/glaze-output.png" \
  "$HOME/Private/review.jpg" --owner "Rights holder" --watermark "Rights holder"
```

Substitute the actual owner and filenames. Omit `--watermark` for no overlay. This utility applies orientation, reduces the longest side without enlarging, optionally embeds visible text in pixels, and writes an RGB JPEG with fresh EXIF Copyright. It accepts an ASCII owner credit and discards source metadata including GPS. It never runs Glaze, confirms processing, grants approval or copies files into the site. Use an appropriate sRGB source and check colors visually.

4. Review the **final** copy for appearance, credit, watermark placement, private details and processing history. Verify the version and Glaze output against your records. The tool prints a SHA-256 checksum to bind the approval to these exact bytes. Any later edits require another review and checksum.
5. Only after approval, copy that exact JPEG to `site/assets/artwork/` and complete its Markdown record. Use lowercase letters, digits, underscores or hyphens and the `.jpg` extension. Make the directory if needed.

## Record approval

Copy `site/_artwork/example.md` to a unique slug such as `site/_artwork/work-001.md`. Use its fields to record the ID, title, short description, artist, year, medium, dimensions, series, collection, tags, featured state and ownership. Write longer descriptive text after the front matter. The first image is used in galleries. List each JPEG once in its owning record.

```yaml
published: false
approved: false
copyright: "Rights holder"
glaze:
  confirmed: false
  version:
watermark:
  enabled: false
  text:
images:
  - image: /assets/artwork/work-001.jpg
    alt: "Replace with an accurate visual description"
    caption: "Optional detail or view"
    sha256: "Replace with the reviewed file checksum"
```

The example is intentionally inactive. The copyright string must match the embedded owner. Record any watermark and the Glaze version when known. Use `glaze.confirmed: true` only after human confirmation for every listed image. Set `approved: true` only after the final publication review. Set `published: true` to include that reviewed work. Use actual YAML booleans. Record-level processing and watermark settings apply to every image in that record.

Run the build and tests in [README](README.md). Inspect the rendered work page, gallery and alt text. JPEGs are ignored by default. When preparing a reviewed commit, stage **only** each approved filename explicitly, for example `git add -f -- site/assets/artwork/work-001.jpg`, along with its Markdown record. Review the staged file list before committing. To withdraw a work, unpublish the record, remove its JPEGs and update any direct references together. Existing downloads, caches and repository history may retain copies.

## Enforcement and limits

- The build plugin checks selected records for publication, approval, confirmed Glaze, ownership and image entries. It rejects unexpected static assets, missing or reused files, symlinks, incorrect checksums, oversized or invalid JPEGs, missing alt text, mismatched EXIF copyright and some extra metadata. The build checks declarations. It cannot recognize Glaze, visually verify a watermark, establish ownership or prove the source was safe. Treat code, HTML, CSS, SVGs and configuration as trusted changes requiring review.
- Glaze is a deterrent against some uses of visual style. Its effectiveness may change. Compression, edits or future models may affect protection. It cannot stop scraping, copying or training, and does not protect writing. A smaller file limits reproduction detail, yet remains copyable. Watermarks can be removed or cropped. Metadata can be stripped. Preserve the final files when deploying and turn off automatic image transformations.
- The draft policy describes permitted use. It cannot physically prevent copying. Text stays selectable, links work, images have alternatives and browser context menus remain available.
- `site/robots.txt` asks named crawlers to stay away while permitting ordinary indexing. Some bots have multiple purposes, and user agents can change or ignore directives. Review the list periodically against providers’ policies, including [OpenAI’s crawler documentation](https://platform.openai.com/docs/bots). Serve the file from the [host root](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt). See [Deployment](DEPLOYMENT.md) for project sites.
- A future custom domain can use a service such as Cloudflare to rate-limit scraping and filter bots before traffic reaches Pages. Keep credentials off the site. Test false positives, accessibility and alternate origin URLs. Such a service cannot control copies already obtained or access through a public repository.
