import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useAuth } from '../context/AuthContext.jsx';
import { dashboardAPI } from '../services/api.js';
import { 
  User, Package, Heart, MapPin, CreditCard, Settings,
  LogOut, ShoppingBag, TrendingUp, Award, Leaf,
  ArrowRight, Bell, Loader2
} from 'lucide-react';

const Dashboard = () => {
  const { user, logout } = useAuth();
  const [activeTab, setActiveTab] = useState('overview');
  const [stats, setStats] = useState(null);
  const [recentOrders, setRecentOrders] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        setLoading(true);
        const [statsRes, ordersRes] = await Promise.all([
          dashboardAPI.getStats(),
          dashboardAPI.getRecentOrders()
        ]);
        
        const apiStats = statsRes.data;
        setStats([
          { label: 'Total Orders', value: apiStats.total_orders.toString(), icon: Package, trend: '+3 this month', color: '#2E8B57' },
          { label: 'Wishlist Items', value: apiStats.wishlist_count.toString(), icon: Heart, trend: '2 on sale', color: '#e74c3c' },
          { label: 'Pending Orders', value: apiStats.pending_orders.toString(), icon: Leaf, trend: 'Active orders', color: '#27ae60' },
          { label: 'Total Spent', value: `$${apiStats.total_spent}`, icon: TrendingUp, trend: '+12% vs last month', color: '#3498db' },
        ]);
        
        const orders = ordersRes.data.map(order => ({
          id: order.order_number,
          product: order.items?.[0]?.product_name || 'Multiple items',
          date: new Date(order.created_at).toLocaleDateString(),
          status: order.status.charAt(0).toUpperCase() + order.status.slice(1),
          amount: parseFloat(order.total),
          image: order.items?.[0]?.product_image || 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=100&h=100&fit=crop'
        }));
        setRecentOrders(orders);
      } catch (err) {
        setStats([
          { label: 'Total Orders', value: '0', icon: Package, trend: 'No orders yet', color: '#2E8B57' },
          { label: 'Wishlist Items', value: '0', icon: Heart, trend: 'Empty wishlist', color: '#e74c3c' },
          { label: 'Pending Orders', value: '0', icon: Leaf, trend: 'No pending orders', color: '#27ae60' },
          { label: 'Total Spent', value: '$0', icon: TrendingUp, trend: 'Start shopping!', color: '#3498db' },
        ]);
        setRecentOrders([]);
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  const achievements = [
    { title: 'Eco Warrior', description: 'Made 10 sustainable purchases', icon: Award, unlocked: true },
    { title: 'Green Starter', description: 'Completed first eco-friendly order', icon: Leaf, unlocked: true },
    { title: 'Carbon Saver', description: 'Saved 50kg of CO2 emissions', icon: Leaf, unlocked: false },
  ];

  const sidebarItems = [
    { id: 'overview', label: 'Overview', icon: User },
    { id: 'orders', label: 'My Orders', icon: Package },
    { id: 'wishlist', label: 'Wishlist', icon: Heart },
    { id: 'addresses', label: 'Addresses', icon: MapPin },
    { id: 'payment', label: 'Payment Methods', icon: CreditCard },
    { id: 'settings', label: 'Settings', icon: Settings },
  ];

  const getStatusColor = (status) => {
    switch (status) {
      case 'Delivered': return '#27ae60';
      case 'Shipped': return '#3498db';
      case 'Processing': return '#f1c40f';
      default: return '#888';
    }
  };

  const renderStats = () => {
    if (!stats) return null;
    return stats.map((stat, index) => (
      <motion.div
        key={stat.label}
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ delay: 0.1 * index }}
        className="stat-card"
      >
        <div className="stat-icon" style={{ backgroundColor: `${stat.color}20`, color: stat.color }}>
          <stat.icon size={24} />
        </div>
        <div className="stat-info">
          <span className="stat-value">{stat.value}</span>
          <span className="stat-label">{stat.label}</span>
          <span className="stat-trend">{stat.trend}</span>
        </div>
      </motion.div>
    ));
  };

  const renderOrders = () => {
    if (recentOrders.length === 0) {
      return <p className="no-orders">No orders yet. Start shopping!</p>;
    }
    return recentOrders.map((order) => (
      <motion.div
        key={order.id}
        initial={{ opacity: 0, x: -20 }}
        animate={{ opacity: 1, x: 0 }}
        className="order-card"
      >
        <img src={order.image} alt={order.product} className="order-image" />
        <div className="order-details">
          <h4>{order.product}</h4>
          <span className="order-id">{order.id}</span>
          <span className="order-date">{order.date}</span>
        </div>
        <div className="order-status">
          <span 
            className="status-badge"
            style={{ backgroundColor: `${getStatusColor(order.status)}20`, color: getStatusColor(order.status) }}
          >
            {order.status}
          </span>
          <span className="order-amount">${order.amount.toFixed(2)}</span>
        </div>
      </motion.div>
    ));
  };

  const renderAchievements = () => {
    return achievements.map((achievement, index) => (
      <motion.div
        key={achievement.title}
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ delay: 0.1 * index }}
        className={`achievement-card ${achievement.unlocked ? 'unlocked' : 'locked'}`}
      >
        <div className="achievement-icon">
          <achievement.icon size={28} />
        </div>
        <div className="achievement-info">
          <h4>{achievement.title}</h4>
          <p>{achievement.description}</p>
        </div>
        {achievement.unlocked && <div className="achievement-badge">Unlocked</div>}
      </motion.div>
    ));
  };

  return (
    <div className="dashboard-page">
      <div className="container">
        <div className="dashboard-grid">
          <motion.aside
            initial={{ opacity: 0, x: -30 }}
            animate={{ opacity: 1, x: 0 }}
            transition={{ duration: 0.5 }}
            className="dashboard-sidebar"
          >
            <div className="sidebar-profile">
              <div className="profile-avatar">
                <User size={40} />
              </div>
              <div className="profile-info">
                <h3>{user?.name || 'User'}</h3>
                <p>{user?.email || 'user@example.com'}</p>
              </div>
            </div>

            <nav className="sidebar-nav">
              {sidebarItems.map((item) => (
                <button
                  key={item.id}
                  className={`sidebar-nav-item ${activeTab === item.id ? 'active' : ''}`}
                  onClick={() => setActiveTab(item.id)}
                >
                  <item.icon size={20} />
                  <span>{item.label}</span>
                </button>
              ))}
            </nav>

            <button className="sidebar-logout" onClick={logout}>
              <LogOut size={20} />
              <span>Logout</span>
            </button>
          </motion.aside>

          <motion.main
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="dashboard-main"
          >
            <div className="dashboard-welcome">
              <div>
                <h1>Welcome back, {user?.name?.split(' ')[0] || 'User'}!</h1>
                <p>Here is what is happening with your account today.</p>
              </div>
              <div className="welcome-actions">
                <button className="btn btn-secondary">
                  <Bell size={18} />
                </button>
                <Link to="/" className="btn btn-primary">
                  <ShoppingBag size={18} />
                  <span>Continue Shopping</span>
                </Link>
              </div>
            </div>

            {loading && (
              <div className="dashboard-loading">
                <Loader2 size={40} className="spin" />
                <p>Loading your dashboard...</p>
              </div>
            )}

            {!loading && stats && (
              <div className="stats-grid">
                {renderStats()}
              </div>
            )}

            {!loading && (
              <div className="dashboard-section">
                <div className="section-header-row">
                  <h2>Recent Orders</h2>
                  <Link to="#" className="view-all-link">
                    View All <ArrowRight size={16} />
                  </Link>
                </div>
                <div className="orders-list">
                  {renderOrders()}
                </div>
              </div>
            )}

            {!loading && (
              <div className="dashboard-section">
                <h2>Your Achievements</h2>
                <div className="achievements-grid">
                  {renderAchievements()}
                </div>
              </div>
            )}

            {!loading && (
              <div className="dashboard-section eco-impact">
                <div className="eco-content">
                  <div className="eco-icon">
                    <Leaf size={32} />
                  </div>
                  <div className="eco-info">
                    <h2>Your Eco Impact</h2>
                    <p>
                      By choosing eco-friendly products, you have helped reduce 
                      <strong> 45kg of CO2 emissions</strong> this year!
                    </p>
                    <div className="eco-progress">
                      <div className="progress-bar">
                        <div className="progress-fill" style={{ width: '75%' }}></div>
                      </div>
                      <span>75% to next milestone</span>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </motion.main>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
