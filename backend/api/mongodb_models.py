"""
MongoDB Models for eCommerce.
These classes provide a model-like interface for MongoDB documents.
"""

from bson import ObjectId
from datetime import datetime
from .mongodb_client import (
    get_products_collection,
    get_categories_collection,
    get_orders_collection,
    get_carts_collection,
    get_reviews_collection,
    get_wishlists_collection,
    mongodb
)


class MongoDBModel:
    """Base class for MongoDB models."""
    
    collection_name = None
    
    @classmethod
    def get_collection(cls):
        """Get the MongoDB collection."""
        return mongodb.get_collection(cls.collection_name)
    
    @classmethod
    def find_one(cls, filter_dict):
        """Find a single document."""
        collection = cls.get_collection()
        return collection.find_one(filter_dict)
    
    @classmethod
    def find(cls, filter_dict=None, skip=0, limit=0, sort=None):
        """Find multiple documents."""
        collection = cls.get_collection()
        cursor = collection.find(filter_dict or {})
        
        if sort:
            cursor = cursor.sort(sort)
        if skip:
            cursor = cursor.skip(skip)
        if limit:
            cursor = cursor.limit(limit)
        
        return list(cursor)
    
    @classmethod
    def insert_one(cls, document):
        """Insert a single document."""
        collection = cls.get_collection()
        document['created_at'] = datetime.utcnow()
        document['updated_at'] = datetime.utcnow()
        result = collection.insert_one(document)
        document['_id'] = result.inserted_id
        return document
    
    @classmethod
    def update_one(cls, filter_dict, update_dict):
        """Update a single document."""
        collection = cls.get_collection()
        update_dict['$set']['updated_at'] = datetime.utcnow()
        return collection.update_one(filter_dict, update_dict)
    
    @classmethod
    def delete_one(cls, filter_dict):
        """Delete a single document."""
        collection = cls.get_collection()
        return collection.delete_one(filter_dict)
    
    @classmethod
    def count(cls, filter_dict=None):
        """Count documents."""
        collection = cls.get_collection()
        return collection.count_documents(filter_dict or {})


class Product(MongoDBModel):
    """Product model for MongoDB."""
    
    collection_name = 'products'
    
    @classmethod
    def get_featured(cls, limit=8):
        """Get featured products."""
        return cls.find(
            {'is_featured': True, 'status': 'active'},
            limit=limit,
            sort=[('created_at', -1)]
        )
    
    @classmethod
    def get_by_category(cls, category_id, limit=0):
        """Get products by category."""
        return cls.find(
            {'category_id': category_id, 'status': 'active'},
            limit=limit,
            sort=[('created_at', -1)]
        )
    
    @classmethod
    def search(cls, query, limit=20):
        """Search products by text."""
        collection = cls.get_collection()
        cursor = collection.find(
            {'$text': {'$search': query}, 'status': 'active'},
            {'score': {'$meta': 'textScore'}}
        ).sort([('score', {'$meta': 'textScore'})]).limit(limit)
        return list(cursor)
    
    @classmethod
    def get_by_slug(cls, slug):
        """Get product by slug."""
        return cls.find_one({'slug': slug})
    
    @classmethod
    def update_stock(cls, product_id, quantity):
        """Update product stock quantity."""
        collection = cls.get_collection()
        return collection.update_one(
            {'_id': ObjectId(product_id)},
            {'$inc': {'quantity': -quantity}, '$set': {'updated_at': datetime.utcnow()}}
        )


class Category(MongoDBModel):
    """Category model for MongoDB."""
    
    collection_name = 'categories'
    
    @classmethod
    def get_active(cls):
        """Get all active categories."""
        return cls.find(
            {'is_active': True},
            sort=[('name', 1)]
        )
    
    @classmethod
    def get_by_slug(cls, slug):
        """Get category by slug."""
        return cls.find_one({'slug': slug})


class Order(MongoDBModel):
    """Order model for MongoDB."""
    
    collection_name = 'orders'
    
    @classmethod
    def get_by_user(cls, user_id, limit=0):
        """Get orders by user."""
        return cls.find(
            {'user_id': user_id},
            limit=limit,
            sort=[('created_at', -1)]
        )
    
    @classmethod
    def get_by_order_number(cls, order_number):
        """Get order by order number."""
        return cls.find_one({'order_number': order_number})


