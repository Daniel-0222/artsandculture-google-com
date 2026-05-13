import json
import os


def load_seed_json():
    """Load seed.json from the data directory."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    seed_path = os.path.join(base_dir, 'data', 'seed.json')
    with open(seed_path, 'r') as f:
        return json.load(f)


def seed_database(db, models):
    """
    Seed the database with data from seed.json.

    Args:
        db: SQLAlchemy db instance
        models: dict of model classes with keys:
                'Artist', 'Collection', 'Artwork', 'Category', 'Favorite'
    """
    Artist = models['Artist']
    Collection = models['Collection']
    Artwork = models['Artwork']
    Category = models['Category']

    # Clear existing data in reverse dependency order
    db.session.query(models['Favorite']).delete()
    db.session.query(Artwork).delete()
    db.session.query(Artist).delete()
    db.session.query(Collection).delete()
    db.session.query(Category).delete()
    db.session.commit()

    data = load_seed_json()

    # Insert artists (skip id 23 — duplicate Hokusai)
    for a in data['artists']:
        if a['id'] == 23:
            continue
        artist = Artist(
            id=a['id'],
            name=a['name'],
            nationality=a['nationality'],
            birth_year=a['birth_year'],
            death_year=a['death_year'],
            bio=a['bio'],
            image_url=f"/placeholder/artist/{a['id']}"
        )
        db.session.add(artist)

    # Insert collections
    for c in data['collections']:
        collection = Collection(
            id=c['id'],
            name=c['name'],
            city=c['city'],
            country=c['country'],
            description=c['description'],
            image_url=f"/placeholder/collection/{c['id']}",
            website=''
        )
        db.session.add(collection)

    # Insert artworks
    for aw in data['artworks']:
        artwork = Artwork(
            id=aw['id'],
            title=aw['title'],
            artist_id=aw['artist_id'],
            year=aw['year'],
            medium=aw['medium'],
            description=aw['description'],
            image_url=f"/placeholder/{aw['id']}",
            collection_id=aw['collection_id'],
            movement=aw['movement'],
            period=aw['period'],
            dimensions=aw['dimensions'],
            colors=json.dumps(aw['colors'])
        )
        db.session.add(artwork)

    # Insert categories
    category_type_map = {
        'mediums': 'medium',
        'movements': 'movement',
        'events': 'event',
        'figures': 'figure',
        'places': 'place'
    }
    cat_id = 1
    for key, cat_type in category_type_map.items():
        for cat in data['categories'].get(key, []):
            category = Category(
                id=cat_id,
                name=cat['name'],
                type=cat_type,
                description=cat['description'],
                image_url=f"/placeholder/category/{cat_id}"
            )
            db.session.add(category)
            cat_id += 1

    db.session.commit()
