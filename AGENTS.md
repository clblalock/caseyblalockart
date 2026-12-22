
# Personal Website Development Guidelines

## Purpose

Maintain a personal website for Casey Blalock,
showcasing artwork, creative experiments, personal
writing, and relevant resources.

## Design Principles

- Use a warm, understated, editorial aesthetic.
- Make artwork the primary visual focus.
- Use generous white space and readable typography.
- Ensure pages are responsive and accessible.
- Avoid unnecessary animations and dependencies.

## Technical Requirements

- Maintain compatibility with GitHub Pages.
- Use Jekyll as the static site generator.
- Store artwork metadata in YAML and Markdown.
- Store blog posts as Markdown files.
- Use reusable layouts and components.
- Update documentation when functionality changes.

## Content Requirements

- Maintain a friendly, thoughtful, personal voice.
- Do not invent biographical details.
- Do not present generated images as Casey's artwork.
- Clearly identify placeholder content.
- Never publish personal information without approval.

## Development Workflow

- Make substantial changes on a development branch.
- Test changes locally before merging.
- Preserve existing content.
- Do not publish without approval.
  
## Content Protection and Intellectual Property

### Artwork

- Never publish original, unprocessed artwork images.
- All artwork images must be processed using Glaze
  before publication.
- Store original artwork outside the public Git repository.
- Only approved, Glaze-processed images may be included
  in public website assets.
- Record artwork processing and approval in the artwork
  metadata.
- Never mark an image as Glaze-processed unless processing
  has actually been completed.

### Typography and Text

- Prefer locally installed system fonts where practical.
- Keep typography configurable through CSS variables.
- Preserve accessibility and screen reader compatibility.
- Do not introduce third-party font services without approval.

### Web Crawlers

- Maintain a robots.txt file restricting known AI
  training crawlers.
- Allow conventional search engine indexing unless
  otherwise specified.
- Include a copyright and permitted-use statement.

### Publication

- Validate artwork processing status before deployment.
- Never publish unprocessed originals, private files,
  or unpublished artwork without approval.