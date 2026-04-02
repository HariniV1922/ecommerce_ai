from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from django.db import transaction, models
from django.utils import timezone
from django.shortcuts import get_object_or_404

from .models import (
    Category, Product, ProductVariant, Address, Order, OrderItem,
    Review, Cart, CartItem, Wishlist, Coupon
)
from .serializers import (
    UserSerializer, UserRegistrationSerializer, UserProfileUpdateSerializer,
    ChangePasswordSerializer, CategorySerializer, ProductListSerializer,
    ProductDetailSerializer, AddressSerializer, OrderSerializer,
    OrderCreateSerializer, ReviewSerializer, CartSerializer,
    CartItemCreateSerializer, CartItemUpdateSerializer, WishlistSerializer,
    WishlistCreateSerializer, CouponSerializer, CouponApplySerializer,
    DashboardStatsSerializer, RecentOrderSerializer,
    AdminProductSerializer, AdminProductListSerializer, AdminCategorySerializer
)

User = get_user_model()


# ====================
# Authentication Views
# ====================

class CustomTokenObtainPairView(TokenObtainPairView):
    """
    Custom JWT token view that returns user data along with tokens.
    """
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        
        if response.status_code == 200:
            # Get user data
            user = User.objects.get(email=request.data.get('email'))
            user_data = UserSerializer(user).data
            response.data['user'] = user_data
        
        return response


class RegisterView(generics.CreateAPIView):
    """
    User registration view.
    """
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        # Generate tokens
        refresh = RefreshToken.for_user(user)
        
        return Response({
            'user': UserSerializer(user).data,
            'refresh': str(refresh),
            'access': str(refresh.access_token),
        }, status=status.HTTP_201_CREATED)


class UserProfileView(generics.RetrieveUpdateAPIView):
    """
    Get or update user profile.
    """
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user


class UserProfileUpdateView(generics.UpdateAPIView):
    """
    Update user profile (partial update).
    """
    serializer_class = UserProfileUpdateSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user


class ChangePasswordView(APIView):
    """
    Change user password.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = ChangePasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        
        # Check old password
        if not user.check_password(serializer.validated_data['old_password']):
            return Response(
                {'old_password': ['Wrong password.']},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Set new password
        user.set_password(serializer.validated_data['new_password'])
        user.save()
        
        return Response({'message': 'Password changed successfully.'})


# ====================
# Category Views
# ====================

class CategoryListView(generics.ListAPIView):
    """
    List all active categories.
    """
    queryset = Category.objects.filter(is_active=True, parent=None)
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


class CategoryDetailView(generics.RetrieveAPIView):
    """
    Get category details with products.
    """
    queryset = Category.objects.filter(is_active=True)
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


# ====================
# Product Views
# ====================

class ProductListView(generics.ListAPIView):
    """
    List products with filtering and search.
    """
    serializer_class = ProductListSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        queryset = Product.objects.filter(status='active')
        
        # Filter by category
        category_slug = self.request.query_params.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        
        # Filter by featured
        featured = self.request.query_params.get('featured')
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)
        
        # Filter by price range
        min_price = self.request.query_params.get('min_price')
        max_price = self.request.query_params.get('max_price')
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)
        
        # Search
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        
        # Sorting
        sort = self.request.query_params.get('sort', '-created_at')
        if sort == 'price_low':
            queryset = queryset.order_by('price')
        elif sort == 'price_high':
            queryset = queryset.order_by('-price')
        elif sort == 'rating':
            queryset = queryset.order_by('-rating')
        elif sort == 'name':
            queryset = queryset.order_by('name')
        else:
            queryset = queryset.order_by('-created_at')
        
        return queryset


class ProductDetailView(generics.RetrieveAPIView):
    """
    Get product details.
    """
    queryset = Product.objects.filter(status='active')
    serializer_class = ProductDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = 'slug'


class FeaturedProductsView(generics.ListAPIView):
    """
    Get featured products.
    """
    serializer_class = ProductListSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        return Product.objects.filter(status='active', is_featured=True)[:8]


# ====================
# Address Views
# ====================

class AddressListCreateView(generics.ListCreateAPIView):
    """
    List or create addresses.
    """
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class AddressDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Get, update or delete address.
    """
    serializer_class = AddressSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Address.objects.filter(user=self.request.user)


