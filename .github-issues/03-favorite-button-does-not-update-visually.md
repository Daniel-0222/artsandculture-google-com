### 描述

Clicking the "Add to favorites" button on the artwork detail page does not visually update the button to show the favorited state. The heart icon and button text remain unchanged.

### 复现步骤

1. Navigate to any artwork detail page (e.g., `/artwork/2` — The Starry Night)
2. Scroll down to the "Add to favorites" button
3. Click the button

### 期望行为

After clicking, the heart icon should change from an outline (♡) to a filled heart (♥), and the button text should change to "Remove from favorites" or similar, providing clear visual feedback that the artwork has been favorited.

### 实际行为

The button is clicked but the heart icon and text do not change. There is no visual feedback indicating whether the favorite was toggled successfully. The page also scrolls back to the top after clicking (see separate issue).

### 补充信息

- The API call to toggle the favorite may still work on the backend, but the UI doesn't reflect the change
- Reproducible every time on every artwork detail page
