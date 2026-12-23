# Architecture

## Rendering

`_config.yml` is at the repository root and sets Jekyll’s source to `site/`. Keep commands at the repository root. This separates documentation, developer tools and dependency files from the site. Only the generated `_site/` directory is eligible for Pages.

1. Jekyll reads pages, dated `_posts`, the `_artwork` collection, and `_data` YAML. Default layouts are assigned by content type.
2. `site/_plugins/protection.rb` passes Jekyll’s selected documents and static files to `scripts/artwork.py` via standard input. A failed check stops the build. The plugin is why deployment uses a custom Actions build.
3. Liquid composes `_layouts/default.html` with `home`, `page`, `post` or `artwork`. The grid selects includes from `_includes/components` by type. Jekyll’s Markdown converter handles prose. Use trusted author input only.
4. CSS layouts and native HTML do most of the work. `site/assets/site.js` enhances the compact navigation and manual slide controls. Without JavaScript navigation remains visible and each carousel has its first image and link. No timers, trackers, hosted fonts or form scripts are included.
5. The deployment workflow runs integration tests, builds, and audits the rendered site. The audit does not contact other hosts. Review external links separately.

## Theme

Edit `:root` in `site/assets/site.css`. Palette variables are `--ivory`, `--pale-sage`, `--sage`, `--fern`, `--clay`, and `--forest`. The semantic colors `--paper`, `--ink`, `--muted`, and `--rule` control the page. Change `--display`, `--body`, `--mono`, `--title`, and `--heading` for typography. The decorative SVG files have their own print colors. Adjust them independently when changing the design.

Desktop and tablet use twelve flexible tracks. At 760px and below the grid stacks in reading order. At narrow phone sizes the carousel count moves above the caption. Check keyboard focus, zoom, small screens and contrast after changing colors or fonts. Keep labels and alt text available to assistive technology.

## Extending the site

Add a component include and CSS as described in [Layout configuration](LAYOUT_CONFIGURATION.md). Use Jekyll’s `relative_url` for local paths. The shared URL include preserves fully qualified external links. Names of custom static assets must be reviewed in the allowlist in `scripts/artwork.py`. A new file type may also require a change to `scripts/audit.py`. Gallery images need a web-sized JPEG and descriptive alt text. Glaze and credits are optional.

The Ruby lockfile records the Jekyll build. Python runs the image checks, tests, preparation utility and output audit. Pillow is used for local image processing and inspection. PyYAML reads configuration for the tools. No Python or Ruby runtime is needed by the published pages.
