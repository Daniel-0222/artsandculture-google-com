### 描述

The search autocomplete dropdown does not appear when typing in the search input field, even though the backend API for suggestions exists.

### 复现步骤

1. Open any page on the site
2. Click the search icon (magnifying glass) in the top navigation bar
3. Start typing a query, e.g., "mon" or "star"
4. Observe the area below the search input

### 期望行为

As the user types (after 2+ characters), a dropdown should appear below the search input showing matching suggestions (artwork titles, artist names) that the user can click to navigate directly.

### 实际行为

No autocomplete dropdown appears at all. The user can only submit the search by pressing Enter or clicking the search button, with no suggestions shown while typing.

### 补充信息

- The backend API endpoint `/api/search-suggestions` exists and returns results
- The JavaScript code references an `.autocomplete-dropdown` element, but this element does not exist in the page HTML
- Reproducible in all browsers
