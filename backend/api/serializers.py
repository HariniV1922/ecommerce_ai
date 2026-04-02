from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from django.utils.text import slugify

from .models import (
    Category, Product, ProductImage, ProductVariant,
    Address, Order, OrderItem, Review, Cart, CartItem,
    Wishlist, Coupon
)

User = get_user_model()


class UserSerializer(serializers.ModelSerializer):
    """
    Serializer for User model.
    """
    class Meta:
        model = User
        fields = ['id', 'email', 'name', 'phone', 'avatar', 'bio', 'is_staff', 'date_joined']
        read_only_fields = ['id', 'date_joined']


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration.
    """
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password]
    )
    password_confirm = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = User
        fields = ['email', 'name', 'password', 'password_confirm']
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError({
                "password_confirm": "Password fields didn't match."
            })
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class UserProfileUpdateSerializer(serializers.ModelSerializer):
    """
    Serializer for updating user profile.
    """
    class Meta:
        model = User
        fields = ['name', 'phone', 'avatar', 'bio']


class ChangePasswordSerializer(serializers.Serializer):
    """
    Serializer for password change.
    """
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True, validators=[validate_password])
    new_password_confirm = serializers.CharField(required=True)
    
    def validate(self, attrs):
        if attrs['new_password'] != attrs['new_password_confirm']:
            raise serializers.ValidationError({
                "new_password_confirm": "New password fields didn't match."
            })
        return attrs


class CategorySerializer(serializers.ModelSerializer):
    """
    Serializer for Category model.
    """
    children = serializers.SerializerMethodField()
    product_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'image', 'parent', 
                  'children', 'product_count', 'is_active', 'created_at']
    
    def get_children(self, obj):
        """Get child categories."""
        if obj.children.exists():
            return CategorySerializer(obj.children.filter(is_active=True), many=True).data
        return []
    
    def get_product_count(self, obj):
        """Get product count for category."""
        return obj.products.filter(status='active').count()


class ProductImageSerializer(serializers.ModelSerializer):
    """
    Serializer for ProductImage model.
    """
    class Meta:
        model = ProductImage
        fields = ['id', 'image', 'alt_text', 'order']


class ProductVariantSerializer(serializers.ModelSerializer):
    """
    Serializer for ProductVariant model.
    """
    final_price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = ProductVariant
        fields = ['id', 'name', 'sku', 'price_adjustment', 'final_price', 'quantity', 'is_active']


class ProductListSerializer(serializers.ModelSerializer):
    """
    Simplified serializer for product listings.
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    discount_percentage = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'price', 'compare_price', 'discount_percentage',
            'featured_image', 'category', 'category_name', 'rating', 'review_count',
            'status', 'is_featured', 'in_stock', 'created_at'
        ]


class ProductDetailSerializer(serializers.ModelSerializer):
    """
    Detailed serializer for product.
    """
    category = CategorySerializer(read_only=True)
    images = ProductImageSerializer(many=True, read_only=True)
    variants = ProductVariantSerializer(many=True, read_only=True)
    discount_percentage = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'price', 'compare_price', 'discount_percentage', 'cost_per_item',
            'sku', 'barcode', 'quantity', 'track_quantity', 'allow_oversell',
            'category', 'featured_image', 'images', 'variants',
            'meta_title', 'meta_description', 'tags',
            'status', 'is_featured', 'in_stock',
            'rating', 'review_count',
            'created_at', 'updated_at'
        ]


class AddressSerializer(serializers.ModelSerializer):
    """
    Serializer for Address model.
    """
    full_name = serializers.CharField(source='__str__', read_only=True)
    
    class Meta:
        model = Address
        fields = [
            'id', 'address_type', 'first_name', 'last_name', 'company',
            'address_line_1', 'address_line_2', 'city', 'state',
            'postal_code', 'country', 'phone', 'is_default',
            'full_name', 'created_at'
        ]
        read_only_fields = ['created_at']


class OrderItemSerializer(serializers.ModelSerializer):
    """
    Serializer for OrderItem model.
    """
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    product_image = serializers.CharField(source='product.featured_image.url', read_only=True)
    
    class Meta:
        model = OrderItem
        fields = ['id', 'product', 'product_name', 'product_sku', 'product_image',
                  'price', 'quantity', 'subtotal']


