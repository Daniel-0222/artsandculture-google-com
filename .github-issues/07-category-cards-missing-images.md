### 描述

The category browsing cards (Mediums, Movements, Events, Figures, Places) display only text on a plain background, without any representative artwork image. The original site shows a visually rich image for each category card.

### 复现步骤

1. Navigate to any category listing page, e.g., click the hamburger menu > Categories > Mediums
2. Observe the category cards displayed

### 期望行为

Each category card should display a representative artwork image along with the category name and description, similar to the original Google Arts & Culture site where category cards are visually rich with artwork thumbnails.

### 实际行为

Category cards are plain text-only cards with a light gray background. They show the category name and description but have no visual imagery, making the browsing experience much less engaging compared to the original site.

### 补充信息

- Affects all category listing pages: `/category/medium`, `/category/movement`, `/category/event`, `/category/figure`, `/category/place`
- The database has `image_url` for categories that points to placeholder SVGs, but these images are not used on the category listing page
