"""
Django management command to initialize MongoDB.
Usage: python manage.py init_mongodb
"""

from django.core.management.base import BaseCommand
from api.mongodb_client import init_mongodb_collections, test_connection
from api.mongodb_models import migrate_from_sqlite
from api.models import Product as SQLiteProduct, Category as SQLiteCategory


class Command(BaseCommand):
    help = 'Initialize MongoDB collections and migrate data from SQLite'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('=' * 50))
        self.stdout.write(self.style.NOTICE('MongoDB Initialization'))
        self.stdout.write(self.style.NOTICE('=' * 50))
        self.stdout.write()
        
        # Test connection
        self.stdout.write('Testing MongoDB connection...')
        result = test_connection()
        
        if result['status'] == 'error':
            self.stdout.write(self.style.ERROR(f'✗ Connection failed: {result["message"]}'))
            self.stdout.write()
            self.stdout.write(self.style.WARNING('Make sure MongoDB is installed and running:'))
            self.stdout.write('  - Local: mongod --dbpath /path/to/data')
            self.stdout.write('  - Or use MongoDB Atlas (cloud)')
            return
        
        self.stdout.write(self.style.SUCCESS(f'✓ Connected to: {result["database"]}'))
        self.stdout.write(f'  Collections: {result["collections"]}')
        self.stdout.write()
        
        # Initialize collections
        self.stdout.write('Initializing collections with indexes...')
        if init_mongodb_collections():
            self.stdout.write(self.style.SUCCESS('✓ Collections initialized'))
        else:
            self.stdout.write(self.style.ERROR('✗ Failed to initialize collections'))
            return
        self.stdout.write()
        
        # Migrate data
        self.stdout.write('Migrating data from SQLite to MongoDB...')
        sqlite_products = SQLiteProduct.objects.all()
        sqlite_categories = SQLiteCategory.objects.all()
        
        self.stdout.write(f'  Found {sqlite_products.count()} products in SQLite')
        self.stdout.write(f'  Found {sqlite_categories.count()} categories in SQLite')
        
        try:
            result = migrate_from_sqlite(sqlite_products, sqlite_categories)
            self.stdout.write(self.style.SUCCESS(f'✓ Migration complete!'))
            self.stdout.write(f'  Categories migrated: {result["categories_migrated"]}')
            self.stdout.write(f'  Products migrated: {result["products_migrated"]}')
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'✗ Migration failed: {e}'))
        
        self.stdout.write()
        self.stdout.write(self.style.NOTICE('=' * 50))
        self.stdout.write(self.style.SUCCESS('MongoDB setup complete!'))
        self.stdout.write(self.style.NOTICE('=' * 50))
