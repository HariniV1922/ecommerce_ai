import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { 
  ArrowRight, 
  ShoppingBag, 
  Truck, 
  Shield, 
  Headphones,
  Leaf,
  Recycle,
  Heart,
  Loader2
} from 'lucide-react';
import ProductCard from '../components/ProductCard.jsx';
import { productsAPI, categoriesAPI } from '../services/api.js';

const Landing = () => {
  const [featuredProducts, setFeaturedProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);

  // Fetch products and categories from API
  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true);
        const [productsRes, categoriesRes] = await Promise.all([
          productsAPI.getFeatured(),
          categoriesAPI.getCategories()
        ]);
        
        // Map API products to component format
        const products = productsRes.data.map(product => ({
          id: product.id,
          image: product.featured_image || 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop',
          title: product.name,
          price: parseFloat(product.price),
          originalPrice: product.compare_price ? parseFloat(product.compare_price) : null,
          rating: parseFloat(product.rating) || 4.5,
          reviews: product.review_count || 0,
          category: product.category_name || 'General',
          badge: product.discount_percentage > 0 
            ? { type: 'sale', text: `-${product.discount_percentage}%` }
            : product.is_featured 
              ? { type: 'new', text: 'New' }
              : null
        }));
        
        setFeaturedProducts(products);
        
        // Map API categories
        const cats = categoriesRes.data.slice(0, 4).map(cat => ({
          name: cat.name,
          image: cat.image || 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=300&h=300&fit=crop'
        }));
        
        // Fallback categories if API returns empty
        if (cats.length === 0) {
          setCategories([
            { name: 'Electronics', image: 'https://images.unsplash.com/photo-1498049860654-af1a5c5668ba?w=300&h=300&fit=crop' },
            { name: 'Fashion', image: 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=300&h=300&fit=crop' },
            { name: 'Home & Living', image: 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=300&h=300&fit=crop' },
            { name: 'Beauty', image: 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=300&h=300&fit=crop' },
          ]);
        } else {
          setCategories(cats);
        }
      } catch (err) {
        console.error('Failed to fetch data:', err);
        // Fallback data
        setFeaturedProducts([
          { id: 1, image: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&h=400&fit=crop', title: 'Eco-Friendly Running Shoes', price: 89.99, originalPrice: 129.99, rating: 4.8, reviews: 128, category: 'Footwear', badge: { type: 'sale', text: 'Sale' } },
          { id: 2, image: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=400&h=400&fit=crop', title: 'Bamboo Watch Collection', price: 149.99, rating: 4.9, reviews: 89, category: 'Accessories', badge: { type: 'new', text: 'New' } },
          { id: 3, image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=400&h=400&fit=crop', title: 'Sustainable Headphones', price: 199.99, originalPrice: 249.99, rating: 4.7, reviews: 256, category: 'Electronics', badge: { type: 'sale', text: '-20%' } },
        ]);
        setCategories([
          { name: 'Electronics', image: 'https://images.unsplash.com/photo-1498049860654-af1a5c5668ba?w=300&h=300&fit=crop' },
          { name: 'Fashion', image: 'https://images.unsplash.com/photo-1445205170230-053b83016050?w=300&h=300&fit=crop' },
          { name: 'Home & Living', image: 'https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=300&h=300&fit=crop' },
          { name: 'Beauty', image: 'https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=300&h=300&fit=crop' },
        ]);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  // Features data
  const features = [
    {
      icon: Truck,
      title: 'Free Shipping',
      description: 'Free shipping on all orders over $50'
    },
    {
      icon: Shield,
      title: 'Secure Payment',
      description: '100% secure payment methods'
    },
    {
      icon: Headphones,
      title: '24/7 Support',
      description: 'Round the clock customer support'
    },
    {
      icon: Leaf,
      title: 'Eco-Friendly',
      description: 'Sustainable & eco-friendly products'
    }
  ];

  return (
    <div className="landing-page">
      {/* Hero Section */}
      <section className="hero">
        <div className="hero-background">
          <div className="hero-gradient"></div>
          <div className="hero-pattern"></div>
        </div>
        
        <div className="container">
          <div className="hero-content">
            <motion.div
              initial={{ opacity: 0, y: 30 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.6 }}
              className="hero-text"
            >
              <motion.div
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: 0.2 }}
                className="hero-badge"
              >
                <Recycle size={16} />
                <span>Sustainable Shopping</span>
              </motion.div>
              
              <motion.h1
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.3 }}
              >
                Shop <span className="highlight">Eco-Friendly</span>
                <br />
                Live <span className="highlight">Sustainably</span>
              </motion.h1>
              
              <motion.p
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.4 }}
                className="hero-description"
              >
                Discover our curated collection of sustainable products that are good 
                for you and the planet. Join the movement towards a greener future.
              </motion.p>
              
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: 0.5 }}
                className="hero-buttons"
              >
                <Link to="/signup" className="btn btn-primary">
                  <ShoppingBag size={20} />
                  <span>Start Shopping</span>
                  <ArrowRight size={18} />
                </Link>
                <Link to="#products" className="btn btn-secondary">
                  <span>Explore Products</span>
                </Link>
              </motion.div>

              <motion.div
                initial={{ opacity: 0 }}
                animate={{ opacity: 1 }}
                transition={{ delay: 0.7 }}
                className="hero-stats"
              >
                <div className="stat">
                  <span className="stat-number">50K+</span>
                  <span className="stat-label">Happy Customers</span>
                </div>
                <div className="stat-divider"></div>
                <div className="stat">
                  <span className="stat-number">10K+</span>
                  <span className="stat-label">Products</span>
                </div>
                <div className="stat-divider"></div>
                <div className="stat">
                  <span className="stat-number">4.9</span>
                  <span className="stat-label">Rating</span>
                </div>
              </motion.div>
            </motion.div>

            <motion.div
              initial={{ opacity: 0, scale: 0.8 }}
              animate={{ opacity: 1, scale: 1 }}
              transition={{ duration: 0.8, delay: 0.3 }}
              className="hero-image"
            >
              <div className="hero-image-wrapper">
                <img 
                  src="https://images.unsplash.com/photo-1556906781-9a412961c28c?w=600&h=600&fit=crop" 
                  alt="Eco-friendly products"
                />
                <div className="floating-card card-1">
                  <Heart size={20} />
                  <span>100% Eco</span>
                </div>
                <div className="floating-card card-2">
                  <Leaf size={20} />
                  <span>Organic</span>
                </div>
              </div>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="features-section">
        <div className="container">
          <div className="features-grid">
            {features.map((feature, index) => (
              <motion.div
                key={feature.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: index * 0.1 }}
                className="feature-card"
              >
                <div className="feature-icon">
                  <feature.icon size={28} />
                </div>
                <h3>{feature.title}</h3>
                <p>{feature.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Categories Section */}
      <section className="categories-section">
        <div className="container">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="section-header"
          >
            <h2>Shop by Category</h2>
            <p>Browse our wide range of eco-friendly categories</p>
          </motion.div>

          <div className="categories-grid">
            {categories.map((category, index) => (
              <motion.div
                key={category.name}
                initial={{ opacity: 0, scale: 0.9 }}
                whileInView={{ opacity: 1, scale: 1 }}
                viewport={{ once: true }}
                transition={{ delay: index * 0.1 }}
                className="category-card"
              >
                <div className="category-image">
                  <img src={category.image} alt={category.name} />
                  <div className="category-overlay"></div>
                </div>
                <h3>{category.name}</h3>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Featured Products Section */}
      <section id="products" className="products-section">
        <div className="container">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="section-header"
          >
            <span className="section-badge">Featured</span>
            <h2>Popular Products</h2>
            <p>Handpicked eco-friendly products for sustainable living</p>
          </motion.div>

          {/* Loading State */}
          {loading && (
            <div className="products-loading">
              <Loader2 size={40} className="spin" />
              <p>Loading products...</p>
            </div>
          )}

          {/* Products Grid */}
          {!loading && (
            <div className="products-grid">
              {featuredProducts.map((product, index) => (
                <ProductCard key={product.id} product={product} index={index} />
              ))}
            </div>
          )}

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="section-cta"
          >
            <Link to="/signup" className="btn btn-outline">
              <span>View All Products</span>
              <ArrowRight size={18} />
            </Link>
          </motion.div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="cta-section">
        <div className="container">
          <motion.div
            initial={{ opacity: 0, y: 30 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
            className="cta-content"
          >
            <h2>Ready to Make a Difference?</h2>
            <p>
              Join thousands of eco-conscious shoppers and start your sustainable 
              journey today. Every purchase makes an impact.
            </p>
            <Link to="/signup" className="btn btn-primary">
              <span>Get Started Now</span>
              <ArrowRight size={20} />
            </Link>
          </motion.div>
        </div>
      </section>
    </div>
  );
};

export default Landing;
