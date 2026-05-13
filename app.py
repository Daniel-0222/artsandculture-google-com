import json
import math
import os
import uuid
import hashlib

from flask import Flask, render_template, request, jsonify, session, Response
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

# ---------------------------------------------------------------------------
# App Configuration
# ---------------------------------------------------------------------------
app = Flask(__name__)
app.secret_key = 'arts-and-culture-secret-key-2024'

basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'instance', 'artsculture.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ---------------------------------------------------------------------------
# Models
# ---------------------------------------------------------------------------


class Artist(db.Model):
    __tablename__ = 'artists'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    nationality = db.Column(db.String(100))
    birth_year = db.Column(db.Integer)
    death_year = db.Column(db.Integer)
    bio = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    artworks = db.relationship('Artwork', backref='artist', lazy=True)


class Collection(db.Model):
    __tablename__ = 'collections'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(300), nullable=False)
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    website = db.Column(db.String(500))
    artworks = db.relationship('Artwork', backref='collection', lazy=True)


class Artwork(db.Model):
    __tablename__ = 'artworks'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    artist_id = db.Column(db.Integer, db.ForeignKey('artists.id'))
    year = db.Column(db.Integer)
    medium = db.Column(db.String(200))
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))
    collection_id = db.Column(db.Integer, db.ForeignKey('collections.id'))
    movement = db.Column(db.String(100))
    period = db.Column(db.String(50))
    dimensions = db.Column(db.String(100))
    colors = db.Column(db.Text)  # JSON string


class Category(db.Model):
    __tablename__ = 'categories'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(50), nullable=False)  # medium, movement, event, figure, place
    description = db.Column(db.Text)
    image_url = db.Column(db.String(500))