class OrderSerializer(serializers.ModelSerializer):
    """
    Serializer for Order model.
    """
    items = OrderItemSerializer(many=True, read_only=True)
    user_email = serializers.CharField(source='user.email', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'order_number', 'user', 'user_email', 'status', 'payment_status',
            'subtotal', 'tax', 'shipping_cost', 'discount', 'total',
            'shipping_address', 'shipping_name', 'shipping_phone',
            'billing_address', 'billing_name',
            'payment_method', 'tracking_number', 'notes',
            'items', 'created_at', 'updated_at'
        ]
        read_only_fields = ['order_number', 'total', 'created_at', 'updated_at']


class OrderCreateSerializer(serializers.Serializer):
    """
    Serializer for creating orders.
    """
    shipping_address_id = serializers.IntegerField()
    billing_address_id = serializers.IntegerField(required=False, allow_null=True)
    payment_method = serializers.CharField(max_length=50)
    coupon_code = serializers.CharField(max_length=50, required=False, allow_blank=True)
    notes = serializers.CharField(required=False, allow_blank=True)
    
    def validate_shipping_address_id(self, value):
        user = self.context['request'].user
        try:
            Address.objects.get(id=value, user=user, address_type='shipping')
        except Address.DoesNotExist:
            raise serializers.ValidationError("Invalid shipping address.")
        return value
    
    def validate_coupon_code(self, value):
        if value:
            try:
                coupon = Coupon.objects.get(code=value.upper())
                if not coupon.is_valid:
                    raise serializers.ValidationError("This coupon is not valid.")
                return value.upper()
            except Coupon.DoesNotExist:
                raise serializers.ValidationError("Invalid coupon code.")
        return value


