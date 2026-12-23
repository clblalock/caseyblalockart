# Layout configuration

`site/index.md` selects `components: home`. Edit `site/_data/home.yml` to change the homepage. For another page use `components: your_file` for `site/_data/your_file.yml`, or an inline `blocks:` list. When both exist the named grid appears first.

```yaml
- type: link
  title: Read the journal
  description: Experiments and notes.
  link: /journal/
  columns: 6
  rows: 2
  order: 15
  visible: true
  style: sage
```

Set a lower integer `order` to move a block earlier. Give all blocks distinct orders when rearranging. Column spans range from 1 to 12 and default to 12. Rows default to 1. A row spans content-sized tracks, so its height depends on neighboring blocks. Keep spans in a row within 12 to avoid wrapping. Below the mobile breakpoint each visible block occupies one full row. Remove a block or set `visible: false` to hide it. Hiding a link does not unpublish its destination.

For example, to widen the opening text and narrow the carousel, change their column spans from 5 and 7 to 6 and 6. To move the journal above the media cards, change its order from 50 to 25.

| Type | Fields and behavior |
| --- | --- |
| `image` | Local `image`, meaningful `alt`, `title`, optional `description` and `link` |
| `text` | `title`, optional italic `emphasis`, `description`, optional `link` and `action` |
| `link` | `title`, optional `description`, internal path or full HTTPS `link` |
| `heading` | Section `title`, optional `action` and `link` |
| `gallery` | Optional `title`, `series` filter, `featured: true` filter and empty-state design `image` |
| `posts` | Optional `title`, `limit`, `action` and `link`. Omit limit for the journal archive. |
| `markdown` | Optional `title` and Markdown `body`. Use relative links in the body. |
| `html` | Raw trusted `body` markup. Use reviewed local content only. |
| `form` | `form` key in `site/_data/forms.yml` |
| `carousel` | Accessible `title` and a nonempty `slides` list of local `image`, `alt`, `title` and optional `link` |
| `group` | `source` names another data file for a nested grid. Avoid circular references. |

Use `style` for a CSS class, such as `sage`, `clay`, or the opening text’s `introduction`. Use [web-sized copies](ARTWORK_PROTECTION.md#quick-export) for artwork. Keep originals and drafts outside the repository.

## Create a component

1. Add `site/_includes/components/quote.html` with `<blockquote>{{ include.item.description | escape }}</blockquote>`.
2. Add a CSS rule for `.block.quote` in `site/assets/site.css`.
3. Add `- {type: quote, description: "Sample quotation", order: 60}` to the homepage data.
4. Build and run the audit. Check narrow and wide screens, focus order and headings.

The grid uses the type as the include name. A misspelling fails the build. Use only trusted configuration and escape text in custom includes.
