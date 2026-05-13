### 描述

The homepage content sections ("Popular Artworks," "Explore by Artist," "Explore by Medium," "Virtual Collections") do not have "View all" links that let users navigate to the full listing of that content type.

### 复现步骤

1. Open the homepage
2. Look at the section headers for "Popular Artworks," "Explore by Artist," "Explore by Medium," and "Virtual Collections"

### 期望行为

Each section header should include a "View all" link (or similar) on the right side that navigates to the corresponding full listing page:
- "Popular Artworks" → `/explore`
- "Explore by Artist" → `/artists`
- "Explore by Medium" → `/category/medium`
- "Virtual Collections" → `/collections`

This is a standard pattern on the original Google Arts & Culture homepage, allowing users to easily browse more items in each category.

### 实际行为

Section headers display only the title text with no link to view the full listing. Users must use the navigation menu to find these pages.
