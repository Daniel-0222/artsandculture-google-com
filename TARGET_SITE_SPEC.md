# Target Site Specification: Google Arts & Culture

## 1. Site Overview

**URL:** https://artsandculture.google.com  
**Purpose:** Google Arts & Culture is a platform that brings the world's art, culture, and history online. It partners with museums, galleries, and cultural institutions globally to digitize and present artworks, artifacts, historical narratives, and immersive cultural experiences. The platform serves as both an educational resource and a virtual museum, enabling users to explore art collections, discover artists, browse by themes (mediums, movements, historical events), read curated stories, and interact with experimental features powered by machine learning.

**Primary Audience:** Art enthusiasts, students, educators, casual browsers, museum-goers, and researchers.

**Technology Stack (Observed):** Single-page application (SPA) built with web components and Polymer/Lit, served via Google infrastructure. Heavy use of lazy loading, intersection observers, and progressive image loading.

---

## 2. Navigation Structure

### 2.1 Top Navigation Bar

- **Logo / Home link:** "Google Arts & Culture" text logo on the left side. Clicking returns to the homepage.
- **Search icon:** Magnifying glass icon on the right side of the top bar. Opens a full-screen search overlay.
- **Hamburger menu icon:** Three horizontal lines on the left side. Opens the main navigation drawer.
- **User avatar / Sign-in:** Google account avatar or sign-in prompt on the far right.
- **Behavior:** The top nav bar is sticky/fixed at the top of the viewport. It has a white or transparent background that transitions to solid white on scroll. On mobile, it collapses to just the hamburger menu and search icon.

### 2.2 Hamburger Menu (Navigation Drawer)

The left-side navigation drawer slides in from the left and contains the following sections:

- **Home** - Returns to the main homepage
- **Explore** - Browse all content by category
- **Nearby** - Location-based discovery of nearby cultural sites
- **Collections** - Browse by partner institution / museum
- **Themes** - Curated thematic groupings
- **Artists** - Browse artists alphabetically or by popularity
- **Mediums** - Browse by artistic medium (oil on canvas, watercolor, sculpture, etc.)
- **Art Movements** - Browse by art movement (Impressionism, Baroque, Renaissance, etc.)
- **Historical Events** - Browse by historical event (World War I, French Revolution, etc.)
- **Historical Figures** - Browse notable historical people
- **Places** - Browse by geographic location
- **Play** - Interactive games and experiments (Art Selfie, Color Palette, etc.)
- **Favorites** - User's saved/liked artworks (requires sign-in)
- **Settings** - Language and preferences

### 2.3 Footer

- Standard Google footer with links to: About, Privacy, Terms, Help, Feedback
- Partner institution acknowledgments
- Language selector

---

## 3. Homepage Layout

### 3.1 Hero Section

- **Large featured content card** spanning nearly the full viewport width.
- Typically showcases a rotating featured story, exhibition, or cultural event.
- High-resolution background image with overlaid text (title + subtitle).
- Call-to-action button (e.g., "Explore now", "Start exploring").
- May auto-rotate between multiple featured items or display a single curated piece.

### 3.2 Category Quick-Access Cards

- A horizontal row of circular or rounded-rectangle icon cards below the hero.
- Categories include: Art Selfie, Art Projector, Color Palette, Art Transfer, Pocket Gallery.
- Each card has an icon/illustration and a short label.
- Tapping a card navigates to that feature or interactive tool.

### 3.3 Scrollable Content Carousels

The homepage body consists of multiple horizontally scrollable carousels, each representing a content section:

1. **"Recommended for you"** - Personalized content based on browsing history (when signed in).
2. **"Explore by artist"** - Cards showing artist portraits with name labels.
3. **"Explore by medium"** - Cards for different artistic mediums.
4. **"Nearby"** - Museums and cultural sites near the user's location.
5. **"Collections"** - Featured museum and gallery partner cards.
6. **"Stories"** - Featured editorial stories and articles.
7. **"Art Movements"** - Cards for art movements with representative images.
8. **"Historical Events"** - Cards linking to event-based browsing.
9. **"Explore by color"** - Color swatches that filter artworks by dominant color.
10. **"Street View"** - Virtual tours of museum interiors.

Each carousel has:
- A section title/header with a "View all" link
- Left/right navigation arrows (on desktop)
- Touch/swipe scrolling (on mobile)
- 4-6 visible cards at a time on desktop, 1-2 on mobile

