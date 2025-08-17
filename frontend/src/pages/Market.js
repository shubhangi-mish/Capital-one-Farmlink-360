import React, { useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  Box,
  Grid,
  TextField,
  Button,
  Card,
  CardContent,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
} from '@mui/material';
import { TrendingUp as MarketIcon } from '@mui/icons-material';

function Market() {
  const [formData, setFormData] = useState({
    crop: '',
    radius: 100,
  });
  const [prices, setPrices] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    // Simulate API call
    setTimeout(() => {
      setPrices([
        { mandi: 'Delhi APMC', price: 2150, distance: 45, quality: 'A Grade' },
        { mandi: 'Mumbai APMC', price: 2200, distance: 78, quality: 'A Grade' },
        { mandi: 'Kolkata APMC', price: 2100, distance: 120, quality: 'B Grade' },
        { mandi: 'Chennai APMC', price: 2180, distance: 95, quality: 'A Grade' },
      ]);
      setLoading(false);
    }, 2000);
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
          <MarketIcon sx={{ mr: 2, fontSize: 40, color: 'success.main' }} />
          <Typography variant="h4" component="h1" color="success.main">
            Market Price Optimizer
          </Typography>
        </Box>
        <Typography variant="body1" color="text.secondary">
          Check mandi prices, find the best selling opportunities, and optimize your market strategy.
        </Typography>
      </Box>

      <Grid container spacing={3}>
        <Grid item xs={12} md={4}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ mb: 3 }}>
              Search Parameters
            </Typography>
            
            <form onSubmit={handleSubmit}>
              <Grid container spacing={2}>
                <Grid item xs={12}>
                  <FormControl fullWidth required>
                    <InputLabel>Crop Name</InputLabel>
                    <Select
                      value={formData.crop}
                      label="Crop Name"
                      onChange={(e) => setFormData({...formData, crop: e.target.value})}
                    >
                      <MenuItem value="rice">Rice</MenuItem>
                      <MenuItem value="wheat">Wheat</MenuItem>
                      <MenuItem value="cotton">Cotton</MenuItem>
                      <MenuItem value="sugarcane">Sugarcane</MenuItem>
                      <MenuItem value="vegetables">Vegetables</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12}>
                  <TextField
                    fullWidth
                    label="Search Radius (km)"
                    type="number"
                    value={formData.radius}
                    onChange={(e) => setFormData({...formData, radius: e.target.value})}
                    inputProps={{ min: 10, max: 500 }}
                  />
                </Grid>
              </Grid>
              
              <Box sx={{ mt: 3 }}>
                <Button
                  type="submit"
                  variant="contained"
                  color="success"
                  size="large"
                  fullWidth
                  disabled={loading}
                >
                  {loading ? 'Searching...' : 'Check Market Prices'}
                </Button>
              </Box>
            </form>
          </Paper>
        </Grid>

        <Grid item xs={12} md={8}>
          {prices ? (
            <Paper elevation={2} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom sx={{ mb: 3, color: 'success.main' }}>
                📊 Market Prices for {formData.crop}
              </Typography>
              
              <TableContainer>
                <Table>
                  <TableHead>
                    <TableRow>
                      <TableCell>Mandi</TableCell>
                      <TableCell align="right">Price (₹/quintal)</TableCell>
                      <TableCell align="right">Distance (km)</TableCell>
                      <TableCell align="center">Quality</TableCell>
                    </TableRow>
                  </TableHead>
                  <TableBody>
                    {prices.map((row, index) => (
                      <TableRow key={index} hover>
                        <TableCell>{row.mandi}</TableCell>
                        <TableCell align="right" sx={{ fontWeight: 'bold', color: 'success.main' }}>
                          ₹{row.price}
                        </TableCell>
                        <TableCell align="right">{row.distance} km</TableCell>
                        <TableCell align="center">
                          <Box
                            sx={{
                              px: 2,
                              py: 0.5,
                              borderRadius: 1,
                              backgroundColor: row.quality === 'A Grade' ? 'success.light' : 'warning.light',
                              color: row.quality === 'A Grade' ? 'success.dark' : 'warning.dark',
                              fontSize: '0.875rem',
                            }}
                          >
                            {row.quality}
                          </Box>
                        </TableCell>
                      </TableRow>
                    ))}
                  </TableBody>
                </Table>
              </TableContainer>
              
              <Box sx={{ mt: 3, p: 2, backgroundColor: 'info.light', borderRadius: 1 }}>
                <Typography variant="subtitle2" color="info.dark" gutterBottom>
                  💡 Recommendation
                </Typography>
                <Typography variant="body2" color="info.dark">
                  Based on current prices and distance, <strong>Mumbai APMC</strong> offers the best value 
                  with ₹2200/quintal at 78km distance.
                </Typography>
              </Box>
            </Paper>
          ) : (
            <Paper elevation={2} sx={{ p: 3, textAlign: 'center' }}>
              <Typography variant="h6" color="text.secondary" gutterBottom>
                Ready to Search
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Select a crop and search radius to find the best market prices in your area.
              </Typography>
            </Paper>
          )}
        </Grid>
      </Grid>
    </Container>
  );
}

export default Market;
