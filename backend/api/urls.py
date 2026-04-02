from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from . import views

urlpatterns = [
    # Health Check
    path('health/', views.health_check, name='health-check'),
    path('mongodb-status/', views.mongodb_status, name='mongodb-status'),
    
    # Authentication
    path('auth/register/', views.RegisterView.as_view(), name='register'),
    path('auth/login/', views.CustomTokenObtainPairView.as_view(), name='login'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('auth/profile/', views.UserProfileView.as_view(), name='profile'),
    path('auth/profile/update/', views.UserProfileUpdateView.as_view(), name='profile-update'),
    path('auth/change-password/', views.ChangePasswordView.as_view(), name='change-password'),
    
    # Categories
    path('categories/', views.CategoryListView.as_view(), name='category-list'),
    path('categories/<slug:slug>/', views.CategoryDetailView.as_view(), name='category-detail'),
    
    # Products
    path('products/', views.ProductListView.as_view(), name='product-list'),
    path('products/featured/', views.FeaturedProductsView.as_view(), name='featured-products'),
    path('products/<slug:slug>/', views.ProductDetailView.as_view(), name='product-detail'),
    
    # Product Reviews
    path('products/<slug:slug>/reviews/', views.ProductReviewListView.as_view(), name='product-reviews'),
    path('products/<slug:slug>/reviews/create/', views.ReviewCreateView.as_view(), name='create-review'),
    
    # Addresses
    path('addresses/', views.AddressListCreateView.as_view(), name='address-list'),
    path('addresses/<int:pk>/', views.AddressDetailView.as_view(), name='address-detail'),
    
    # Orders
    path('orders/', views.OrderListView.as_view(), name='order-list'),
    path('orders/create/', views.OrderCreateView.as_view(), name='order-create'),
    path('orders/<int:pk>/', views.OrderDetailView.as_view(), name='order-detail'),
    
    # Cart
    path('cart/', views.CartView.as_view(), name='cart'),
    path('cart/items/add/', views.CartItemAddView.as_view(), name='cart-add'),
    path('cart/items/<int:item_id>/', views.CartItemUpdateView.as_view(), name='cart-item-update'),
    path('cart/clear/', views.CartClearView.as_view(), name='cart-clear'),
    
    # Wishlist
    path('wishlist/', views.WishlistListView.as_view(), name='wishlist'),
    path('wishlist/add/', views.WishlistAddView.as_view(), name='wishlist-add'),
    path('wishlist/remove/<int:product_id>/', views.WishlistRemoveView.as_view(), name='wishlist-remove'),
    
    # Coupons
    path('coupons/validate/', views.CouponValidateView.as_view(), name='coupon-validate'),
    
    # Dashboard
    path('dashboard/stats/', views.DashboardStatsView.as_view(), name='dashboard-stats'),
    path('dashboard/recent-orders/', views.RecentOrdersView.as_view(), name='recent-orders'),
    
    # Admin
    path('admin/stats/', views.AdminStatsView.as_view(), name='admin-stats'),
    path('admin/products/', views.AdminProductListCreateView.as_view(), name='admin-products'),
    path('admin/products/<int:pk>/', views.AdminProductDetailView.as_view(), name='admin-product-detail'),
    path('admin/products/<int:pk>/toggle-featured/', views.AdminProductToggleFeaturedView.as_view(), name='admin-product-toggle-featured'),
    path('admin/categories/', views.AdminCategoryListCreateView.as_view(), name='admin-categories'),
    path('admin/categories/<int:pk>/', views.AdminCategoryDetailView.as_view(), name='admin-category-detail'),
]
