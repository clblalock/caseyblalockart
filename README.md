
#TODO: Add a photo of matting.
#TODO: Add content about a newsletter
#TODO: Add content about how the mats will be installed.

# Casey Blalock

A Jekyll website for artwork, studio experiments, personal writing and links. The homepage is a twelve-column grid configured in YAML. The site uses local system fonts and no client-side libraries.

This is a local preview. The decorative SVGs are labeled design placeholders. The text and policy are provisional, both journal entries are samples, the contact form is disabled, and there are **zero artwork photos** in the starter site. Keep all originals and private drafts outside the repository.

## Local preview

Use Ruby 3.3 or newer with Bundler 4, and Python 3.10 or newer with venv. On macOS, check `ruby -v` first. If it shows the legacy system Ruby, install a separate modern Ruby and put its bin directory first on PATH. Run these commands from the project root.

```sh
gem install bundler
bundle config set --local path vendor/bundle
bundle install
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
bundle exec jekyll serve
```

Open [the local site](http://127.0.0.1:4000/caseyblalockart/). Stop with Ctrl+C. Reactivate the virtual environment when returning. Restart Jekyll after editing `_config.yml` or the plugin. For a root preview, use `bundle exec jekyll serve --baseurl ""` and open the server root.

## Verify

```sh
python3 scripts/test.py
JEKYLL_ENV=production bundle exec jekyll build
python3 scripts/audit.py
```

The tests build temporary copies, including sample gallery entries and synthetic pixels. The production command rebuilds `_site/` from the actual source. The audit checks local references, IDs, image attributes, page headings and output paths. Check layout, keyboard navigation and external destinations manually. Never deploy the test copies.

## Editing guide

- [Architecture](ARCHITECTURE.md) explains the rendering path, theme and dependencies.
- [Content management](CONTENT_MANAGEMENT.md) covers Markdown, new pages, posts, navigation and forms.
- [Layout configuration](LAYOUT_CONFIGURATION.md) covers the homepage and component options.
- [Artwork protection](ARTWORK_PROTECTION.md) covers JPEG export for the website, Etsy, Big Cartel and Shopify, optional Glaze, and the [one-page checklist](PHOTO_CHECKLIST.pdf).
- [Deployment](DEPLOYMENT.md) covers the GitHub Pages workflow and root crawler file.

Follow [AGENTS.md](AGENTS.md). Do not merge or publish without explicit approval.