# ====================
# Order Views
# ====================

class OrderListView(generics.ListAPIView):
    """
    List user's orders.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class OrderDetailView(generics.RetrieveAPIView):
    """
    Get order details.
    """
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)


class OrderCreateView(APIView):
    """
    Create new order from cart.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    @transaction.atomic
    def post(self, request):
        serializer = OrderCreateSerializer(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        
        user = request.user
        
        # Get user's cart
        try:
            cart = Cart.objects.get(user=user)
            cart_items = cart.items.all()
        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart is empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if not cart_items.exists():
            return Response(
                {'error': 'Cart is empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get shipping address
        shipping_address = get_object_or_404(
            Address,
            id=serializer.validated_data['shipping_address_id'],
            user=user
        )
        
        # Get billing address (use shipping if not provided)
        billing_address_id = serializer.validated_data.get('billing_address_id')
        if billing_address_id:
            billing_address = get_object_or_404(
                Address,
                id=billing_address_id,
                user=user
            )
        else:
            billing_address = shipping_address
        
        # Calculate totals
        subtotal = cart.subtotal
        
        # Apply coupon if provided
        discount = 0
        coupon_code = serializer.validated_data.get('coupon_code')
        if coupon_code:
            coupon = Coupon.objects.get(code=coupon_code)
            if subtotal >= coupon.minimum_order_amount:
                if coupon.discount_type == 'percentage':
                    discount = subtotal * (coupon.discount_value / 100)
                    if coupon.maximum_discount:
                        discount = min(discount, coupon.maximum_discount)
                else:
                    discount = coupon.discount_value
                coupon.usage_count += 1
                coupon.save()
        
        # Calculate tax and shipping (simplified)
        tax = subtotal * 0.08  # 8% tax
        shipping_cost = 0 if subtotal > 50 else 10  # Free shipping over $50
        
        # Create order
        order = Order.objects.create(
            user=user,
            subtotal=subtotal,
            tax=tax,
            shipping_cost=shipping_cost,
            discount=discount,
            shipping_address=f"{shipping_address.address_line_1}, {shipping_address.address_line_2 or ''}, {shipping_address.city}, {shipping_address.state} {shipping_address.postal_code}, {shipping_address.country}",
            shipping_name=f"{shipping_address.first_name} {shipping_address.last_name}",
            shipping_phone=shipping_address.phone,
            billing_address=f"{billing_address.address_line_1}, {billing_address.address_line_2 or ''}, {billing_address.city}, {billing_address.state} {billing_address.postal_code}, {billing_address.country}",
            billing_name=f"{billing_address.first_name} {billing_address.last_name}",
            payment_method=serializer.validated_data['payment_method'],
            notes=serializer.validated_data.get('notes', ''),
        )
        
        # Create order items
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=cart_item.product,
                variant=cart_item.variant,
                product_name=cart_item.product.name,
                product_sku=cart_item.variant.sku if cart_item.variant else cart_item.product.sku,
                price=cart_item.variant.final_price if cart_item.variant else cart_item.product.price,
                quantity=cart_item.quantity,
            )
            
            # Update product quantity
            if cart_item.variant:
                cart_item.variant.quantity -= cart_item.quantity
                cart_item.variant.save()
            else:
                cart_item.product.quantity -= cart_item.quantity
                cart_item.product.save()
        
        # Clear cart
        cart.items.all().delete()
        
        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )


# ====================
# Review Views
# ====================

class ProductReviewListView(generics.ListAPIView):
    """
    List reviews for a product.
    """
    serializer_class = ReviewSerializer
    permission_classes = [permissions.AllowAny]
    
    def get_queryset(self):
        product_slug = self.kwargs.get('slug')
        return Review.objects.filter(
            product__slug=product_slug,
            is_approved=True
        )


class ReviewCreateView(generics.CreateAPIView):
    """
    Create a review for a product.
    """
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def perform_create(self, serializer):
        product = get_object_or_404(Product, slug=self.kwargs.get('slug'))
        
        # Check if user has purchased the product
        has_purchased = OrderItem.objects.filter(
            order__user=self.request.user,
            product=product,
            order__status='delivered'
        ).exists()
        
        serializer.save(
            product=product,
            is_verified_purchase=has_purchased
        )
        
        # Update product rating
        self.update_product_rating(product)
    
    def update_product_rating(self, product):
        reviews = Review.objects.filter(product=product, is_approved=True)
        if reviews.exists():
            avg_rating = reviews.aggregate(models.Avg('rating'))['rating__avg']
            product.rating = round(avg_rating, 2)
            product.review_count = reviews.count()
            product.save()


# ====================
# Cart Views
# ====================

class CartView(APIView):
    """
    Get or create user's cart.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        cart, created = Cart.objects.get_or_create(user=request.user)
        serializer = CartSerializer(cart)
        return Response(serializer.data)


class CartItemAddView(APIView):
    """
    Add item to cart.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = CartItemCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        cart, _ = Cart.objects.get_or_create(user=request.user)
        
        product_id = serializer.validated_data['product_id']
        variant_id = serializer.validated_data.get('variant_id')
        quantity = serializer.validated_data['quantity']
        
        product = get_object_or_404(Product, id=product_id)
        variant = get_object_or_404(ProductVariant, id=variant_id) if variant_id else None
        
        # Check if item already exists in cart
        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            product=product,
            variant=variant,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            cart_item.save()
        
        return Response(
            CartSerializer(cart).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK
        )


class CartItemUpdateView(APIView):
    """
    Update cart item quantity.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def patch(self, request, item_id):
        cart = get_object_or_404(Cart, user=request.user)
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        
        serializer = CartItemUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        quantity = serializer.validated_data['quantity']
        
        if quantity == 0:
            cart_item.delete()
        else:
            cart_item.quantity = quantity
            cart_item.save()
        
        return Response(CartSerializer(cart).data)
    
    def delete(self, request, item_id):
        cart = get_object_or_404(Cart, user=request.user)
        cart_item = get_object_or_404(CartItem, id=item_id, cart=cart)
        cart_item.delete()
        
        return Response(CartSerializer(cart).data)


class CartClearView(APIView):
    """
    Clear all items from cart.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def delete(self, request):
        cart = get_object_or_404(Cart, user=request.user)
        cart.items.all().delete()
        
        return Response(CartSerializer(cart).data)


# ====================
# Wishlist Views
# ====================

class WishlistListView(generics.ListAPIView):
    """
    List user's wishlist.
    """
    serializer_class = WishlistSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Wishlist.objects.filter(user=self.request.user)


class WishlistAddView(APIView):
    """
    Add product to wishlist.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = WishlistCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        product = get_object_or_404(
            Product,
            id=serializer.validated_data['product_id']
        )
        
        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )
        
        return Response(
            WishlistSerializer(wishlist_item).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK
        )


class WishlistRemoveView(APIView):
    """
    Remove product from wishlist.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def delete(self, request, product_id):
        wishlist_item = get_object_or_404(
            Wishlist,
            user=request.user,
            product_id=product_id
        )
        wishlist_item.delete()
        
        return Response({'message': 'Removed from wishlist.'})


# ====================
# Coupon Views
# ====================

class CouponValidateView(APIView):
    """
    Validate and apply coupon.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        serializer = CouponApplySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        coupon = Coupon.objects.get(code=serializer.validated_data['code'])
        order_amount = serializer.validated_data.get('order_amount', 0)
        
        # Check minimum order amount
        if order_amount < coupon.minimum_order_amount:
            return Response({
                'error': f'Minimum order amount of ${coupon.minimum_order_amount} required.'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Calculate discount
        if coupon.discount_type == 'percentage':
            discount = order_amount * (coupon.discount_value / 100)
            if coupon.maximum_discount:
                discount = min(discount, coupon.maximum_discount)
        else:
            discount = min(coupon.discount_value, order_amount)
        
        return Response({
            'coupon': CouponSerializer(coupon).data,
            'discount': discount,
            'final_amount': order_amount - discount
        })


# ====================
# Dashboard Views
# ====================

class DashboardStatsView(APIView):
    """
    Get dashboard statistics for user.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        user = request.user
        
        # Calculate stats
        total_orders = Order.objects.filter(user=user).count()
        total_spent = Order.objects.filter(
            user=user,
            payment_status='paid'
        ).aggregate(total=models.Sum('total'))['total'] or 0
        wishlist_count = Wishlist.objects.filter(user=user).count()
        pending_orders = Order.objects.filter(
            user=user,
            status__in=['pending', 'processing']
        ).count()
        
        data = {
            'total_orders': total_orders,
            'total_spent': total_spent,
            'wishlist_count': wishlist_count,
            'pending_orders': pending_orders,
        }
        
        serializer = DashboardStatsSerializer(data)
        return Response(serializer.data)


class RecentOrdersView(generics.ListAPIView):
    """
    Get recent orders for dashboard.
    """
    serializer_class = RecentOrderSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)[:5]