### 3.4 Bottom Sections

- **"Wonders of the world"** - Street View tours of famous landmarks.
- **"Play with art"** - Interactive experiments and tools.
- **"Cultural trends"** - Google Trends data related to art and culture.

---

## 4. Key Pages

### 4.1 Explore Page (`/explore`)

- Grid-based browsing interface for all content types.
- Filter tabs at the top: All, Collections, Artists, Mediums, Art Movements, Historical Events, Historical Figures, Places.
- Each tab shows a paginated grid of cards.
- Cards display: thumbnail image, title, subtitle/description snippet.
- Supports alphabetical sorting, popularity sorting, and search filtering.
- Infinite scroll or "Load more" button for pagination.

### 4.2 Collections Page (`/partner`)

- Lists all partner museums, galleries, and cultural institutions.
- Each collection card shows: institution logo/image, institution name, location, number of artworks.
- Clicking a collection card navigates to that institution's dedicated page.
- Filter/search within collections by name or location.
- Sort by: name (A-Z), number of items, location.

**Individual Collection Page** (`/partner/<institution-slug>`):
- Hero banner with institution image
- Institution name, location, and description
- "About" section with detailed information
- Grid of artworks belonging to this collection
- Carousel of related stories
- Link to virtual tour (if available)

### 4.3 Artists Page (`/category/artist`)

- Alphabetical or grid listing of artists.
- Each artist card shows: portrait (if available), artist name, birth/death years, nationality.
- Filter by time period, nationality, or art movement.
- Search within artists.

**Individual Artist Page** (`/entity/<artist-slug>`):
- Artist portrait or representative artwork as hero image
- Artist name, nationality, birth year - death year
- Biographical text
- "Artworks" grid showing all artworks by this artist
- "Related artists" carousel
- Timeline of the artist's life and works
- Associated art movements

### 4.4 Mediums Page (`/category/medium`)

- Grid of cards representing different artistic mediums.
- Each card shows: representative image, medium name (e.g., "Oil on canvas", "Watercolor", "Sculpture", "Photography"), artwork count.
- Clicking navigates to a filtered grid of artworks in that medium.

### 4.5 Art Movements Page (`/category/art-movement`)

- Grid of cards for art movements.
- Each card shows: representative artwork, movement name (e.g., "Impressionism", "Cubism", "Surrealism", "Pop Art"), date range, artwork count.
- Clicking navigates to a movement detail page with description, key artists, representative artworks, and timeline.

### 4.6 Historical Events Page (`/category/historical-event`)

- Grid of cards for historical events.
- Each card: representative image, event name, date/period.
- Detail page includes: event description, related artworks, key figures, timeline.

### 4.7 Historical Figures Page (`/category/historical-figure`)

- Grid of cards for notable historical people.
- Each card: portrait, name, life dates, brief description.
- Detail page includes: biography, related artworks (portraits, depictions), associated events.

### 4.8 Places Page (`/category/place`)

- Map-based and grid-based view of cultural locations.
- Each card: image of location, place name, country, number of related artworks.
- Detail page includes: description, map, related artworks, nearby institutions.

---

## 5. Search Functionality

### 5.1 Search Overlay

- Triggered by clicking the search icon in the top nav.
- Opens a full-screen or near-full-screen overlay with a prominent text input.
- Search input has auto-complete/suggestions as the user types.
- Suggested categories appear below the search box (e.g., "Artists", "Artworks", "Stories").

### 5.2 Search Results Page

- Results grouped by type: Artworks, Artists, Collections, Stories, Movements, etc.
- Each result type has its own section with a "View all" link.
- Artwork results show: thumbnail, title, artist, museum/collection.
- Artist results show: portrait, name, dates.
- Collection results show: institution image, name, location.
- Full-text search across: artwork titles, artist names, story titles/content, museum names, movement names, event names.

### 5.3 Filters

- After initial search, users can filter results by:
  - Type (artwork, artist, collection, story)
  - Time period
  - Location/country
  - Medium
  - Color (dominant color palette)

---

## 6. Artwork Detail Page (`/asset/<artwork-slug>`)

### 6.1 Main Image

