import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container,
  Grid,
  Card,
  CardContent,
  CardActions,
  Typography,
  Button,
  Box,
  Paper,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Divider,
} from '@mui/material';
import {
  Opacity as IrrigationIcon,
  BugReport as PestIcon,
  TrendingUp as MarketIcon,
  CreditCard as CreditIcon,
  Cloud as WeatherIcon,
  Person as PersonIcon,
} from '@mui/icons-material';
import ChatWidget from '../components/ChatWidget';

const quickActions = [
  {
    title: 'Irrigation Advice',
    description: 'Get smart irrigation recommendations',
    icon: <IrrigationIcon sx={{ fontSize: 40, color: 'primary.main' }} />,
    path: '/irrigation',
    color: 'primary',
  },
  {
    title: 'Pest Control',
    description: 'Identify and control pests',
    icon: <PestIcon sx={{ fontSize: 40, color: 'warning.main' }} />,
    path: '/pest-control',
    color: 'warning',
  },
  {
    title: 'Market Prices',
    description: 'Check mandi prices and trends',
    icon: <MarketIcon sx={{ fontSize: 40, color: 'success.main' }} />,
    path: '/market',
    color: 'success',
  },
  {
    title: 'Credit & Loans',
    description: 'Get loan recommendations',
    icon: <CreditIcon sx={{ fontSize: 40, color: 'info.main' }} />,
    path: '/credit',
    color: 'info',
  },
];

function Dashboard() {
  const navigate = useNavigate();
  const [farmerProfile, setFarmerProfile] = useState({
    name: '',
    phone: '',
    landSize: '',
    cropType: '',
    location: '',
    language: 'en',
  });

  const handleProfileChange = (field, value) => {
    setFarmerProfile(prev => ({
      ...prev,
      [field]: value,
    }));
  };

  const handleQuickAction = (path) => {
    navigate(path);
  };

  return (
    <Container maxWidth="xl">
      <Typography variant="h4" component="h1" gutterBottom sx={{ mb: 4, color: 'primary.main' }}>
        🌾 Farmer Dashboard
      </Typography>

      {/* Quick Actions */}
      <Grid container spacing={3} sx={{ mb: 4 }}>
        {quickActions.map((action) => (
          <Grid item xs={12} sm={6} md={3} key={action.title}>
            <Card 
              sx={{ 
                height: '100%', 
                display: 'flex', 
                flexDirection: 'column',
                transition: 'transform 0.2s, box-shadow 0.2s',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  boxShadow: 4,
                },
              }}
            >
              <CardContent sx={{ flexGrow: 1, textAlign: 'center' }}>
                <Box sx={{ mb: 2 }}>
                  {action.icon}
                </Box>
                <Typography variant="h6" component="h3" gutterBottom>
                  {action.title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {action.description}
                </Typography>
              </CardContent>
              <CardActions sx={{ justifyContent: 'center', pb: 2 }}>
                <Button
                  variant="contained"
                  color={action.color}
                  onClick={() => handleQuickAction(action.path)}
                  fullWidth
                >
                  Get Started
                </Button>
              </CardActions>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Main Content */}
      <Grid container spacing={3}>
        {/* Farmer Profile */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
              <PersonIcon sx={{ mr: 1, color: 'primary.main' }} />
              <Typography variant="h6">Farmer Profile</Typography>
            </Box>
            
            <Grid container spacing={2}>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Name"
                  value={farmerProfile.name}
                  onChange={(e) => handleProfileChange('name', e.target.value)}
                  size="small"
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Phone Number"
                  value={farmerProfile.phone}
                  onChange={(e) => handleProfileChange('phone', e.target.value)}
                  size="small"
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Land Size (acres)"
                  type="number"
                  value={farmerProfile.landSize}
                  onChange={(e) => handleProfileChange('landSize', e.target.value)}
                  size="small"
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <FormControl fullWidth size="small">
                  <InputLabel>Crop Type</InputLabel>
                  <Select
                    value={farmerProfile.cropType}
                    label="Crop Type"
                    onChange={(e) => handleProfileChange('cropType', e.target.value)}
                  >
                    <MenuItem value="rice">Rice</MenuItem>
                    <MenuItem value="wheat">Wheat</MenuItem>
                    <MenuItem value="cotton">Cotton</MenuItem>
                    <MenuItem value="sugarcane">Sugarcane</MenuItem>
                    <MenuItem value="vegetables">Vegetables</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
              <Grid item xs={12} sm={6}>
                <TextField
                  fullWidth
                  label="Location"
                  value={farmerProfile.location}
                  onChange={(e) => handleProfileChange('location', e.target.value)}
                  size="small"
                />
              </Grid>
              <Grid item xs={12} sm={6}>
                <FormControl fullWidth size="small">
                  <InputLabel>Language</InputLabel>
                  <Select
                    value={farmerProfile.language}
                    label="Language"
                    onChange={(e) => handleProfileChange('language', e.target.value)}
                  >
                    <MenuItem value="en">English</MenuItem>
                    <MenuItem value="hi">Hindi</MenuItem>
                    <MenuItem value="te">Telugu</MenuItem>
                    <MenuItem value="ta">Tamil</MenuItem>
                  </Select>
                </FormControl>
              </Grid>
            </Grid>
            
            <Box sx={{ mt: 3 }}>
              <Button variant="contained" color="success" fullWidth>
                Save Profile
              </Button>
            </Box>
          </Paper>
        </Grid>

        {/* Weather & Alerts */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
              <WeatherIcon sx={{ mr: 1, color: 'primary.main' }} />
              <Typography variant="h6">Weather & Alerts</Typography>
            </Box>
            
            <Box sx={{ textAlign: 'center', py: 4 }}>
              <WeatherIcon sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
              <Typography variant="h5" gutterBottom>
                Sunny
              </Typography>
              <Typography variant="h4" color="primary.main" gutterBottom>
                28°C
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Humidity: 65% | Wind: 12 km/h
              </Typography>
            </Box>
            
            <Divider sx={{ my: 2 }} />
            
            <Typography variant="subtitle2" color="success.main" gutterBottom>
              🌱 Good conditions for crop growth
            </Typography>
            <Typography variant="body2" color="text.secondary">
              Consider irrigation if soil moisture is below 40%
            </Typography>
          </Paper>
        </Grid>

        {/* Chat Activity Widget */}
        <Grid item xs={12} md={6}>
          <ChatWidget maxMessages={4} />
        </Grid>
      </Grid>
    </Container>
  );
}

export default Dashboard;
