### 描述

The artwork detail page does not show the art movement associated with the artwork, even though this information is stored in the database and is an important piece of metadata on the original site.

### 复现步骤

1. Navigate to any artwork detail page, e.g., `/artwork/2` (The Starry Night)
2. Review the metadata section showing Year, Medium, Dimensions, Collection

### 期望行为

The metadata section should include the art movement (e.g., "Post-Impressionism" for The Starry Night), ideally as a clickable link that navigates to the movement's category page. On the original Google Arts & Culture site, movement tags are displayed and linked.

### 实际行为

The movement is not displayed anywhere on the artwork detail page. Only Year, Medium, Dimensions, and Collection are shown.

### 补充信息

- The movement data exists in the database for all artworks (e.g., "Post-Impressionism," "Renaissance," "Cubism")
- Adding this information would improve the artwork detail page and provide useful navigation to related works by movement