- High-resolution zoomable artwork image occupying the majority of the viewport.
- Zoom controls: scroll-to-zoom, pinch-to-zoom on mobile, dedicated zoom buttons.
- Some artworks support "gigapixel" ultra-high-resolution viewing.
- Full-screen viewing mode available.
- Image lazy-loads with a blurred placeholder.

### 6.2 Metadata Panel

Located below or beside the image (depending on viewport):

- **Title** of the artwork (large, bold text)
- **Artist name** (linked to artist page)
- **Date/Year** of creation
- **Medium** (e.g., "Oil on canvas") - linked to medium category
- **Dimensions** (e.g., "73.7 x 92.1 cm")
- **Collection/Museum** name (linked to collection page)
- **Location** of the physical artwork
- **Description/Provenance** - detailed text about the artwork
- **Art movement(s)** - linked tags
- **Rights/Credits** information

### 6.3 Interactive Elements

- **Favorite/Like button** (heart icon) - saves to user's favorites
- **Share button** - share via social media, copy link
- **Download button** (where available, per licensing)
- **View in Street View** - navigate to the artwork's location in the museum
- **"Discover this artwork"** - AI-generated details and points of interest

### 6.4 Related Content

- **"Related artworks"** carousel - visually or thematically similar works
- **"More from this artist"** carousel
- **"More from this collection"** carousel
- **Related stories** that feature this artwork

---

## 7. Stories / Articles Section (`/story`)

### 7.1 Story Listing

- Grid of story cards, each with: featured image, title, subtitle, partner institution logo, read time estimate.
- Stories can be filtered by topic, institution, or type.

### 7.2 Story Detail Page

- Immersive, full-screen scrolling narrative format.
- Rich media: inline artwork images, videos, audio clips, maps.
- Parallax scrolling effects for images.
- "Scroll to explore" interaction pattern.
- Some stories include:
  - **Virtual tours** with 360-degree Street View imagery
  - **Before/after sliders** comparing artwork states
  - **Interactive timelines**
  - **Embedded quizzes**

---

## 8. Interactive Features / Experiments (`/camera`, `/color`, etc.)

### 8.1 Art Selfie

- Uses device camera to take a selfie.
- ML-powered matching to find artworks that resemble the user.
- Displays matching artworks with similarity percentage.

### 8.2 Color Palette

- Users select colors or upload an image.
- Returns artworks that match the selected color palette.
- Visual color-based browsing of the art collection.

### 8.3 Art Transfer

- Applies the style of famous artworks to user photos.
- Neural style transfer powered by ML models.
- Users can choose from multiple artwork styles.

### 8.4 Art Projector

- AR feature to project artworks onto real-world surfaces.
- Uses device camera and AR capabilities.
- Shows artwork at real-world scale.

### 8.5 Pocket Gallery

- Virtual 3D gallery experience.
- Navigate a virtual museum room containing curated artworks.
- Immersive VR-compatible viewing.

---

## 9. UI Patterns and Design System

### 9.1 Design Language

- **Material Design-inspired** with Google's design philosophy.
- Clean, minimalist aesthetic that lets the art take center stage.
- Generous whitespace and padding.
- Smooth transitions and animations (fade-in, slide-in).
- Micro-interactions on hover (slight elevation, shadow changes).

### 9.2 Card-Based Layouts

Cards are the primary content container throughout the site:

- **Standard card:** Rectangular image + text below (title, subtitle).
- **Wide card:** Landscape orientation, used in hero sections.
- **Circular card:** Used for category quick-access (e.g., interactive tools).
- **Overlay card:** Text overlaid on a darkened image.
- Card dimensions vary: square (1:1), landscape (16:9), portrait (3:4).
- Cards have subtle rounded corners (4-8px border-radius).
- Hover state: slight elevation increase (box-shadow deepens).

### 9.3 Grid System

- Responsive grid using CSS Grid or Flexbox.
- Desktop: typically 3-4 columns for artwork grids, 5-6 for carousels.
- Tablet: 2-3 columns.
- Mobile: 1-2 columns.
- Consistent gutter spacing (16px on mobile, 24px on desktop).

### 9.4 Infinite Scroll / Lazy Loading

- Content loads progressively as the user scrolls down.
- Placeholder skeletons (gray rectangles) appear while content loads.
- Images use progressive loading: blurred low-res placeholder then sharp full image.
- "Load more" button as a fallback or alternative to infinite scroll on some pages.

### 9.5 Typography

