### 描述

Clicking the "Add to favorites" button on the artwork detail page causes the page to scroll back to the top, losing the user's scroll position.

### 复现步骤

1. Navigate to any artwork detail page (e.g., `/artwork/2` — The Starry Night)
2. Scroll down to see the "Add to favorites" button below the description and collection info
3. Click the "Add to favorites" button

### 期望行为

Clicking the button should toggle the favorite status without changing the user's scroll position. The page should remain exactly where it was.

### 实际行为

After clicking the favorite button, the page immediately scrolls back to the top of the page, requiring the user to scroll all the way back down to see the result of their action.

### 补充信息

- This happens every time the favorite button is clicked
- Likely caused by the default anchor/button click behavior not being properly prevented
