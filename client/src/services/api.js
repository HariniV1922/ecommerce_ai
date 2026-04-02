import axios from 'axios';

// API Base URL
const API_URL = 'http://127.0.0.1:8000/api';

// Create axios instance
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor - Add auth token to requests
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('accessToken');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Response interceptor - Handle token refresh
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config;

    // If error is 401 and we haven't tried to refresh token yet
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      try {
        const refreshToken = localStorage.getItem('refreshToken');
        if (!refreshToken) {
          // No refresh token, logout user
          localStorage.removeItem('accessToken');
          localStorage.removeItem('refreshToken');
          localStorage.removeItem('userData');
          window.location.href = '/login';
          return Promise.reject(error);
        }

        // Try to refresh token
        const response = await axios.post(`${API_URL}/auth/refresh/`, {
          refresh: refreshToken,
        });

        const { access } = response.data;
        localStorage.setItem('accessToken', access);

        // Retry original request with new token
        originalRequest.headers.Authorization = `Bearer ${access}`;
        return api(originalRequest);
      } catch (refreshError) {
        // Refresh failed, logout user
        localStorage.removeItem('accessToken');
        localStorage.removeItem('refreshToken');
        localStorage.removeItem('userData');
        window.location.href = '/login';
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

// Auth API
export const authAPI = {
  // Register new user
  register: (userData) => api.post('/auth/register/', userData),
  
  // Login user
  login: (credentials) => api.post('/auth/login/', credentials),
  
  // Get user profile
  getProfile: () => api.get('/auth/profile/'),
  
  // Update user profile
  updateProfile: (data) => api.patch('/auth/profile/update/', data),
  
  // Change password
  changePassword: (data) => api.post('/auth/change-password/', data),
};

// Products API
export const productsAPI = {
  // Get all products with optional filters
  getProducts: (params = {}) => api.get('/products/', { params }),
  
  // Get featured products
  getFeatured: () => api.get('/products/featured/'),
  
  // Get single product by slug
  getProduct: (slug) => api.get(`/products/${slug}/`),
  
  // Get product reviews
  getReviews: (slug) => api.get(`/products/${slug}/reviews/`),
  
  // Create review
  createReview: (slug, data) => api.post(`/products/${slug}/reviews/create/`, data),
};

// Categories API
export const categoriesAPI = {
  // Get all categories
  getCategories: () => api.get('/categories/'),
  
  // Get single category
  getCategory: (slug) => api.get(`/categories/${slug}/`),
};

// Cart API
export const cartAPI = {
  // Get cart
  getCart: () => api.get('/cart/'),
  
  // Add item to cart
  addToCart: (data) => api.post('/cart/items/add/', data),
  
  // Update cart item quantity
  updateCartItem: (itemId, data) => api.patch(`/cart/items/${itemId}/`, data),
  
  // Remove item from cart
  removeFromCart: (itemId) => api.delete(`/cart/items/${itemId}/`),
  
  // Clear cart
  clearCart: () => api.delete('/cart/clear/'),
};

// Wishlist API
export const wishlistAPI = {
  // Get wishlist
  getWishlist: () => api.get('/wishlist/'),
  
  // Add to wishlist
  addToWishlist: (data) => api.post('/wishlist/add/', data),
  
  // Remove from wishlist
  removeFromWishlist: (productId) => api.delete(`/wishlist/remove/${productId}/`),
};

// Orders API
export const ordersAPI = {
  // Get all orders
  getOrders: () => api.get('/orders/'),
  
  // Get single order
  getOrder: (id) => api.get(`/orders/${id}/`),
  
  // Create order
  createOrder: (data) => api.post('/orders/create/', data),
};

// Addresses API
export const addressesAPI = {
  // Get all addresses
  getAddresses: () => api.get('/addresses/'),
  
  // Create address
  createAddress: (data) => api.post('/addresses/', data),
  
  // Update address
  updateAddress: (id, data) => api.patch(`/addresses/${id}/`, data),
  
  // Delete address
  deleteAddress: (id) => api.delete(`/addresses/${id}/`),
};

// Dashboard API
export const dashboardAPI = {
  // Get dashboard stats
  getStats: () => api.get('/dashboard/stats/'),
  
  // Get recent orders
  getRecentOrders: () => api.get('/dashboard/recent-orders/'),
};

// Coupons API
export const couponsAPI = {
  // Validate coupon
  validateCoupon: (data) => api.post('/coupons/validate/', data),
};

// Admin API
export const adminAPI = {
  // Get admin stats
  getStats: () => api.get('/admin/stats/'),
  
  // Products
  getProducts: (params = {}) => api.get('/admin/products/', { params }),
  getProduct: (id) => api.get(`/admin/products/${id}/`),
  createProduct: (data) => api.post('/admin/products/', data),
  updateProduct: (id, data) => api.patch(`/admin/products/${id}/`, data),
  deleteProduct: (id) => api.delete(`/admin/products/${id}/`),
  toggleFeatured: (id) => api.post(`/admin/products/${id}/toggle-featured/`),
  
  // Categories
  getCategories: () => api.get('/admin/categories/'),
  createCategory: (data) => api.post('/admin/categories/', data),
  updateCategory: (id, data) => api.patch(`/admin/categories/${id}/`, data),
  deleteCategory: (id) => api.delete(`/admin/categories/${id}/`),
};

export default api;