- **Primary font:** Google Sans (or Product Sans fallback to Roboto).
- **Headings:** Bold, large size (24-48px).
- **Body text:** Regular weight, 14-16px.
- **Captions/Labels:** Light weight, 12-14px, often in gray.
- Line height: 1.4-1.6 for readability.

### 9.6 Iconography

- Material Design icons throughout.
- Common icons: search (magnifying glass), menu (hamburger), favorite (heart), share, close (X), back arrow, zoom in/out.
- Icons are typically 24px, using outlined style.

---

## 10. Color Scheme

### 10.1 Base Colors

| Role               | Value       | Description                              |
|---------------------|-------------|------------------------------------------|
| Background          | `#FFFFFF`   | White - primary page background          |
| Surface             | `#F5F5F5`   | Light gray - card backgrounds, sections  |
| Primary Text        | `#202124`   | Near-black - headings and body text      |
| Secondary Text      | `#5F6368`   | Medium gray - subtitles, captions        |
| Accent / Links      | `#1A73E8`   | Google Blue - interactive elements       |
| Dividers            | `#DADCE0`   | Light gray - borders and separators      |

### 10.2 Accent Colors (Material Design Palette)

- **Yellow:** `#FBBC04` - Used for highlights and featured badges.
- **Green:** `#34A853` - Success states, some category labels.
- **Red:** `#EA4335` - Favorite heart icon (when active), alerts.
- **Blue:** `#4285F4` - Primary action buttons, links.

### 10.3 Dark Mode

- The site does not have a full dark mode but uses dark overlays for:
  - Image viewing (dark background behind zoomed artwork)
  - Story immersive mode
  - Navigation drawer overlay

### 10.4 Imagery

- Artwork imagery is the dominant visual element; the UI stays neutral to not compete.
- Card images use `object-fit: cover` to fill card dimensions.
- Placeholder colors are derived from the dominant color of the image being loaded.

---

## 11. Responsive Behavior

### 11.1 Breakpoints

| Breakpoint     | Width          | Layout Changes                                   |
|----------------|----------------|--------------------------------------------------|
| Mobile         | < 600px        | Single column, stacked cards, hamburger menu     |
| Tablet         | 600px - 1024px | 2-3 columns, side nav on larger tablets          |
| Desktop        | 1024px - 1440px| 3-4 columns, full nav, carousels with arrows     |
| Large Desktop  | > 1440px       | Max-width container, centered content            |

### 11.2 Key Responsive Behaviors

- Navigation collapses to hamburger menu on mobile.
- Hero section reduces in height on mobile.
- Carousels become touch-swipeable on mobile; arrow buttons appear on desktop.
- Artwork detail page stacks image above metadata on mobile; side-by-side on desktop.
- Search overlay becomes full-screen on all sizes.
- Grid columns reduce at narrower viewports.
- Font sizes scale down slightly on mobile.

---

## 12. URL Structure

| Page Type            | URL Pattern                                    |
|----------------------|------------------------------------------------|
| Homepage             | `/`                                            |
| Explore              | `/explore`                                     |
| Collections          | `/partner`                                     |
| Collection Detail    | `/partner/<institution-slug>`                  |
| Artists Category     | `/category/artist`                             |
| Artist Detail        | `/entity/<artist-slug>`                        |
| Mediums Category     | `/category/medium`                             |
| Art Movements        | `/category/art-movement`                       |
| Historical Events    | `/category/historical-event`                   |
| Historical Figures   | `/category/historical-figure`                  |
| Places               | `/category/place`                              |
| Artwork Detail       | `/asset/<artwork-slug>`                        |
| Stories Listing      | `/story`                                       |
| Story Detail         | `/story/<story-slug>`                          |
| Search Results       | `/search/<query>`                              |
| Art Selfie           | `/camera/selfie`                               |
| Color Palette        | `/color`                                       |
| Favorites            | `/favorite`                                    |

---

## 13. Performance and Loading Patterns

- **Initial load:** Skeleton placeholders for all cards and images.
- **Image loading:** Low-quality image placeholder (LQIP) with blur-up transition.
- **Code splitting:** Routes are lazily loaded; only the current page's code is fetched.
- **Caching:** Aggressive service worker caching for static assets and previously viewed content.
- **Prefetching:** Links visible in the viewport are prefetched for instant navigation.
- **Scroll performance:** Virtual scrolling for long lists to maintain 60fps.
