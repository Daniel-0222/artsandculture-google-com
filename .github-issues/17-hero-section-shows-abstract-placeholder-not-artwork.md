### 描述

The homepage hero section uses an SVG placeholder as the background image instead of showing a visually compelling artwork or featured content. This makes the hero look like abstract colored shapes rather than showcasing real art.

### 复现步骤

1. Open the homepage at `/`
2. Observe the hero section at the top of the page

### 期望行为

The hero section should display a high-quality artwork image (or at minimum a visually compelling placeholder that resembles actual art) with the artwork title and artist name overlaid. On the original Google Arts & Culture site, the hero features a large, beautiful artwork or curated exhibition image that draws users in.

### 实际行为

The hero section displays a procedurally generated SVG with random geometric shapes (circles, rectangles, triangles) in muted colors. While the title "Mona Lisa" and artist "Leonardo da Vinci" are overlaid, the background doesn't resemble the Mona Lisa or any real artwork at all.

### 补充信息

- All artwork images throughout the site use these abstract SVG placeholders, which is expected for a mock
- However, the hero section's impact is especially diminished because it's the first thing users see
- A more realistic stock image or art-themed placeholder would better simulate the original experience
