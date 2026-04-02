import { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { motion } from 'framer-motion';
import { adminAPI } from '../../services/api.js';
import {
  Package,
  ShoppingBag,
  Users,
  TrendingUp,
  Star,
  ArrowRight,
  Loader2
} from 'lucide-react';

const AdminDashboard = () => {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await adminAPI.getStats();
        setStats(response.data);
      } catch (error) {
        console.error('Failed to fetch admin stats:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  const statCards = [
    {
      label: 'Total Products',
      value: stats?.total_products || 0,
      icon: Package,
      color: '#2E8B57',
      link: '/admin/products'
    },
    {
      label: 'Active Products',
      value: stats?.active_products || 0,
      icon: Star,
      color: '#3498db',
      link: '/admin/products'
    },
    {
      label: 'Featured Products',
      value: stats?.featured_products || 0,
      icon: TrendingUp,
      color: '#e74c3c',
      link: '/admin/products?featured=true'
    },
    {
      label: 'Total Orders',
      value: stats?.total_orders || 0,
      icon: ShoppingBag,
      color: '#9b59b6',
      link: '/admin/orders'
    },
    {
      label: 'Total Users',
      value: stats?.total_users || 0,
      icon: Users,
      color: '#f39c12',
      link: '/admin/users'
    },
    {
      label: 'Total Revenue',
      value: `$${stats?.total_revenue?.toFixed(2) || '0.00'}`,
      icon: TrendingUp,
      color: '#27ae60',
      link: '/admin/orders'
    },
  ];

  const quickActions = [
    { label: 'Add New Product', path: '/admin/products/new', color: '#2E8B57' },
    { label: 'Manage Categories', path: '/admin/categories', color: '#3498db' },
    { label: 'View Orders', path: '/admin/orders', color: '#9b59b6' },
  ];

  return (
    <div className="admin-dashboard">
      <div className="admin-page-header">
        <h1>Dashboard</h1>
        <p>Welcome to your admin dashboard</p>
      </div>

      {loading ? (
        <div className="admin-loading">
          <Loader2 size={40} className="spin" />
          <p>Loading dashboard...</p>
        </div>
      ) : (
        <>
          {/* Stats Grid */}
          <div className="admin-stats-grid">
            {statCards.map((stat, index) => (
              <motion.div
                key={stat.label}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
              >
                <Link to={stat.link} className="admin-stat-card">
                  <div
                    className="stat-icon"
                    style={{ backgroundColor: `${stat.color}20`, color: stat.color }}
                  >
                    <stat.icon size={24} />
                  </div>
                  <div className="stat-content">
                    <span className="stat-value">{stat.value}</span>
                    <span className="stat-label">{stat.label}</span>
                  </div>
                  <ArrowRight size={18} className="stat-arrow" />
                </Link>
              </motion.div>
            ))}
          </div>

          {/* Quick Actions */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.4 }}
            className="admin-quick-actions"
          >
            <h2>Quick Actions</h2>
            <div className="quick-actions-grid">
              {quickActions.map((action) => (
                <Link
                  key={action.path}
                  to={action.path}
                  className="quick-action-card"
                  style={{ borderLeftColor: action.color }}
                >
                  <span>{action.label}</span>
                  <ArrowRight size={18} />
                </Link>
              ))}
            </div>
          </motion.div>

          {/* Recent Activity Placeholder */}
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: 0.5 }}
            className="admin-recent-activity"
          >
            <h2>Recent Activity</h2>
            <div className="activity-placeholder">
              <p>Recent orders and activities will appear here</p>
            </div>
          </motion.div>
        </>
      )}
    </div>
  );
};

export default AdminDashboard;