class ReviewSerializer(serializers.ModelSerializer):
    """
    Serializer for Review model.
    """
    user_name = serializers.CharField(source='user.name', read_only=True)
    user_avatar = serializers.CharField(source='user.avatar.url', read_only=True)
    
    class Meta:
        model = Review
        fields = [
            'id', 'product', 'user', 'user_name', 'user_avatar',
            'rating', 'title', 'comment', 'is_verified_purchase',
            'is_approved', 'created_at', 'updated_at'
        ]
        read_only_fields = ['user', 'is_verified_purchase', 'is_approved', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        validated_data['user'] = self.context['request'].user
        return super().create(validated_data)


class CartItemSerializer(serializers.ModelSerializer):
    """
    Serializer for CartItem model.
    """
    product = ProductListSerializer(read_only=True)
    variant = ProductVariantSerializer(read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = CartItem
        fields = ['id', 'product', 'variant', 'quantity', 'subtotal', 'added_at']


class CartSerializer(serializers.ModelSerializer):
    """
    Serializer for Cart model.
    """
    items = CartItemSerializer(many=True, read_only=True)
    total_items = serializers.IntegerField(read_only=True)
    subtotal = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    class Meta:
        model = Cart
        fields = ['id', 'items', 'total_items', 'subtotal', 'created_at', 'updated_at']


class CartItemCreateSerializer(serializers.Serializer):
    """
    Serializer for adding items to cart.
    """
    product_id = serializers.IntegerField()
    variant_id = serializers.IntegerField(required=False, allow_null=True)
    quantity = serializers.IntegerField(min_value=1, default=1)
    
    def validate_product_id(self, value):
        try:
            product = Product.objects.get(id=value, status='active')
            if not product.in_stock:
                raise serializers.ValidationError("This product is out of stock.")
            return value
        except Product.DoesNotExist:
            raise serializers.ValidationError("Product not found.")
    
    def validate_variant_id(self, value):
        if value:
            try:
                variant = ProductVariant.objects.get(id=value, is_active=True)
                if variant.quantity <= 0:
                    raise serializers.ValidationError("This variant is out of stock.")
                return value
            except ProductVariant.DoesNotExist:
                raise serializers.ValidationError("Variant not found.")
        return value


class CartItemUpdateSerializer(serializers.Serializer):
    """
    Serializer for updating cart item quantity.
    """
    quantity = serializers.IntegerField(min_value=0)


class WishlistSerializer(serializers.ModelSerializer):
    """
    Serializer for Wishlist model.
    """
    product = ProductListSerializer(read_only=True)
    
    class Meta:
        model = Wishlist
        fields = ['id', 'product', 'added_at']


class WishlistCreateSerializer(serializers.Serializer):
    """
    Serializer for adding items to wishlist.
    """
    product_id = serializers.IntegerField()
    
    def validate_product_id(self, value):
        try:
            Product.objects.get(id=value, status='active')
            return value
        except Product.DoesNotExist:
            raise serializers.ValidationError("Product not found.")


class CouponSerializer(serializers.ModelSerializer):
    """
    Serializer for Coupon model.
    """
    is_valid = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = Coupon
        fields = [
            'id', 'code', 'description', 'discount_type', 'discount_value',
            'minimum_order_amount', 'maximum_discount', 'usage_limit',
            'is_active', 'valid_from', 'valid_until', 'is_valid'
        ]


class CouponApplySerializer(serializers.Serializer):
    """
    Serializer for applying coupon.
    """
    code = serializers.CharField(max_length=50)
    order_amount = serializers.DecimalField(max_digits=10, decimal_places=2, required=False)
    
    def validate_code(self, value):
        try:
            coupon = Coupon.objects.get(code=value.upper())
            if not coupon.is_valid:
                raise serializers.ValidationError("This coupon is not valid.")
            return value.upper()
        except Coupon.DoesNotExist:
            raise serializers.ValidationError("Invalid coupon code.")


# Dashboard Serializers
class DashboardStatsSerializer(serializers.Serializer):
    """
    Serializer for dashboard statistics.
    """
    total_orders = serializers.IntegerField()
    total_spent = serializers.DecimalField(max_digits=12, decimal_places=2)
    wishlist_count = serializers.IntegerField()
    pending_orders = serializers.IntegerField()


class RecentOrderSerializer(serializers.ModelSerializer):
    """
    Simplified serializer for recent orders.
    """
    items_count = serializers.IntegerField(source='items.count', read_only=True)
    
    class Meta:
        model = Order
        fields = ['id', 'order_number', 'status', 'total', 'items_count', 'created_at']


# Admin Serializers
class AdminProductSerializer(serializers.ModelSerializer):
    """
    Serializer for admin product management.
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    discount_percentage = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'description', 'short_description',
            'price', 'compare_price', 'discount_percentage', 'cost_per_item',
            'sku', 'barcode', 'quantity', 'track_quantity', 'allow_oversell',
            'category', 'category_name', 'featured_image',
            'meta_title', 'meta_description', 'tags',
            'status', 'is_featured', 'rating', 'review_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['slug', 'rating', 'review_count', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Auto-generate slug from name
        if 'name' in validated_data:
            base_slug = slugify(validated_data['name'])
            slug = base_slug
            counter = 1
            while Product.objects.filter(slug=slug).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            validated_data['slug'] = slug
        
        # Auto-generate SKU if not provided
        if not validated_data.get('sku'):
            import random
            import string
            validated_data['sku'] = 'SKU-' + ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))
        
        return super().create(validated_data)
    
    def validate(self, data):
        # Validate price is positive
        if 'price' in data and data['price'] <= 0:
            raise serializers.ValidationError({"price": "Price must be greater than 0."})
        
        # Validate quantity is non-negative
        if 'quantity' in data and data['quantity'] < 0:
            raise serializers.ValidationError({"quantity": "Quantity cannot be negative."})
        
        return data


class AdminProductListSerializer(serializers.ModelSerializer):
    """
    Simplified serializer for admin product list.
    """
    category_name = serializers.CharField(source='category.name', read_only=True)
    discount_percentage = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'name', 'slug', 'price', 'compare_price', 'discount_percentage',
            'featured_image', 'category', 'category_name', 'quantity',
            'status', 'is_featured', 'rating', 'review_count', 'created_at'
        ]


class AdminCategorySerializer(serializers.ModelSerializer):
    """
    Serializer for admin category management.
    """
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'is_active', 'created_at']
        read_only_fields = ['slug', 'created_at']
