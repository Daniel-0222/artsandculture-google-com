### 描述

Browsing by medium category (e.g., "Oil Painting") shows "No artworks found in this category yet," even though there are many oil paintings in the collection.

### 复现步骤

1. Open the homepage
2. Open the hamburger menu and click "Categories" > "Mediums"
3. Click on "Oil Painting"
4. Observe the category detail page

### 期望行为

The "Oil Painting" category page should display all oil paintings in the collection (e.g., Mona Lisa, The Starry Night, Water Lilies, and many others that use "Oil on canvas" or "Oil on poplar panel" as their medium).

### 实际行为

The page shows "No artworks found in this category yet." despite the database containing dozens of oil paintings. The same issue affects most medium categories — for example, "Sculpture" won't match "Marble sculpture," and "Printmaking" won't match "Woodblock print" or "Woodcut."

### 补充信息

- This affects all medium categories, not just Oil Painting
- The category names (e.g., "Oil Painting") don't match the specific medium strings stored on artworks (e.g., "Oil on canvas"), so the filter returns zero results
- Reproducible every time
