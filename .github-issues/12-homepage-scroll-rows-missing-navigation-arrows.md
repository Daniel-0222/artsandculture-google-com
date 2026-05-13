### 描述

The homepage horizontal scroll rows ("Popular Artworks," "Explore by Artist," etc.) do not have left/right navigation arrow buttons for scrolling on desktop. Users can only scroll these rows by using a trackpad, mouse wheel, or dragging the scrollbar.

### 复现步骤

1. Open the homepage on a desktop browser
2. Look at the "Popular Artworks" row or "Explore by Artist" row
3. Try to find navigation arrows to scroll left or right through the items

### 期望行为

On the original Google Arts & Culture site, hovering over a carousel/scroll row reveals left and right arrow buttons (circular buttons) at the edges of the row. Clicking these arrows smoothly scrolls the content in that direction. This is a standard pattern for horizontal carousels on desktop.

### 实际行为

No arrow buttons appear when hovering over the scroll rows. The only way to navigate horizontally is by using the small scrollbar at the bottom of the row, which is difficult to use precisely, or via trackpad/touch gestures.

### 补充信息

- The CSS for `.scroll-arrow` buttons exists in the stylesheet
- The JavaScript `initScrollArrows()` function exists but only looks for elements inside `.scroll-container` — the homepage scroll rows are not wrapped in a `.scroll-container` element
- This primarily affects desktop users who don't have touch/swipe capability
