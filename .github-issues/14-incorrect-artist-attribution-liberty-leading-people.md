### 描述

The artwork "Liberty Leading the People" is attributed to Edgar Degas (artist_id 17), but it was actually painted by Eugène Delacroix. This is a factual error in the artwork data.

### 复现步骤

1. Navigate to `/artwork/45` or search for "Liberty"
2. Observe the artist attribution

### 期望行为

"Liberty Leading the People" (1830) should be attributed to Eugène Delacroix (1798-1863), the French Romantic painter who created this iconic work commemorating the July Revolution of 1830.

### 实际行为

The artwork is attributed to Edgar Degas, who is primarily known as an Impressionist painter of ballet scenes and was born in 1834 — four years after this painting was created in 1830.

### 补充信息

- Eugène Delacroix does not exist as an artist in the database, so a new artist entry would need to be added
- The birth/death dates make the attribution clearly impossible (Degas was born after the painting was created)
