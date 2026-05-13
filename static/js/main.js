/* ============================================
   Google Arts & Culture - Main JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', function () {

    // ============================================
    // Search Toggle
    // ============================================
    const searchToggle = document.querySelector('.search-toggle');
    const searchForm = document.querySelector('.search-form');
    const searchInput = searchForm ? searchForm.querySelector('input[name="q"]') : null;
    const searchClose = document.querySelector('.search-close');

    if (searchToggle && searchForm) {
        searchToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            searchForm.classList.toggle('active');
            if (searchForm.classList.contains('active') && searchInput) {
                searchInput.focus();
            }
        });

        if (searchClose) {
            searchClose.addEventListener('click', function () {
                searchForm.classList.remove('active');
                closeAutocomplete();
            });
        }

        // Close search on click outside
        document.addEventListener('click', function (e) {
            if (!searchForm.contains(e.target) && !searchToggle.contains(e.target)) {
                searchForm.classList.remove('active');
                closeAutocomplete();
            }
        });

        // Close search on ESC
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape') {
                searchForm.classList.remove('active');
                closeAutocomplete();
                if (searchInput) searchInput.blur();
            }
        });
    }

    // ============================================
    // Search Autocomplete
    // ============================================
    const autocompleteDropdown = document.querySelector('.autocomplete-dropdown');
    let debounceTimer = null;
    let highlightedIndex = -1;
    let suggestions = [];

    if (searchInput) {
        searchInput.addEventListener('input', function () {
            const query = this.value.trim();

            if (debounceTimer) clearTimeout(debounceTimer);

            if (query.length < 2) {
                closeAutocomplete();
                return;
            }

            debounceTimer = setTimeout(function () {
                fetchSuggestions(query);
            }, 300);
        });

        searchInput.addEventListener('keydown', function (e) {
            if (!autocompleteDropdown || !autocompleteDropdown.classList.contains('active')) {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    navigateToSearch(searchInput.value.trim());
                }
                return;
            }

            const items = autocompleteDropdown.querySelectorAll('.autocomplete-item');

            if (e.key === 'ArrowDown') {
                e.preventDefault();
                highlightedIndex = Math.min(highlightedIndex + 1, items.length - 1);
                updateHighlight(items);
            } else if (e.key === 'ArrowUp') {
                e.preventDefault();
                highlightedIndex = Math.max(highlightedIndex - 1, -1);
                updateHighlight(items);
            } else if (e.key === 'Enter') {
                e.preventDefault();
                if (highlightedIndex >= 0 && items[highlightedIndex]) {
                    items[highlightedIndex].click();
                } else {
                    navigateToSearch(searchInput.value.trim());
                }
            }
        });
    }

    function fetchSuggestions(query) {
        fetch('/api/search-suggestions?q=' + encodeURIComponent(query))
            .then(function (response) {
                return response.json();
            })
            .then(function (data) {
                suggestions = data.suggestions || data || [];
                renderAutocomplete(suggestions, query);
            })
            .catch(function () {
                closeAutocomplete();
            });
    }

    function renderAutocomplete(items, query) {
        if (!autocompleteDropdown) return;

        if (!items || items.length === 0) {
            closeAutocomplete();
            return;
        }

        highlightedIndex = -1;
        var html = '';
        items.forEach(function (item) {
            var text = typeof item === 'string' ? item : item.title || item.name || '';
            var url = typeof item === 'object' && item.url ? item.url : '/search?q=' + encodeURIComponent(text);
            // Highlight matching text
            var highlighted = text.replace(
                new RegExp('(' + escapeRegExp(query) + ')', 'gi'),
                '<span class="match">$1</span>'
            );
            html += '<div class="autocomplete-item" data-url="' + url + '">' + highlighted + '</div>';
        });

        autocompleteDropdown.innerHTML = html;
        autocompleteDropdown.classList.add('active');

        // Bind click on items
        autocompleteDropdown.querySelectorAll('.autocomplete-item').forEach(function (item) {
            item.addEventListener('click', function () {
                var url = this.getAttribute('data-url');
                if (url) {
                    window.location.href = url;
                }
            });
        });
    }

    function updateHighlight(items) {
        items.forEach(function (item, index) {
            if (index === highlightedIndex) {
                item.classList.add('highlighted');
            } else {
                item.classList.remove('highlighted');
            }
        });
    }

    function closeAutocomplete() {
        if (autocompleteDropdown) {
            autocompleteDropdown.classList.remove('active');
            autocompleteDropdown.innerHTML = '';
        }
        highlightedIndex = -1;
    }

    function navigateToSearch(query) {
        if (query) {
            window.location.href = '/search?q=' + encodeURIComponent(query);
        }
    }

    function escapeRegExp(string) {
        return string.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    }

    // ============================================
    // Hamburger Menu
    // ============================================
    const menuToggle = document.querySelector('.menu-toggle');
    const sideMenu = document.querySelector('.slide-menu') || document.querySelector('.side-menu');
    const menuOverlay = document.querySelector('.slide-menu-overlay') || document.querySelector('.menu-overlay');
    const menuCloseBtn = document.querySelector('.slide-menu-close');

    if (menuToggle && sideMenu) {
        menuToggle.addEventListener('click', function (e) {
            e.stopPropagation();
            toggleMenu();
        });

        if (menuOverlay) {
            menuOverlay.addEventListener('click', function () {
                closeMenu();
            });
        }

        if (menuCloseBtn) {
            menuCloseBtn.addEventListener('click', function () {
                closeMenu();
            });
        }
    }

    function toggleMenu() {
        if (!sideMenu) return;
        var isOpen = sideMenu.classList.contains('open');
        if (isOpen) {
            closeMenu();
        } else {
            openMenu();
        }
    }

    function openMenu() {
        if (!sideMenu) return;
        sideMenu.classList.add('open');
        if (menuOverlay) menuOverlay.classList.add('active');
        document.body.style.overflow = 'hidden';
    }

    function closeMenu() {
        if (!sideMenu) return;
        sideMenu.classList.remove('open');
        if (menuOverlay) menuOverlay.classList.remove('active');
        document.body.style.overflow = '';
    }

    // ============================================
    // Favorite Toggle
    // ============================================
    const favoriteBtns = document.querySelectorAll('.favorite-btn');

    favoriteBtns.forEach(function (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            e.stopPropagation();

            var artworkId = this.getAttribute('data-artwork-id');
            if (!artworkId) return;

            var button = this;
            button.disabled = true;

            fetch('/api/favorite/' + artworkId, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                }
            })
                .then(function (response) {
                    return response.json();
                })
                .then(function (data) {
                    if (data.favorited) {
                        button.classList.add('favorited');
                        var heartEl = button.querySelector('.heart');
                        if (heartEl) heartEl.textContent = '\u2764\uFE0F';
                        var textEl = button.querySelector('.btn-text');
                        if (textEl) textEl.textContent = 'Favorited';
                    } else {
                        button.classList.remove('favorited');
                        var heartEl = button.querySelector('.heart');
                        if (heartEl) heartEl.textContent = '\u2661';
                        var textEl = button.querySelector('.btn-text');
                        if (textEl) textEl.textContent = 'Favorite';
                    }

                    // Pulse animation
                    button.classList.add('animate');
                    setTimeout(function () {
                        button.classList.remove('animate');
                    }, 400);
                })
                .catch(function (error) {
                    console.error('Favorite toggle error:', error);
                })
                .finally(function () {
                    button.disabled = false;
                });
        });
    });

    // ============================================
    // Load More (Explore Page)
    // ============================================
    const loadMoreBtn = document.querySelector('.load-more-btn') || document.querySelector('.load-more') || document.getElementById('loadMoreBtn');
    const artworkGrid = document.querySelector('.artwork-grid') || document.getElementById('artworkGrid');
    let currentPage = 1;
    let isLoading = false;

    if (loadMoreBtn && artworkGrid) {
        loadMoreBtn.addEventListener('click', function () {
            if (isLoading) return;
            loadMore();
        });
    }

    function loadMore() {
        isLoading = true;
        loadMoreBtn.disabled = true;
        loadMoreBtn.textContent = 'Loading...';

        // Gather current filter values
        var params = new URLSearchParams(window.location.search);
        params.set('page', currentPage + 1);

        // Include active filter chips
        var activeFilters = document.querySelectorAll('.filter-chip.active');
        activeFilters.forEach(function (chip) {
            var filterType = chip.getAttribute('data-filter-type');
            var filterValue = chip.getAttribute('data-filter-value');
            if (filterType && filterValue) {
                params.set(filterType, filterValue);
            }
        });

        // Include select filters
        var selectFilters = document.querySelectorAll('.filter-select');
        selectFilters.forEach(function (sel) {
            var name = sel.getAttribute('name');
            if (name && sel.value) {
                params.set(name, sel.value);
            }
        });

        fetch('/api/artworks?' + params.toString())
            .then(function (response) {
                return response.json();
            })
            .then(function (data) {
                var artworks = data.artworks || data.items || [];

                if (artworks.length === 0) {
                    loadMoreBtn.style.display = 'none';
                    return;
                }

                artworks.forEach(function (artwork) {
                    var card = createArtworkCard(artwork);
                    artworkGrid.appendChild(card);
                });

                currentPage++;

                // Hide if no more pages
                if (data.has_more === false || artworks.length < (data.per_page || 20)) {
                    loadMoreBtn.style.display = 'none';
                }
            })
            .catch(function (error) {
                console.error('Load more error:', error);
            })
            .finally(function () {
                isLoading = false;
                loadMoreBtn.disabled = false;
                loadMoreBtn.textContent = 'Load More';
            });
    }

    function createArtworkCard(artwork) {
        var card = document.createElement('a');
        card.className = 'artwork-card fade-in';
        card.href = artwork.url || '/artwork/' + artwork.id;

        var imageDiv = document.createElement('div');
        imageDiv.className = 'card-image';
        if (artwork.image_url || artwork.image) {
            imageDiv.style.backgroundImage = 'url(' + (artwork.image_url || artwork.image) + ')';
        }

        var infoDiv = document.createElement('div');
        infoDiv.className = 'card-info';

        var title = document.createElement('h3');
        title.className = 'card-title';
        title.textContent = artwork.title || 'Untitled';

        var subtitle = document.createElement('p');
        subtitle.className = 'card-subtitle';
        subtitle.textContent = artwork.artist || artwork.artist_name || '';

        infoDiv.appendChild(title);
        infoDiv.appendChild(subtitle);
        card.appendChild(imageDiv);
        card.appendChild(infoDiv);

        return card;
    }

    // ============================================
    // Filter Chips
    // ============================================
    const filterChips = document.querySelectorAll('.filter-chip');

    filterChips.forEach(function (chip) {
        chip.addEventListener('click', function () {
            // Toggle active state
            this.classList.toggle('active');

            // If this is a single-select group, deactivate siblings
            var group = this.getAttribute('data-filter-group');
            if (group) {
                filterChips.forEach(function (otherChip) {
                    if (otherChip !== chip && otherChip.getAttribute('data-filter-group') === group) {
                        otherChip.classList.remove('active');
                    }
                });
            }

            // Reset page and reload if on explore
            if (loadMoreBtn) {
                currentPage = 1;
                artworkGrid.innerHTML = '';
                loadMoreBtn.style.display = 'block';
                loadMore();
            }
        });
    });

    // Filter select dropdowns - navigate on change
    var filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(function(sel) {
        sel.addEventListener('change', function() {
            var params = new URLSearchParams(window.location.search);
            var filterName = this.getAttribute('data-filter') || this.getAttribute('name');
            if (this.value) {
                params.set(filterName, this.value);
            } else {
                params.delete(filterName);
            }
            params.delete('page');
            window.location.href = '/explore?' + params.toString();
        });
    });

    // Chip remove buttons
    var chipRemoveBtns = document.querySelectorAll('.chip-remove');
    chipRemoveBtns.forEach(function(btn) {
        btn.addEventListener('click', function(e) {
            e.stopPropagation();
            var chip = this.closest('.filter-chip');
            var filterKey = chip.getAttribute('data-filter');
            var params = new URLSearchParams(window.location.search);
            params.delete(filterKey);
            params.delete('page');
            window.location.href = '/explore?' + params.toString();
        });
    });

    // ============================================
    // Image Lazy Loading
    // ============================================
    function initLazyLoading() {
        var lazyImages = document.querySelectorAll('.card-image[data-src]');

        if ('IntersectionObserver' in window) {
            var observer = new IntersectionObserver(function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        var el = entry.target;
                        var src = el.getAttribute('data-src');
                        if (src) {
                            el.style.backgroundImage = 'url(' + src + ')';
                            el.removeAttribute('data-src');
                        }
                        observer.unobserve(el);
                    }
                });
            }, {
                rootMargin: '100px 0px',
                threshold: 0.01
            });

            lazyImages.forEach(function (img) {
                observer.observe(img);
            });
        } else {
            // Fallback: load all images immediately
            lazyImages.forEach(function (el) {
                var src = el.getAttribute('data-src');
                if (src) {
                    el.style.backgroundImage = 'url(' + src + ')';
                    el.removeAttribute('data-src');
                }
            });
        }
    }

    initLazyLoading();

    // Re-initialize lazy loading after new content is added
    var originalAppendChild = artworkGrid ? artworkGrid.appendChild.bind(artworkGrid) : null;
    if (artworkGrid) {
        var appendObserver = new MutationObserver(function () {
            initLazyLoading();
        });
        appendObserver.observe(artworkGrid, { childList: true });
    }

    // ============================================
    // Scroll Arrows for Rows
    // ============================================
    function initScrollArrows() {
        var scrollContainers = document.querySelectorAll('.scroll-container');

        scrollContainers.forEach(function (container) {
            var row = container.querySelector('.scroll-row');
            if (!row) return;

            var leftArrow = container.querySelector('.scroll-arrow.left');
            var rightArrow = container.querySelector('.scroll-arrow.right');

            if (!leftArrow && !rightArrow) {
                // Create arrows dynamically
                leftArrow = document.createElement('button');
                leftArrow.className = 'scroll-arrow left';
                leftArrow.innerHTML = '&#8249;';
                leftArrow.setAttribute('aria-label', 'Scroll left');

                rightArrow = document.createElement('button');
                rightArrow.className = 'scroll-arrow right';
                rightArrow.innerHTML = '&#8250;';
                rightArrow.setAttribute('aria-label', 'Scroll right');

                container.appendChild(leftArrow);
                container.appendChild(rightArrow);
            }

            if (leftArrow) {
                leftArrow.addEventListener('click', function () {
                    row.scrollBy({
                        left: -row.clientWidth * 0.8,
                        behavior: 'smooth'
                    });
                });
            }

            if (rightArrow) {
                rightArrow.addEventListener('click', function () {
                    row.scrollBy({
                        left: row.clientWidth * 0.8,
                        behavior: 'smooth'
                    });
                });
            }

            // Update arrow visibility based on scroll position
            function updateArrows() {
                if (leftArrow) {
                    leftArrow.style.display = row.scrollLeft > 0 ? 'flex' : 'none';
                }
                if (rightArrow) {
                    var maxScroll = row.scrollWidth - row.clientWidth;
                    rightArrow.style.display = row.scrollLeft < maxScroll - 1 ? 'flex' : 'none';
                }
            }

            row.addEventListener('scroll', updateArrows);
            updateArrows();

            // Re-check on resize
            window.addEventListener('resize', updateArrows);
        });
    }

    initScrollArrows();

    // ============================================
    // Search Form Submit
    // ============================================
    if (searchForm) {
        searchForm.addEventListener('submit', function (e) {
            e.preventDefault();
            var query = searchInput ? searchInput.value.trim() : '';
            navigateToSearch(query);
        });
    }

    // ============================================
    // Filter Select Change Handler
    // ============================================
    var filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(function (select) {
        select.addEventListener('change', function () {
            if (loadMoreBtn && artworkGrid) {
                currentPage = 1;
                artworkGrid.innerHTML = '';
                loadMoreBtn.style.display = 'block';
                loadMore();
            } else {
                // Redirect with filter parameters
                var params = new URLSearchParams(window.location.search);
                var name = this.getAttribute('name');
                if (name) {
                    if (this.value) {
                        params.set(name, this.value);
                    } else {
                        params.delete(name);
                    }
                }
                window.location.search = params.toString();
            }
        });
    });

});