class Favorite(db.Model):
    __tablename__ = 'favorites'
    id = db.Column(db.Integer, primary_key=True)
    artwork_id = db.Column(db.Integer, db.ForeignKey('artworks.id'), nullable=False)
    session_id = db.Column(db.String(100), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    artwork = db.relationship('Artwork', backref='favorites')


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

MODELS = {
    'Artist': Artist,
    'Collection': Collection,
    'Artwork': Artwork,
    'Category': Category,
    'Favorite': Favorite,
}


def get_session_id():
    """Get or create session id."""
    if 'session_id' not in session:
        session['session_id'] = str(uuid.uuid4())
    return session['session_id']


def is_favorited(artwork_id):
    """Check if artwork is favorited by current session."""
    sid = get_session_id()
    return Favorite.query.filter_by(artwork_id=artwork_id, session_id=sid).first() is not None


def artwork_to_dict(aw):
    """Convert artwork to dictionary."""
    return {
        'id': aw.id,
        'title': aw.title,
        'artist_id': aw.artist_id,
        'artist_name': aw.artist.name if aw.artist else None,
        'year': aw.year,
        'medium': aw.medium,
        'description': aw.description,
        'image_url': aw.image_url,
        'collection_id': aw.collection_id,
        'movement': aw.movement,
        'period': aw.period,
        'dimensions': aw.dimensions,
        'colors': json.loads(aw.colors) if aw.colors else [],
    }


# ---------------------------------------------------------------------------
# Before Request
# ---------------------------------------------------------------------------

@app.before_request
def before_request_handler():
    """Initialize session and auto-seed if DB is empty."""
    get_session_id()
    # Auto-seed on first request if DB is empty
    try:
        if Artwork.query.first() is None:
            _do_seed()
    except Exception:
        # Table might not exist yet
        db.create_all()
        _do_seed()


def _do_seed():
    from seed_data import seed_database
    seed_database(db, MODELS)


# ---------------------------------------------------------------------------
# Placeholder SVG Route
# ---------------------------------------------------------------------------

@app.route('/placeholder/<int:artwork_id>')
def placeholder_artwork(artwork_id):
    """Generate an SVG placeholder using the artwork's color palette."""
    artwork = db.session.get(Artwork, artwork_id)
    if artwork and artwork.colors:
        colors = json.loads(artwork.colors)
    else:
        colors = ['#4a90a4', '#e74c3c', '#f39c12', '#2ecc71', '#9b59b6']

    svg = _generate_svg(artwork_id, colors, 400, 300)
    return Response(svg, mimetype='image/svg+xml')


@app.route('/placeholder/artist/<int:artist_id>')
def placeholder_artist(artist_id):
    """Generate an SVG placeholder for an artist."""
    # Use a muted palette derived from the artist_id
    seed = artist_id * 7 + 3
    colors = _palette_from_seed(seed)
    svg = _generate_svg(seed, colors, 300, 300)
    return Response(svg, mimetype='image/svg+xml')


@app.route('/placeholder/collection/<int:collection_id>')
def placeholder_collection(collection_id):
    """Generate an SVG placeholder for a collection."""
    seed = collection_id * 13 + 5
    colors = _palette_from_seed(seed)
    svg = _generate_svg(seed, colors, 400, 250)
    return Response(svg, mimetype='image/svg+xml')


@app.route('/placeholder/category/<int:category_id>')
def placeholder_category(category_id):
    """Generate an SVG placeholder for a category."""
    seed = category_id * 11 + 7
    colors = _palette_from_seed(seed)
    svg = _generate_svg(seed, colors, 350, 200)
    return Response(svg, mimetype='image/svg+xml')


def _palette_from_seed(seed):
    """Generate a color palette from a numeric seed."""
    h = hashlib.md5(str(seed).encode()).hexdigest()
    colors = []
    for i in range(5):
        colors.append('#' + h[i*6:(i+1)*6] if len(h) >= (i+1)*6 else '#888888')
    return colors


def _generate_svg(seed, colors, width, height):
    """Generate an abstract SVG with geometric shapes using the given colors."""
    import random
    rng = random.Random(seed)

    shapes = []
    # Background
    bg_color = colors[0] if colors else '#333333'
    shapes.append(f'<rect width="{width}" height="{height}" fill="{bg_color}"/>')

    num_shapes = 8 + (seed % 5)
    for i in range(num_shapes):
        color = colors[i % len(colors)]
        opacity = rng.uniform(0.3, 0.9)
        shape_type = rng.choice(['rect', 'circle', 'polygon'])

        if shape_type == 'rect':
            x = rng.randint(0, width - 20)
            y = rng.randint(0, height - 20)
            w = rng.randint(20, width // 2)
            h = rng.randint(20, height // 2)
            rx = rng.randint(0, 15)
            shapes.append(
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
                f'fill="{color}" opacity="{opacity:.2f}"/>'
            )
        elif shape_type == 'circle':
            cx = rng.randint(0, width)
            cy = rng.randint(0, height)
            r = rng.randint(10, min(width, height) // 3)
            shapes.append(
                f'<circle cx="{cx}" cy="{cy}" r="{r}" '
                f'fill="{color}" opacity="{opacity:.2f}"/>'
            )
        else:  # polygon (triangle)
            points = []
            base_x = rng.randint(0, width)
            base_y = rng.randint(0, height)
            for _ in range(3):
                px = base_x + rng.randint(-80, 80)
                py = base_y + rng.randint(-80, 80)
                points.append(f'{px},{py}')
            pts_str = ' '.join(points)
            shapes.append(
                f'<polygon points="{pts_str}" '
                f'fill="{color}" opacity="{opacity:.2f}"/>'
            )

    svg_content = '\n  '.join(shapes)
    svg = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  {svg_content}
</svg>'''
    return svg


# ---------------------------------------------------------------------------
# Page Routes
# ---------------------------------------------------------------------------

@app.route('/')
def homepage():
    """Homepage: featured artwork, popular works, explore by artist/medium rows."""
    featured_artwork = Artwork.query.order_by(Artwork.id).limit(3).all()
    popular_artworks = Artwork.query.order_by(Artwork.id).limit(8).all()
    featured_artists = Artist.query.order_by(Artist.name).limit(6).all()
    mediums = Category.query.filter_by(type='medium').order_by(Category.name).limit(6).all()
    collections = Collection.query.order_by(Collection.name).limit(6).all()
    return render_template('index.html',
                           featured_artwork=featured_artwork,
                           popular_artworks=popular_artworks,
                           featured_artists=featured_artists,
                           mediums=mediums,
                           collections=collections,
                           is_favorited=is_favorited)


@app.route('/search')
def search():
    """Search artworks, artists, and collections."""
    q = request.args.get('q', '').strip()
    if not q:
        return render_template('search.html', query='', artworks=[], artists=[], collections=[])

    like_q = f'%{q}%'
    artworks = Artwork.query.filter(
        db.or_(
            Artwork.title.ilike(like_q),
            Artwork.description.ilike(like_q)
        )
    ).all()
    artists = Artist.query.filter(Artist.name.ilike(like_q)).all()
    collections = Collection.query.filter(Collection.name.ilike(like_q)).all()

    return render_template('search.html',
                           query=q,
                           artworks=artworks,
                           artists=artists,
                           collections=collections,
                           is_favorited=is_favorited)


@app.route('/explore')
def explore():
    """Browse artworks with filtering and pagination."""
    medium = request.args.get('medium', '').strip()
    movement = request.args.get('movement', '').strip()
    period = request.args.get('period', '').strip()
    page = request.args.get('page', 1, type=int)
    per_page = 12

    query = Artwork.query
    if medium:
        query = query.filter(Artwork.medium.ilike(f'%{medium}%'))
    if movement:
        query = query.filter(Artwork.movement.ilike(f'%{movement}%'))
    if period:
        query = query.filter(Artwork.period == period)

    total = query.count()
    total_pages = math.ceil(total / per_page)
    artworks = query.order_by(Artwork.id).offset((page - 1) * per_page).limit(per_page).all()

    # Get filter options as Category objects
    mediums = Category.query.filter_by(type='medium').order_by(Category.name).all()
    movements = Category.query.filter_by(type='movement').order_by(Category.name).all()

    # Build current_filters dict for template
    current_filters = {}
    if medium:
        current_filters['medium'] = medium
    if movement:
        current_filters['movement'] = movement
    if period:
        current_filters['period'] = period

    return render_template('explore.html',
                           artworks=artworks,
                           page=page,
                           total_pages=total_pages,
                           mediums=mediums,
                           movements=movements,
                           current_filters=current_filters,
                           is_favorited=is_favorited)


@app.route('/artwork/<int:id>')
def artwork_detail(id):
    """Artwork detail page."""
    artwork = db.session.get(Artwork, id)
    if not artwork:
        return render_template('404.html', message='Artwork not found'), 404

    # Related works: same artist or same movement, excluding this one, limit 6
    related_works = Artwork.query.filter(
        Artwork.id != id,
        db.or_(
            Artwork.artist_id == artwork.artist_id,
            Artwork.movement == artwork.movement
        )
    ).limit(6).all()

    colors = json.loads(artwork.colors) if artwork.colors else []
    favorited = is_favorited(artwork.id)

    return render_template('artwork.html',
                           artwork=artwork,
                           artist=artwork.artist,
                           collection=artwork.collection,
                           related_works=related_works,
                           colors=colors,
                           is_favorited=favorited)


@app.route('/artist/<int:id>')
def artist_detail(id):
    """Artist page with bio and artworks."""
    artist = db.session.get(Artist, id)
    if not artist:
        return render_template('404.html', message='Artist not found'), 404

    artworks = Artwork.query.filter_by(artist_id=id).all()
    return render_template('artist.html', artist=artist, artworks=artworks, is_favorited=is_favorited)


@app.route('/artists')
def artists_list():
    """All artists, alphabetical."""
    artists = Artist.query.order_by(Artist.name).all()
    return render_template('artists.html', artists=artists)


@app.route('/collection/<int:id>')
def collection_detail(id):
    """Collection detail with artworks."""
    collection = db.session.get(Collection, id)
    if not collection:
        return render_template('404.html', message='Collection not found'), 404

    artworks = Artwork.query.filter_by(collection_id=id).all()
    return render_template('collection.html', collection=collection, artworks=artworks, is_favorited=is_favorited)


@app.route('/collections')
def collections_list():
    """All collections, alphabetical."""
    collections = Collection.query.order_by(Collection.name).all()
    return render_template('collections.html', collections=collections)


@app.route('/category/<type>')
def category_list(type):
    """List categories of given type."""
    valid_types = ['medium', 'movement', 'event', 'figure', 'place']
    if type not in valid_types:
        return render_template('404.html', message='Category type not found'), 404

    categories = Category.query.filter_by(type=type).order_by(Category.name).all()
    return render_template('category_list.html', categories=categories, category_type=type)


@app.route('/category/<type>/<name>')
def category_detail(type, name):
    """Show artworks matching that category."""
    valid_types = ['medium', 'movement', 'event', 'figure', 'place']
    if type not in valid_types:
        return render_template('404.html', message='Category type not found'), 404

    category = Category.query.filter_by(type=type, name=name).first()
    artworks = []

    if type == 'medium':
        artworks = Artwork.query.filter(Artwork.medium.ilike(f'%{name}%')).all()
    elif type == 'movement':
        artworks = Artwork.query.filter(Artwork.movement.ilike(f'%{name}%')).all()

    return render_template('category_detail.html',
                           category=category,
                           category_type=type,
                           category_name=name,
                           artworks=artworks,
                           is_favorited=is_favorited)


@app.route('/favorites')
def favorites_page():
    """Show user favorites."""
    sid = get_session_id()
    favs = Favorite.query.filter_by(session_id=sid).order_by(Favorite.created_at.desc()).all()
    artworks = [db.session.get(Artwork, f.artwork_id) for f in favs]
    artworks = [a for a in artworks if a is not None]
    return render_template('favorites.html', artworks=artworks, is_favorited=is_favorited)


# ---------------------------------------------------------------------------
# API Routes
# ---------------------------------------------------------------------------

@app.route('/api/favorite/<int:artwork_id>', methods=['POST'])
def toggle_favorite(artwork_id):
    """Toggle favorite for an artwork. Return JSON."""
    sid = get_session_id()
    existing = Favorite.query.filter_by(artwork_id=artwork_id, session_id=sid).first()

    if existing:
        db.session.delete(existing)
        db.session.commit()
        count = Favorite.query.filter_by(artwork_id=artwork_id).count()
        return jsonify({'favorited': False, 'count': count})
    else:
        fav = Favorite(artwork_id=artwork_id, session_id=sid, created_at=datetime.now(timezone.utc))
        db.session.add(fav)
        db.session.commit()
        count = Favorite.query.filter_by(artwork_id=artwork_id).count()
        return jsonify({'favorited': True, 'count': count})


@app.route('/api/search-suggestions')
def search_suggestions():
    """Return JSON array of up to 5 suggestions."""
    q = request.args.get('q', '').strip()
    if not q:
        return jsonify([])

    like_q = f'%{q}%'
    suggestions = []

    # Artwork titles
    artworks = Artwork.query.filter(Artwork.title.ilike(like_q)).limit(5).all()
    for a in artworks:
        suggestions.append({'text': a.title, 'type': 'artwork', 'id': a.id})

    # Artist names
    if len(suggestions) < 5:
        artists = Artist.query.filter(Artist.name.ilike(like_q)).limit(5 - len(suggestions)).all()
        for a in artists:
            suggestions.append({'text': a.name, 'type': 'artist', 'id': a.id})

    return jsonify(suggestions[:5])


@app.route('/api/artworks')
def api_artworks():
    """JSON endpoint for infinite scroll on explore page."""
    page = request.args.get('page', 1, type=int)
    medium = request.args.get('medium', '').strip()
    movement = request.args.get('movement', '').strip()
    period = request.args.get('period', '').strip()
    per_page = 12

    query = Artwork.query
    if medium:
        query = query.filter(Artwork.medium.ilike(f'%{medium}%'))
    if movement:
        query = query.filter(Artwork.movement.ilike(f'%{movement}%'))
    if period:
        query = query.filter(Artwork.period == period)

    total = query.count()
    artworks = query.order_by(Artwork.id).offset((page - 1) * per_page).limit(per_page).all()
    has_more = (page * per_page) < total

    return jsonify({
        'artworks': [artwork_to_dict(a) for a in artworks],
        'has_more': has_more,
        'page': page,
        'total': total
    })


# ---------------------------------------------------------------------------
# Environment / Admin Routes
# ---------------------------------------------------------------------------

@app.route('/_env/reset')
def env_reset():
    """Drop all tables, recreate, re-seed."""
    db.drop_all()
    db.create_all()
    _do_seed()
    return jsonify({'status': 'reset', 'message': 'Database reset and re-seeded.'})


@app.route('/_env/state')
def env_state():
    """Return JSON of DB state counts."""
    return jsonify({
        'artists': Artist.query.count(),
        'collections': Collection.query.count(),
        'artworks': Artwork.query.count(),
        'categories': Category.query.count(),
        'favorites': Favorite.query.count(),
    })


@app.route('/_env/seed')
def env_seed():
    """Just re-seed (without dropping)."""
    _do_seed()
    return jsonify({'status': 'seeded', 'message': 'Database re-seeded.'})


# ---------------------------------------------------------------------------
# Startup
# ---------------------------------------------------------------------------

if __name__ == '__main__':
    os.makedirs(os.path.join(basedir, 'instance'), exist_ok=True)
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0', port=5000, debug=False)
