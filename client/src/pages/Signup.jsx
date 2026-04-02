import { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { motion } from 'framer-motion';
import { useAuth } from '../context/AuthContext.jsx';
import { 
  User, 
  Mail, 
  Lock, 
  Eye, 
  EyeOff, 
  ArrowRight,
  ShoppingBag,
  AlertCircle,
  CheckCircle2,
  Check
} from 'lucide-react';

const Signup = () => {
  const navigate = useNavigate();
  const { signup } = useAuth();
  
  // Form state
  const [formData, setFormData] = useState({
    name: '',
    email: '',
    password: '',
    confirmPassword: '',
    agreeTerms: false,
  });
  
  // UI state
  const [showPassword, setShowPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [touched, setTouched] = useState({});

  // Handle input changes
  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : value
    }));
    // Clear error when user starts typing
    if (error) setError('');
  };

  // Handle field blur for validation
  const handleBlur = (e) => {
    const { name } = e.target;
    setTouched(prev => ({
      ...prev,
      [name]: true
    }));
  };

  // Validate form
  const validateForm = () => {
    const errors = {};
    
    if (!formData.name.trim()) {
      errors.name = 'Full name is required';
    } else if (formData.name.trim().length < 2) {
      errors.name = 'Name must be at least 2 characters';
    }
    
    if (!formData.email) {
      errors.email = 'Email is required';
    } else if (!/\S+@\S+\.\S+/.test(formData.email)) {
      errors.email = 'Please enter a valid email';
    }
    
    if (!formData.password) {
      errors.password = 'Password is required';
    } else if (formData.password.length < 6) {
      errors.password = 'Password must be at least 6 characters';
    }
    
    if (!formData.confirmPassword) {
      errors.confirmPassword = 'Please confirm your password';
    } else if (formData.password !== formData.confirmPassword) {
      errors.confirmPassword = 'Passwords do not match';
    }
    
    if (!formData.agreeTerms) {
      errors.agreeTerms = 'You must agree to the terms';
    }
    
    return errors;
  };

  const validationErrors = validateForm();
  const isValid = Object.keys(validationErrors).length === 0;

  // Password strength indicator
  const getPasswordStrength = (password) => {
    let strength = 0;
    if (password.length >= 6) strength++;
    if (password.length >= 8) strength++;
    if (/[A-Z]/.test(password)) strength++;
    if (/[0-9]/.test(password)) strength++;
    if (/[^A-Za-z0-9]/.test(password)) strength++;
    return strength;
  };

  const passwordStrength = getPasswordStrength(formData.password);
  const strengthLabels = ['Very Weak', 'Weak', 'Fair', 'Good', 'Strong', 'Very Strong'];
  const strengthColors = ['#e74c3c', '#e67e22', '#f1c40f', '#2ecc71', '#27ae60', '#2E8B57'];

  // Handle form submission
  const handleSubmit = async (e) => {
    e.preventDefault();
    
    // Mark all fields as touched
    setTouched({ 
      name: true, 
      email: true, 
      password: true, 
      confirmPassword: true,
      agreeTerms: true 
    });
    
    if (!isValid) return;
    
    setIsLoading(true);
    setError('');
    
    try {
      await signup(formData.name, formData.email, formData.password);
      navigate('/dashboard');
    } catch (err) {
      setError(err.message || 'Registration failed. Please try again.');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="auth-page">
      <div className="auth-container">
        {/* Left Side - Image/Brand */}
        <motion.div 
          className="auth-brand"
          initial={{ opacity: 0, x: -50 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6 }}
        >
          <div className="brand-content">
            <Link to="/" className="brand-logo">
              <div className="logo-icon-large">
                <ShoppingBag size={48} />
              </div>
              <span className="logo-text-large">EcoShop</span>
            </Link>
            <h2>Join Our Community!</h2>
            <p>
              Create an account to start shopping sustainably and make a positive 
              impact on the environment.
            </p>
            <div className="brand-features">
              <div className="brand-feature">
                <CheckCircle2 size={20} />
                <span>Exclusive eco-friendly deals</span>
              </div>
              <div className="brand-feature">
                <CheckCircle2 size={20} />
                <span>Track your carbon footprint</span>
              </div>
              <div className="brand-feature">
                <CheckCircle2 size={20} />
                <span>Join eco-conscious community</span>
              </div>
            </div>
          </div>
          <div className="brand-image">
            <img 
              src="https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=500&h=600&fit=crop" 
              alt="Sustainable living"
            />
          </div>
        </motion.div>

        {/* Right Side - Form */}
        <motion.div 
          className="auth-form-wrapper"
          initial={{ opacity: 0, x: 50 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.6, delay: 0.2 }}
        >
          <div className="auth-form-container">
            <div className="auth-header">
              <h1>Create Account</h1>
              <p>Fill in your details to get started</p>
            </div>

            {/* Error Message */}
            {error && (
              <motion.div 
                className="auth-error"
                initial={{ opacity: 0, y: -10 }}
                animate={{ opacity: 1, y: 0 }}
              >
                <AlertCircle size={18} />
                <span>{error}</span>
              </motion.div>
            )}

            <form onSubmit={handleSubmit} className="auth-form">
              {/* Name Field */}
              <div className="form-group">
                <label htmlFor="name" className="form-label">
                  Full Name
                </label>
                <div className="form-input-wrapper">
                  <input
                    type="text"
                    id="name"
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    onBlur={handleBlur}
                    placeholder="Enter your full name"
                    className={`form-input ${touched.name && validationErrors.name ? 'error' : ''}`}
                    disabled={isLoading}
                  />
                  <User className="form-icon" size={20} />
                </div>
                {touched.name && validationErrors.name && (
                  <span className="form-error">{validationErrors.name}</span>
                )}
              </div>

              {/* Email Field */}
              <div className="form-group">
                <label htmlFor="email" className="form-label">
                  Email Address
                </label>
                <div className="form-input-wrapper">
                  <input
                    type="email"
                    id="email"
                    name="email"
                    value={formData.email}
                    onChange={handleChange}
                    onBlur={handleBlur}
                    placeholder="Enter your email"
                    className={`form-input ${touched.email && validationErrors.email ? 'error' : ''}`}
                    disabled={isLoading}
                  />
                  <Mail className="form-icon" size={20} />
                </div>
                {touched.email && validationErrors.email && (
                  <span className="form-error">{validationErrors.email}</span>
                )}
              </div>

              {/* Password Field */}
              <div className="form-group">
                <label htmlFor="password" className="form-label">
                  Password
                </label>
                <div className="form-input-wrapper">
                  <input
                    type={showPassword ? 'text' : 'password'}
                    id="password"
                    name="password"
                    value={formData.password}
                    onChange={handleChange}
                    onBlur={handleBlur}
                    placeholder="Create a password"
                    className={`form-input ${touched.password && validationErrors.password ? 'error' : ''}`}
                    disabled={isLoading}
                  />
                  <Lock className="form-icon" size={20} />
                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowPassword(!showPassword)}
                    tabIndex={-1}
                  >
                    {showPassword ? <EyeOff size={20} /> : <Eye size={20} />}
                  </button>
                </div>
                {formData.password && (
                  <div className="password-strength">
                    <div className="strength-bar">
                      {[...Array(5)].map((_, i) => (
                        <div
                          key={i}
                          className="strength-segment"
                          style={{
                            backgroundColor: i < passwordStrength ? strengthColors[passwordStrength - 1] : '#e0e0e0'
                          }}
                        />
                      ))}
                    </div>
                    <span style={{ color: strengthColors[passwordStrength - 1] || '#888' }}>
                      {strengthLabels[passwordStrength]}
                    </span>
                  </div>
                )}
                {touched.password && validationErrors.password && (
                  <span className="form-error">{validationErrors.password}</span>
                )}
              </div>

              {/* Confirm Password Field */}
              <div className="form-group">
                <label htmlFor="confirmPassword" className="form-label">
                  Confirm Password
                </label>
                <div className="form-input-wrapper">
                  <input
                    type={showConfirmPassword ? 'text' : 'password'}
                    id="confirmPassword"
                    name="confirmPassword"
                    value={formData.confirmPassword}
                    onChange={handleChange}
                    onBlur={handleBlur}
                    placeholder="Confirm your password"
                    className={`form-input ${touched.confirmPassword && validationErrors.confirmPassword ? 'error' : ''}`}
                    disabled={isLoading}
                  />
                  <Lock className="form-icon" size={20} />
                  <button
                    type="button"
                    className="password-toggle"
                    onClick={() => setShowConfirmPassword(!showConfirmPassword)}
                    tabIndex={-1}
                  >
                    {showConfirmPassword ? <EyeOff size={20} /> : <Eye size={20} />}
                  </button>
                </div>
                {formData.confirmPassword && formData.password === formData.confirmPassword && (
                  <span className="form-success">
                    <Check size={14} /> Passwords match
                  </span>
                )}
                {touched.confirmPassword && validationErrors.confirmPassword && (
                  <span className="form-error">{validationErrors.confirmPassword}</span>
                )}
              </div>

              {/* Terms Checkbox */}
              <div className="form-group">
                <label className={`terms-checkbox ${touched.agreeTerms && validationErrors.agreeTerms ? 'error' : ''}`}>
                  <input
                    type="checkbox"
                    name="agreeTerms"
                    checked={formData.agreeTerms}
                    onChange={handleChange}
                    onBlur={handleBlur}
                    disabled={isLoading}
                  />
                  <span className="checkmark"></span>
                  <span className="terms-text">
                    I agree to the{' '}
                    <Link to="#" className="terms-link">Terms of Service</Link>
                    {' '}and{' '}
                    <Link to="#" className="terms-link">Privacy Policy</Link>
                  </span>
                </label>
                {touched.agreeTerms && validationErrors.agreeTerms && (
                  <span className="form-error">{validationErrors.agreeTerms}</span>
                )}
              </div>

              {/* Submit Button */}
              <button
                type="submit"
                className={`btn btn-primary btn-full ${isLoading ? 'btn-loading' : ''}`}
                disabled={isLoading}
              >
                <span>Create Account</span>
                <ArrowRight size={18} />
              </button>
            </form>

            {/* Divider */}
            <div className="auth-divider">
              <span>or sign up with</span>
            </div>

            {/* Social Login */}
            <div className="social-login">
              <button type="button" className="social-btn google">
                <svg viewBox="0 0 24 24" width="20" height="20">
                  <path fill="currentColor" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
                  <path fill="currentColor" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
                  <path fill="currentColor" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
                  <path fill="currentColor" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
                </svg>
                <span>Google</span>
              </button>
              <button type="button" className="social-btn facebook">
                <svg viewBox="0 0 24 24" width="20" height="20">
                  <path fill="currentColor" d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/>
                </svg>
                <span>Facebook</span>
              </button>
            </div>

            {/* Login Link */}
            <p className="auth-footer">
              Already have an account?{' '}
              <Link to="/login" className="auth-link">
                Sign in
              </Link>
            </p>
          </div>
        </motion.div>
      </div>
    </div>
  );
};

export default Signup;
