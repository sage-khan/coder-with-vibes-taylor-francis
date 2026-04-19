# Figure Template

All figures for "Coder with Vibes: Not a Vibe Coder" must follow these standards.

## Naming Convention

```
fig-X.Y-short-description.{png,svg,drawio}
```

- **X** = Chapter number (01-20)
- **Y** = Figure sequence within chapter (1, 2, 3...)
- **short-description** = Lowercase, hyphen-separated description

Examples:
- `fig-1.1-vibe-coding-spectrum.png`
- `fig-14.1-container-primitives.drawio`

## File Formats

| Format | Purpose |
|---|---|
| `.drawio` | Source file (editable in draw.io / diagrams.net) |
| `.png` | Export for manuscript inclusion (300 DPI minimum) |
| `.svg` | Vector format for scalable diagrams |

## Storage Rules

- Source `.drawio` files: `figures/shared/diagrams/`
- Exported `.png`/`.svg` files: `figures/chapter-XX/`
- Both source and export must be committed

## Export Settings

- **Resolution**: 300 DPI minimum for print
- **Background**: White (no transparency for print)
- **Border**: 10px padding
- **Max width**: 6 inches (for single-column layout)

## Style Guidelines

- Use consistent color palette across all figures
- Prefer simple shapes and clear labels
- Ensure all text is legible at print size (minimum 8pt)
- Include figure caption in the chapter markdown, not in the image
- Reference format in chapter text: `Figure X.Y: Description`

## Color Palette

| Use | Hex | Name |
|---|---|---|
| Primary | #0D1B2A | Dark Navy |
| Secondary | #1B263B | Navy |
| Accent | #778DA9 | Steel Blue |
| Text | #E0E1DD | Light Gray |
| Highlight | #415A77 | Slate Blue |
| Warning | #E63946 | Red (security alerts) |
| Success | #2A9D8F | Teal (best practices) |
