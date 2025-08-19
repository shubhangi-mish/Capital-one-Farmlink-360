import React from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';
import { Box } from '@mui/material';

// Context
import { AuthProvider } from './contexts/AuthContext';
import { ChatProvider } from './contexts/ChatContext';

// Components
import ProtectedRoute from './components/ProtectedRoute';
import Navbar from './components/Navbar';
import ChatButton from './components/ChatButton';
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Irrigation from './pages/Irrigation';
import PestControl from './pages/PestControl';
import Market from './pages/Market';
import Credit from './pages/Credit';
import Profile from './pages/Profile';

// Create a green-themed Material-UI theme
const theme = createTheme({
  palette: {
    primary: {
      main: '#2e7d32', // Green
    },
    secondary: {
      main: '#1976d2', // Blue
    },
    success: {
      main: '#388e3c', // Dark Green
    },
    background: {
      default: '#f5f5f5',
    },
  },
  typography: {
    fontFamily: '"Roboto", "Helvetica", "Arial", sans-serif',
    h4: {
      fontWeight: 600,
    },
  },
});

function App() {
  return (
    <ThemeProvider theme={theme}>
      <CssBaseline />
      <AuthProvider>
        <ChatProvider>
          <Router>
            <Box sx={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
              <Routes>
                {/* Public Routes */}
                <Route path="/login" element={<Login />} />
                
                {/* Protected Routes */}
                <Route path="/" element={<Navigate to="/dashboard" replace />} />
                <Route path="/dashboard" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <Dashboard />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                <Route path="/irrigation" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <Irrigation />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                <Route path="/pest-control" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <PestControl />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                <Route path="/market" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <Market />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                <Route path="/credit" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <Credit />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                <Route path="/profile" element={
                  <ProtectedRoute>
                    <>
                      <Navbar />
                      <Box component="main" sx={{ flexGrow: 1, py: 3 }}>
                        <Profile />
                      </Box>
                      <ChatButton />
                    </>
                  </ProtectedRoute>
                } />
                
                {/* Catch all route */}
                <Route path="*" element={<Navigate to="/dashboard" replace />} />
              </Routes>
            </Box>
          </Router>
        </ChatProvider>
      </AuthProvider>
    </ThemeProvider>
  );
}

export default App;
