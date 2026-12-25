# Content management

## Pages and writing

All paths below are relative to the project root. Copy a file under `site/` or create `site/experiments.md` as follows.

```markdown
---
title: Experiments
permalink: /experiments/
description: Small tests with materials.
blocks:
  - type: link
    title: Journal
    link: /journal/
    columns: 6
---

Write the introduction in Markdown here.
```

Add `- {title: Experiments, link: /experiments/}` to `site/_data/navigation.yml` if it belongs in the main menu. The page layout renders Markdown before the blocks. Keep site paths free of the deployment prefix. In a Markdown page, use `[Journal]({{ '/journal/' | relative_url }})` for a local link.

Create `site/_posts/YYYY-MM-DD-title-slug.md` using an actual date and the following structure.

```markdown
---
title: A title for the entry
description: A short preview for the journal index.
published: false
---

Your entry goes here.
```

Change `published` to true once reviewed. Posts appear newest first in the journal and the homepage preview. Use a unique slug. Future posts require another build on or after their date. Remove or replace both sample entries and their `sample: true` labels before launch. Unpublished source may still be readable in Git. Keep confidential drafts elsewhere.

## Artwork and media

Run `python3 scripts/new_artwork.py work-001` from the project root with your chosen artwork ID. It [creates the photo folders](ARTWORK_PROTECTION.md#step-1-start-a-new-artwork) and a draft at `Images/work-001/work-001.md` under the `PHOTO_ROOT` configured in [constants.py](scripts/constants.py). Follow [Quick export](ARTWORK_PROTECTION.md#quick-export) and fill in the [gallery entry](ARTWORK_PROTECTION.md#a-website). When ready, copy the Markdown file into `site/_artwork/` and the finished website JPEG into `site/assets/artwork/` as `work-001.jpg`. Set `published: true` in the website copy. Keep draft JPEGs outside the repository.

Set `series` to `printmaking`, `drawing-painting`, or `sketchbook` to place a work in an existing section. The all-works gallery includes every published record. Use `collection_name` for the physical collection because Jekyll reserves `collection`. Add a new medium by duplicating a medium page, changing its URL and series filter, and adding a card to `site/_data/media.yml`.

To replace an illustration, update the image path and alt text in `site/_data/home.yml` or `media.yml`, and the relevant medium page. Use the same website JPEG path as the record. The placeholder label is attached to paths under `/assets/design/`. Link to the full artwork page to show the whole work. Card and carousel crops are presentational.

## Forms

`site/_data/forms.yml` maps form names to a title, endpoint, submit action label and list of fields. Reference a definition from a page with `{type: form, form: contact, columns: 7}`. Duplicate and rename the definition for another form. Give each field a unique `name`, a readable `label` and a `type` of `text`, `email`, `textarea`, `select`, `checkbox` or `radio`.

- Use `options` for radio groups and dropdowns. Quote Yes and No to keep them strings.
- Set `required: true` to require a choice or input. Use `maxlength` on text, email or textarea fields. A browser `pattern` can further constrain text and email inputs. Explain any formatting requirements in the label.
- Without an HTTPS endpoint, no form or submit button is rendered and the fieldset stays disabled. Only enter a provider’s public HTTPS POST URL after approval. Leave secret keys in the provider’s backend.
- Configure the provider’s field names, server validation, spam controls, delivery, retention, privacy notice, and success and failure pages. Remove unsupported fields such as the copy checkbox. Test invalid and valid messages in a private test environment before enabling live use. Native validation alone cannot prove delivery.

## Before release

Review every page, public name, contact channel and outward link. Replace the sample resources and About text, confirm the copyright policy, and remove the draft label after review. Set `enabled: false` in `site/_data/preview.yml` only when the site is ready. This switch only hides the sitewide preview notice. Individual placeholder labels remain visible.
