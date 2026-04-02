import { Navigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext.jsx';
import { motion } from 'framer-motion';

/**
 * PublicRoute Component
 * 
 * This component wraps public routes like login/signup.
 * If the user is already logged in, they are redirected to the dashboard.
 * 
 * @param {Object} props
 * @param {React.ReactNode} props.children - The child components to render
 */
const PublicRoute = ({ children }) => {
  const { user, loading } = useAuth();

  // Show loading state while checking authentication
  if (loading) {
    return (
      <motion.div 
        className="loading-screen"
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        exit={{ opacity: 0 }}
      >
        <div className="loading-spinner"></div>
        <p>Loading...</p>
      </motion.div>
    );
  }

  // If user is already authenticated, redirect to dashboard
  if (user) {
    return <Navigate to="/dashboard" replace />;
  }

  // If user is not authenticated, render the public content (login/signup)
  return children;
};

export default PublicRoute;