# ====================
# Health Check
# ====================

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def health_check(request):
    """
    API health check endpoint.
    """
    return Response({
        'status': 'healthy',
        'timestamp': timezone.now(),
        'version': '1.0.0'
    })


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def mongodb_status(request):
    """
    MongoDB connection status endpoint.
    """
    from .mongodb_client import test_connection, mongodb
    
    result = test_connection()
    
    if result['status'] == 'connected':
        return Response({
            'status': 'connected',
            'database': result['database'],
            'collections': result['collections'],
            'message': 'MongoDB is connected and ready'
        })
    else:
        return Response({
            'status': 'disconnected',
            'error': result['message'],
            'message': 'MongoDB connection failed. Make sure MongoDB is installed and running.'
        }, status=503)


# ====================
# Admin Views
# ====================

class IsAdminUser(permissions.BasePermission):
    """
    Custom permission to only allow admin users.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_staff


class AdminProductListCreateView(generics.ListCreateAPIView):
    """
    List all products or create new product (Admin only).
    """
    serializer_class = AdminProductListSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    
    def get_queryset(self):
        queryset = Product.objects.all().order_by('-created_at')
        
        # Filter by status
        status = self.request.query_params.get('status')
        if status:
            queryset = queryset.filter(status=status)
        
        # Filter by featured
        featured = self.request.query_params.get('featured')
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)
        elif featured == 'false':
            queryset = queryset.filter(is_featured=False)
        
        # Search
        search = self.request.query_params.get('search')
        if search:
            queryset = queryset.filter(name__icontains=search)
        
        return queryset
    
    def create(self, request, *args, **kwargs):
        serializer = AdminProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            AdminProductSerializer(serializer.instance).data,
            status=status.HTTP_201_CREATED,
            headers=headers
        )


class AdminProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Get, update or delete a product (Admin only).
    """
    queryset = Product.objects.all()
    serializer_class = AdminProductSerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    lookup_field = 'pk'
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(AdminProductSerializer(instance).data)


