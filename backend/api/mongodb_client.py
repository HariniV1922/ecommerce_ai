"""
MongoDB Client for Django eCommerce Backend.
Provides connection and utility methods for MongoDB operations.
"""

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ServerSelectionTimeoutError
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


class MongoDBClient:
    """
    Singleton MongoDB client for the application.
    """
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDBClient, cls).__new__(cls)
        return cls._instance
    
    def connect(self, uri=None, db_name=None):
        """
        Connect to MongoDB.
        
        Args:
            uri: MongoDB connection URI (default: localhost)
            db_name: Database name (default: ecoshop_db)
        """
        if self._client is not None:
            return self._db
        
        try:
            # Default to local MongoDB if no URI provided
            if uri is None:
                uri = getattr(settings, 'MONGODB_URI', 'mongodb://localhost:27017/')
            
            if db_name is None:
                db_name = getattr(settings, 'MONGODB_NAME', 'ecoshop_db')
            
            self._client = MongoClient(uri, serverSelectionTimeoutMS=5000)
            
            # Verify connection
            self._client.admin.command('ping')
            
            self._db = self._client[db_name]
            
            logger.info(f"✓ Connected to MongoDB: {db_name}")
            return self._db
            
        except (ConnectionFailure, ServerSelectionTimeoutError) as e:
            logger.error(f"✗ MongoDB connection failed: {e}")
            self._client = None
            self._db = None
            raise
    
    def get_db(self):
        """Get database instance."""
        if self._db is None:
            self.connect()
        return self._db
    
    def get_collection(self, collection_name):
        """Get a collection from the database."""
        db = self.get_db()
        return db[collection_name]
    
    def close(self):
        """Close the MongoDB connection."""
        if self._client:
            self._client.close()
            self._client = None
            self._db = None
            logger.info("✓ MongoDB connection closed")
    
    def is_connected(self):
        """Check if connected to MongoDB."""
        if self._client is None:
            return False
        try:
            self._client.admin.command('ping')
            return True
        except:
            return False


# Global MongoDB client instance
mongodb = MongoDBClient()


# Collection helpers
def get_products_collection():
    """Get products collection."""
    return mongodb.get_collection('products')


def get_categories_collection():
    """Get categories collection."""
    return mongodb.get_collection('categories')


def get_orders_collection():
    """Get orders collection."""
    return mongodb.get_collection('orders')


def get_carts_collection():
    """Get carts collection."""
    return mongodb.get_collection('carts')


def get_reviews_collection():
    """Get reviews collection."""
    return mongodb.get_collection('reviews')


def get_wishlists_collection():
    """Get wishlists collection."""
    return mongodb.get_collection('wishlists')


# Utility functions
def init_mongodb_collections():
    """
    Initialize MongoDB collections with indexes.
    Call this on startup.
    """
    try:
        db = mongodb.get_db()
        
        # Products collection indexes
        products = db['products']
        products.create_index('slug', unique=True)
        products.create_index('sku', unique=True)
        products.create_index('category_id')
        products.create_index('is_featured')
        products.create_index('status')
        products.create_index([('name', 'text'), ('description', 'text')])
        
        # Categories collection indexes
        categories = db['categories']
        categories.create_index('slug', unique=True)
        
        # Orders collection indexes
        orders = db['orders']
        orders.create_index('user_id')
        orders.create_index('order_number', unique=True)
        orders.create_index('status')
        orders.create_index('created_at')
        
        # Carts collection indexes
        carts = db['carts']
        carts.create_index('user_id', unique=True)
        
        # Reviews collection indexes
        reviews = db['reviews']
        reviews.create_index([('product_id', 1), ('user_id', 1)], unique=True)
        reviews.create_index('product_id')
        
        # Wishlists collection indexes
        wishlists = db['wishlists']
        wishlists.create_index([('user_id', 1), ('product_id', 1)], unique=True)
        
        logger.info("✓ MongoDB collections initialized with indexes")
        return True
        
    except Exception as e:
        logger.error(f"✗ Failed to initialize MongoDB collections: {e}")
        return False


def test_connection():
    """Test MongoDB connection and return status."""
    try:
        mongodb.connect()
        db = mongodb.get_db()
        
        # Test by listing collections
        collections = db.list_collection_names()
        
        return {
            'status': 'connected',
            'database': db.name,
            'collections': collections,
            'message': 'MongoDB connection successful'
        }
    except Exception as e:
        return {
            'status': 'error',
            'message': str(e)
        }
