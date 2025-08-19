import React, { createContext, useContext, useState, useEffect } from 'react';

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const [isAuthenticated, setIsAuthenticated] = useState(false);

  // Mock user data
  const mockUsers = [
    {
      id: 1,
      email: 'farmer@example.com',
      password: 'password123',
      name: 'John Farmer',
      avatar: 'https://ui-avatars.com/api/?name=John+Farmer&background=4CAF50&color=fff',
      role: 'farmer',
      farmSize: '25 acres',
      location: 'Punjab, India'
    },
    {
      id: 2,
      email: 'admin@farmlink.com',
      password: 'admin123',
      name: 'Admin User',
      avatar: 'https://ui-avatars.com/api/?name=Admin+User&background=2196F3&color=fff',
      role: 'admin',
      farmSize: 'N/A',
      location: 'System Admin'
    }
  ];

  // Simulate checking for existing session
  useEffect(() => {
    const savedUser = localStorage.getItem('farmlink_user');
    if (savedUser) {
      const userData = JSON.parse(savedUser);
      setUser(userData);
      setIsAuthenticated(true);
    }
    setLoading(false);
  }, []);

  // Mock login function
  const login = async (email, password) => {
    setLoading(true);
    
    // Simulate API delay
    await new Promise(resolve => setTimeout(resolve, 1000));
    
    const foundUser = mockUsers.find(u => u.email === email && u.password === password);
    
    if (foundUser) {
      const userData = { ...foundUser };
      delete userData.password; // Don't store password
      
      setUser(userData);
      setIsAuthenticated(true);
      localStorage.setItem('farmlink_user', JSON.stringify(userData));
      
      return { success: true, user: userData };
    } else {
      throw new Error('Invalid email or password');
    }
  };

  // Mock Google auth simulation
  const googleLogin = async () => {
    setLoading(true);
    
    // Simulate Google OAuth flow
    await new Promise(resolve => setTimeout(resolve, 1500));
    
    // Mock Google user data
    const googleUser = {
      id: 3,
      email: 'farmer.google@gmail.com',
      name: 'Google Farmer',
      avatar: 'https://ui-avatars.com/api/?name=Google+Farmer&background=DB4437&color=fff',
      role: 'farmer',
      farmSize: '15 acres',
      location: 'Haryana, India',
      provider: 'google'
    };
    
    setUser(googleUser);
    setIsAuthenticated(true);
    localStorage.setItem('farmlink_user', JSON.stringify(googleUser));
    
    return { success: true, user: googleUser };
  };

  // Logout function
  const logout = () => {
    setUser(null);
    setIsAuthenticated(false);
    localStorage.removeItem('farmlink_user');
  };

  // Update user profile
  const updateProfile = (updates) => {
    const updatedUser = { ...user, ...updates };
    setUser(updatedUser);
    localStorage.setItem('farmlink_user', JSON.stringify(updatedUser));
  };

  const value = {
    user,
    isAuthenticated,
    loading,
    login,
    googleLogin,
    logout,
    updateProfile
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
};

