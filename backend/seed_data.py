"""
Seed data script for EcoShop eCommerce platform.
Run this to populate the database with sample categories and products.
"""

import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
django.setup()

from api.models import Category, Product
from django.utils.text import slugify
import random


def create_categories():
    """Create sample categories."""
    categories_data = [
        {
            'name': 'Electronics',
            'description': 'Latest gadgets and electronic devices',
        },
        {
            'name': 'Fashion',
            'description': 'Trendy clothing and accessories',
        },
        {
            'name': 'Home & Living',
            'description': 'Furniture and home decor',
        },
        {
            'name': 'Beauty',
            'description': 'Skincare and beauty products',
        },
        {
            'name': 'Sports',
            'description': 'Sports equipment and accessories',
        },
        {
            'name': 'Books',
            'description': 'Physical and digital books',
        },
    ]
    
    categories = []
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            name=cat_data['name'],
            defaults={
                'slug': slugify(cat_data['name']),
                'description': cat_data['description'],
                'is_active': True
            }
        )
        categories.append(category)
        if created:
            print(f"✓ Created category: {category.name}")
        else:
            print(f"  Category already exists: {category.name}")
    
    return categories


def create_products(categories):
    """Create sample products."""
    products_data = [
        # Electronics
        {
            'name': 'Wireless Bluetooth Headphones',
            'description': 'Premium noise-cancelling headphones with 30-hour battery life. Features comfortable over-ear design and high-quality sound.',
            'price': 89.99,
            'compare_price': 129.99,
            'quantity': 50,
            'category': 'Electronics',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=400&fit=crop',
        },
        {
            'name': 'Smart Watch Pro',
            'description': 'Advanced fitness tracking smartwatch with heart rate monitor, GPS, and 7-day battery life. Water-resistant up to 50m.',
            'price': 199.99,
            'compare_price': 249.99,
            'quantity': 30,
            'category': 'Electronics',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop',
        },
        {
            'name': 'Portable Bluetooth Speaker',
            'description': 'Waterproof portable speaker with 360-degree sound and 12-hour playtime. Perfect for outdoor adventures.',
            'price': 49.99,
            'compare_price': None,
            'quantity': 75,
            'category': 'Electronics',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=400&h=400&fit=crop',
        },
        {
            'name': '4K Webcam',
            'description': 'Ultra HD webcam with auto-focus and noise-reducing microphones. Perfect for video calls and streaming.',
            'price': 79.99,
            'compare_price': 99.99,
            'quantity': 40,
            'category': 'Electronics',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?w=400&h=400&fit=crop',
        },
        
        # Fashion
        {
            'name': 'Classic Leather Wallet',
            'description': 'Handcrafted genuine leather wallet with RFID blocking technology. Features 8 card slots and bill compartment.',
            'price': 34.99,
            'compare_price': 49.99,
            'quantity': 100,
            'category': 'Fashion',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1627123424574-724758594e93?w=400&h=400&fit=crop',
        },
        {
            'name': 'Minimalist Backpack',
            'description': 'Water-resistant laptop backpack with USB charging port. Fits up to 15.6" laptops with multiple compartments.',
            'price': 54.99,
            'compare_price': 74.99,
            'quantity': 60,
            'category': 'Fashion',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=400&h=400&fit=crop',
        },
        {
            'name': 'Sunglasses - Polarized',
            'description': 'UV400 protection polarized sunglasses with lightweight frame. Includes carrying case and cleaning cloth.',
            'price': 29.99,
            'compare_price': None,
            'quantity': 80,
            'category': 'Fashion',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1572635196237-14b3f281503f?w=400&h=400&fit=crop',
        },
        
        # Home & Living
        {
            'name': 'Aromatherapy Diffuser',
            'description': 'Ultrasonic essential oil diffuser with 7 color LED lights. 300ml capacity runs up to 10 hours with auto shut-off.',
            'price': 24.99,
            'compare_price': 39.99,
            'quantity': 120,
            'category': 'Home & Living',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1608571423902-eed4a5ad8108?w=400&h=400&fit=crop',
        },
        {
            'name': 'Bamboo Cutting Board Set',
            'description': 'Set of 3 organic bamboo cutting boards with juice grooves. Eco-friendly and naturally antimicrobial.',
            'price': 19.99,
            'compare_price': None,
            'quantity': 90,
            'category': 'Home & Living',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1584269600464-37b1b58a9fe7?w=400&h=400&fit=crop',
        },
        {
            'name': 'LED Desk Lamp',
            'description': 'Dimmable LED desk lamp with wireless charging base. 5 brightness levels and 3 color temperatures.',
            'price': 44.99,
            'compare_price': 59.99,
            'quantity': 45,
            'category': 'Home & Living',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=400&h=400&fit=crop',
        },
        
        # Beauty
        {
            'name': 'Organic Face Serum',
            'description': 'Vitamin C serum with hyaluronic acid for brightening and hydration. 100% natural and cruelty-free.',
            'price': 32.99,
            'compare_price': 45.99,
            'quantity': 70,
            'category': 'Beauty',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=400&h=400&fit=crop',
        },
        {
            'name': 'Jade Roller & Gua Sha Set',
            'description': 'Natural jade facial roller and gua sha tool for face massage and lymphatic drainage.',
            'price': 16.99,
            'compare_price': None,
            'quantity': 110,
            'category': 'Beauty',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1616394584738-fc6e612e71b9?w=400&h=400&fit=crop',
        },
        
        # Sports
        {
            'name': 'Yoga Mat - Eco Friendly',
            'description': 'Non-slip TPE yoga mat with alignment lines. 6mm thick for joint protection. Includes carrying strap.',
            'price': 28.99,
            'compare_price': 39.99,
            'quantity': 85,
            'category': 'Sports',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=400&h=400&fit=crop',
        },
        {
            'name': 'Resistance Bands Set',
            'description': 'Set of 5 resistance bands with different strength levels. Includes door anchor and exercise guide.',
            'price': 14.99,
            'compare_price': None,
            'quantity': 150,
            'category': 'Sports',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1598289431512-b97b0917affc?w=400&h=400&fit=crop',
        },
        
        # Books
        {
            'name': 'The Minimalist Home',
            'description': 'Guide to decluttering and simplifying your living space for a more peaceful life.',
            'price': 18.99,
            'compare_price': 24.99,
            'quantity': 40,
            'category': 'Books',
            'is_featured': False,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=400&h=400&fit=crop',
        },
        {
            'name': 'Sustainable Living Guide',
            'description': 'Practical tips for reducing your environmental footprint and living a more eco-friendly lifestyle.',
            'price': 22.99,
            'compare_price': None,
            'quantity': 35,
            'category': 'Books',
            'is_featured': True,
            'status': 'active',
            'featured_image': 'https://images.unsplash.com/photo-1543002588-bfa74002ed7e?w=400&h=400&fit=crop',
        },
    ]
    
    # Create a category lookup dict
    category_map = {cat.name: cat for cat in categories}
    
    products_created = 0
    for prod_data in products_data:
        category_name = prod_data.pop('category')
        category = category_map.get(category_name)
        
        if not category:
            print(f"  Skipping {prod_data['name']}: Category not found")
            continue
        
        # Generate unique slug
        base_slug = slugify(prod_data['name'])
        slug = base_slug
        counter = 1
        while Product.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1
        
        # Generate SKU
        sku = f"SKU-{random.randint(10000, 99999)}"
        while Product.objects.filter(sku=sku).exists():
            sku = f"SKU-{random.randint(10000, 99999)}"
        
        product, created = Product.objects.get_or_create(
            slug=slug,
            defaults={
                'name': prod_data['name'],
                'description': prod_data['description'],
                'short_description': prod_data['description'][:100] + '...',
                'price': prod_data['price'],
                'compare_price': prod_data['compare_price'],
                'sku': sku,
                'quantity': prod_data['quantity'],
                'category': category,
                'is_featured': prod_data['is_featured'],
                'status': prod_data['status'],
                'featured_image': prod_data['featured_image'],
                'track_quantity': True,
                'allow_oversell': False,
            }
        )
        
        if created:
            products_created += 1
            print(f"✓ Created product: {product.name} (${product.price})")
        else:
            print(f"  Product already exists: {product.name}")
    
    return products_created


def main():
    """Main function to seed database."""
    print("=" * 50)
    print("EcoShop Database Seeder")
    print("=" * 50)
    print()
    
    # Create categories
    print("Creating categories...")
    categories = create_categories()
    print()
    
    # Create products
    print("Creating products...")
    products_count = create_products(categories)
    print()
    
    # Summary
    print("=" * 50)
    print("Seeding Complete!")
    print("=" * 50)
    print(f"Categories: {len(categories)}")
    print(f"New products created: {products_count}")
    print(f"Featured products: {Product.objects.filter(is_featured=True).count()}")
    print(f"Total products: {Product.objects.count()}")
    print()
    print("You can now view the products at:")
    print("- Frontend: http://localhost:5173")
    print("- API: http://127.0.0.1:8000/api/products/")


if __name__ == '__main__':
    main()
