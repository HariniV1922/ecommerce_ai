import { createContext, useContext, useState, useEffect } from 'react';
import { authAPI } from '../services/api.js';

// Create Auth Context
const AuthContext = createContext(null);

// Auth Provider Component
export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // Check for existing token on mount and validate it
  useEffect(() => {
    const initAuth = async () => {
      const token = localStorage.getItem('accessToken');
      const userData = localStorage.getItem('userData');
      
      if (token && userData) {
        try {
          // Validate token by fetching profile
          const response = await authAPI.getProfile();
          setUser(response.data);
          localStorage.setItem('userData', JSON.stringify(response.data));
        } catch (error) {
          // Token invalid, clear storage
          localStorage.removeItem('accessToken');
          localStorage.removeItem('refreshToken');
          localStorage.removeItem('userData');
          setUser(null);
        }
      }
      setLoading(false);
    };

    initAuth();
  }, []);

  // Login function
  const login = async (email, password) => {
    try {
      const response = await authAPI.login({ email, password });
      const { user, access, refresh } = response.data;
      
      localStorage.setItem('accessToken', access);
      localStorage.setItem('refreshToken', refresh);
      localStorage.setItem('userData', JSON.stringify(user));
      setUser(user);
      return user;
    } catch (error) {
      const message = error.response?.data?.detail || 
                     error.response?.data?.error || 
                     'Login failed. Please check your credentials.';
      throw new Error(message);
    }
  };

  // Signup function
  const signup = async (name, email, password) => {
    try {
      const response = await authAPI.register({ 
        name, 
        email, 
        password,
        password_confirm: password 
      });
      const { user, access, refresh } = response.data;
      
      localStorage.setItem('accessToken', access);
      localStorage.setItem('refreshToken', refresh);
      localStorage.setItem('userData', JSON.stringify(user));
      setUser(user);
      return user;
    } catch (error) {
      const message = error.response?.data?.email?.[0] || 
                     error.response?.data?.password?.[0] || 
                     error.response?.data?.error || 
                     'Registration failed. Please try again.';
      throw new Error(message);
    }
  };

  // Logout function
  const logout = () => {
    localStorage.removeItem('accessToken');
    localStorage.removeItem('refreshToken');
    localStorage.removeItem('userData');
    setUser(null);
  };

  return (
    <AuthContext.Provider value={{ user, login, signup, logout, loading }}>
      {children}
    </AuthContext.Provider>
  );
};

// Custom hook to use auth context
export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export default AuthContext;