class Cart(MongoDBModel):
    """Cart model for MongoDB."""
    
    collection_name = 'carts'
    
    @classmethod
    def get_by_user(cls, user_id):
        """Get cart by user."""
        return cls.find_one({'user_id': user_id})
    
    @classmethod
    def update_cart(cls, user_id, items, total):
        """Update user cart."""
        collection = cls.get_collection()
        return collection.update_one(
            {'user_id': user_id},
            {
                '$set': {
                    'items': items,
                    'total': total,
                    'updated_at': datetime.utcnow()
                }
            },
            upsert=True
        )


class Review(MongoDBModel):
    """Review model for MongoDB."""
    
    collection_name = 'reviews'
    
    @classmethod
    def get_by_product(cls, product_id, limit=0):
        """Get reviews by product."""
        return cls.find(
            {'product_id': product_id},
            limit=limit,
            sort=[('created_at', -1)]
        )
    
    @classmethod
    def get_average_rating(cls, product_id):
        """Get average rating for a product."""
        collection = cls.get_collection()
        pipeline = [
            {'$match': {'product_id': product_id}},
            {'$group': {'_id': None, 'avg_rating': {'$avg': '$rating'}}}
        ]
        result = list(collection.aggregate(pipeline))
        return result[0]['avg_rating'] if result else 0


class Wishlist(MongoDBModel):
    """Wishlist model for MongoDB."""
    
    collection_name = 'wishlists'
    
    @classmethod
    def get_by_user(cls, user_id):
        """Get wishlist by user."""
        return cls.find_one({'user_id': user_id})
    
    @classmethod
    def add_item(cls, user_id, product_id):
        """Add item to wishlist."""
        collection = cls.get_collection()
        return collection.update_one(
            {'user_id': user_id},
            {
                '$addToSet': {'products': product_id},
                '$set': {'updated_at': datetime.utcnow()}
            },
            upsert=True
        )
    
    @classmethod
    def remove_item(cls, user_id, product_id):
        """Remove item from wishlist."""
        collection = cls.get_collection()
        return collection.update_one(
            {'user_id': user_id},
            {
                '$pull': {'products': product_id},
                '$set': {'updated_at': datetime.utcnow()}
            }
        )


# Helper functions for data migration
def migrate_from_sqlite(sqlite_products, sqlite_categories):
    """
    Migrate data from SQLite to MongoDB.
    Call this after ensuring MongoDB is connected.
    """
    from .mongodb_client import init_mongodb_collections
    
    # Initialize collections
    init_mongodb_collections()
    
    products_collection = get_products_collection()
    categories_collection = get_categories_collection()
    
    # Migrate categories
    category_id_map = {}
    for cat in sqlite_categories:
        cat_data = {
            'name': cat.name,
            'slug': cat.slug,
            'description': cat.description or '',
            'is_active': cat.is_active,
            'created_at': cat.created_at if hasattr(cat, 'created_at') else datetime.utcnow(),
        }
        
        # Check if category exists
        existing = categories_collection.find_one({'slug': cat.slug})
        if existing:
            category_id_map[cat.id] = str(existing['_id'])
        else:
            result = categories_collection.insert_one(cat_data)
            category_id_map[cat.id] = str(result.inserted_id)
    
    # Migrate products
    migrated_count = 0
    for prod in sqlite_products:
        product_data = {
            'name': prod.name,
            'slug': prod.slug,
            'description': prod.description or '',
            'short_description': prod.short_description or '',
            'price': float(prod.price),
            'compare_price': float(prod.compare_price) if prod.compare_price else None,
            'sku': prod.sku,
            'quantity': prod.quantity,
            'category_id': category_id_map.get(prod.category_id),
            'featured_image': prod.featured_image or '',
            'is_featured': prod.is_featured,
            'status': prod.status,
            'rating': float(prod.rating) if prod.rating else 0,
            'review_count': prod.review_count,
            'created_at': prod.created_at if hasattr(prod, 'created_at') else datetime.utcnow(),
        }
        
        # Check if product exists
        existing = products_collection.find_one({'slug': prod.slug})
        if not existing:
            products_collection.insert_one(product_data)
            migrated_count += 1
    
    return {
        'categories_migrated': len(category_id_map),
        'products_migrated': migrated_count
    }
