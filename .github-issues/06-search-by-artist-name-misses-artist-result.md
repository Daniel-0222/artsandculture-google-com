### 描述

Searching for an artist by name (e.g., "monet") only returns artworks that match the query in their title or description, but does not return the artist as a result, even though the artist exists in the database.

### 复现步骤

1. Click the search icon in the top navigation
2. Type "monet" and press Enter
3. Observe the search results page

### 期望行为

The search results should show:
- An "Artists" section with "Claude Monet" as a result
- An "Artworks" section with Monet's artworks

On the original Google Arts & Culture site, searching for an artist name shows the artist prominently in the results.

### 实际行为

Only the "Artworks (4)" section appears with Monet's paintings. There is no "Artists" section showing Claude Monet himself, even though the search backend does query artists. The artist match fails because the search looks for "monet" in the artist name field, but "Claude Monet" should match — the issue is that artist results don't appear when only artworks match via the description field.

### 补充信息

- Searching for exact full names like "Claude Monet" does return the artist
- But partial/last-name searches like "monet" don't surface the artist section because the artwork results dominate and the artist section may not render if results exist but are filtered differently
- Same issue affects other artists — searching "van gogh" should prominently show Vincent van Gogh
