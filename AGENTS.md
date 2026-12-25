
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
- Include a mermaid flowchart whenever possible. When using a flow chart, maintain correspondence with mermaid flowchart by incorporating using outline indexing, such as roman numericals, numbers, and letters in the mermain chart.
- Use outline notation, when describing processes, making to-do lists, or guides. Use capital roman numerals, numbers, capital letters, lower case numerals, and lower case letters in that order.  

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

- Keep originals and working files outside the public Git repository.
- Use resized web copies and descriptive alt text on the site.
- Glaze, visible watermarks and embedded credits are optional
  for each image. No per-image sign-off is required.
- Never describe an image as Glaze-processed unless it was.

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

- Keep originals, private files and draft images off the site.
- Check site links, image dimensions and accessibility before deployment.
