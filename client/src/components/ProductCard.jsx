import { useState } from 'react';
import { motion } from 'framer-motion';
import { ShoppingCart, Heart, Star, Eye } from 'lucide-react';

const ProductCard = ({ product, index = 0 }) => {
  const [isLiked, setIsLiked] = useState(false);
  const [isHovered, setIsHovered] = useState(false);

  const { 
    image, 
    title, 
    price, 
    originalPrice, 
    rating, 
    reviews,
    badge,
    category 
  } = product;

  const discount = originalPrice 
    ? Math.round(((originalPrice - price) / originalPrice) * 100) 
    : null;

  return (
    <motion.div
      initial={{ opacity: 0, y: 30 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ 
        duration: 0.5, 
        delay: index * 0.1,
        ease: [0.25, 0.1, 0.25, 1]
      }}
      className="product-card"
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      {/* Image Container */}
      <div className="product-image-wrapper">
        {/* Badge */}
        {badge && (
          <motion.span 
            className={`product-badge badge-${badge.type}`}
            initial={{ scale: 0 }}
            animate={{ scale: 1 }}
            transition={{ delay: 0.2 }}
          >
            {badge.text}
          </motion.span>
        )}

        {/* Wishlist Button */}
        <motion.button
          className={`wishlist-btn ${isLiked ? 'liked' : ''}`}
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.9 }}
          onClick={() => setIsLiked(!isLiked)}
          aria-label={isLiked ? 'Remove from wishlist' : 'Add to wishlist'}
        >
          <Heart 
            size={20} 
            fill={isLiked ? '#e74c3c' : 'none'} 
            color={isLiked ? '#e74c3c' : 'currentColor'}
          />
        </motion.button>

        {/* Product Image */}
        <div className="product-image">
          <img src={image} alt={title} loading="lazy" />
          
          {/* Quick View Overlay */}
          <motion.div 
            className="quick-view-overlay"
            initial={{ opacity: 0 }}
            animate={{ opacity: isHovered ? 1 : 0 }}
            transition={{ duration: 0.3 }}
          >
            <motion.button
              className="quick-view-btn"
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
            >
              <Eye size={18} />
              <span>Quick View</span>
            </motion.button>
          </motion.div>
        </div>
      </div>

      {/* Product Info */}
      <div className="product-info">
        {/* Category */}
        <span className="product-category">{category}</span>

        {/* Title */}
        <h3 className="product-title">{title}</h3>

        {/* Rating */}
        <div className="product-rating">
          <div className="stars">
            {[...Array(5)].map((_, i) => (
              <Star
                key={i}
                size={14}
                fill={i < Math.floor(rating) ? '#f1c40f' : 'none'}
                color={i < Math.floor(rating) ? '#f1c40f' : '#ddd'}
              />
            ))}
          </div>
          <span className="reviews">({reviews})</span>
        </div>

        {/* Price */}
        <div className="product-price">
          <span className="current-price">${price.toFixed(2)}</span>
          {originalPrice && (
            <>
              <span className="original-price">${originalPrice.toFixed(2)}</span>
              {discount && <span className="discount">-{discount}%</span>}
            </>
          )}
        </div>

        {/* Add to Cart Button */}
        <motion.button
          className="add-to-cart-btn"
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
        >
          <ShoppingCart size={18} />
          <span>Add to Cart</span>
        </motion.button>
      </div>
    </motion.div>
  );
};

export default ProductCard;