class AdminProductToggleFeaturedView(APIView):
    """
    Toggle featured status of a product (Admin only).
    """
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    
    def post(self, request, pk):
        product = get_object_or_404(Product, pk=pk)
        product.is_featured = not product.is_featured
        product.save()
        return Response({
            'id': product.id,
            'name': product.name,
            'is_featured': product.is_featured,
            'message': f'Product "{product.name}" is now {"featured" if product.is_featured else "not featured"}.'
        })


class AdminCategoryListCreateView(generics.ListCreateAPIView):
    """
    List all categories or create new category (Admin only).
    """
    queryset = Category.objects.all().order_by('name')
    serializer_class = AdminCategorySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]


class AdminCategoryDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Get, update or delete a category (Admin only).
    """
    queryset = Category.objects.all()
    serializer_class = AdminCategorySerializer
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    lookup_field = 'pk'


class AdminStatsView(APIView):
    """
    Get admin dashboard statistics.
    """
    permission_classes = [permissions.IsAuthenticated, IsAdminUser]
    
    def get(self, request):
        total_products = Product.objects.count()
        active_products = Product.objects.filter(status='active').count()
        featured_products = Product.objects.filter(is_featured=True).count()
        total_orders = Order.objects.count()
        total_users = User.objects.filter(is_active=True).count()
        total_revenue = Order.objects.filter(
            payment_status='paid'
        ).aggregate(total=models.Sum('total'))['total'] or 0
        
        return Response({
            'total_products': total_products,
            'active_products': active_products,
            'featured_products': featured_products,
            'total_orders': total_orders,
            'total_users': total_users,
            'total_revenue': total_revenue
        })
