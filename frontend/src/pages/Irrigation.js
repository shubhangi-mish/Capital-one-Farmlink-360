import React, { useState } from 'react';
import {
  Container,
  Paper,
  Typography,
  Box,
  Grid,
  TextField,
  FormControl,
  InputLabel,
  Select,
  MenuItem,
  Button,
  Card,
  CardContent,
  Alert,
  Divider,
} from '@mui/material';
import { Opacity as IrrigationIcon, Info as InfoIcon } from '@mui/icons-material';

function Irrigation() {
  const [formData, setFormData] = useState({
    soilMoisture: '',
    cropStage: '',
    temperature: '',
    humidity: '',
    rainfall: '',
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleInputChange = (field, value) => {
    setFormData(prev => ({
      ...prev,
      [field]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    // Simulate API call
    setTimeout(() => {
      setResult({
        recommendation: 'Irrigate immediately',
        reason: 'Soil moisture is below optimal levels for current crop stage',
        schedule: 'Water every 2 days for the next week',
        tips: [
          'Use drip irrigation for water efficiency',
          'Avoid watering during peak sun hours',
          'Monitor soil moisture regularly',
        ],
      });
      setLoading(false);
    }, 2000);
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
          <IrrigationIcon sx={{ mr: 2, fontSize: 40, color: 'primary.main' }} />
          <Typography variant="h4" component="h1" color="primary.main">
            Smart Irrigation Advisor
          </Typography>
        </Box>
        <Typography variant="body1" color="text.secondary">
          Get AI-powered irrigation recommendations based on soil conditions, crop stage, and weather data.
        </Typography>
      </Box>

      <Grid container spacing={3}>
        {/* Input Form */}
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ mb: 3 }}>
              Enter Field Conditions
            </Typography>
            
            <form onSubmit={handleSubmit}>
              <Grid container spacing={2}>
                <Grid item xs={12}>
                  <TextField
                    fullWidth
                    label="Soil Moisture (%)"
                    type="number"
                    value={formData.soilMoisture}
                    onChange={(e) => handleInputChange('soilMoisture', e.target.value)}
                    helperText="Use a soil moisture sensor or manual testing"
                    required
                  />
                </Grid>
                
                <Grid item xs={12}>
                  <FormControl fullWidth required>
                    <InputLabel>Crop Stage</InputLabel>
                    <Select
                      value={formData.cropStage}
                      label="Crop Stage"
                      onChange={(e) => handleInputChange('cropStage', e.target.value)}
                    >
                      <MenuItem value="germination">Germination</MenuItem>
                      <MenuItem value="vegetative">Vegetative</MenuItem>
                      <MenuItem value="flowering">Flowering</MenuItem>
                      <MenuItem value="fruiting">Fruiting</MenuItem>
                      <MenuItem value="maturity">Maturity</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Temperature (°C)"
                    type="number"
                    value={formData.temperature}
                    onChange={(e) => handleInputChange('temperature', e.target.value)}
                    helperText="Current field temperature"
                  />
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Humidity (%)"
                    type="number"
                    value={formData.humidity}
                    onChange={(e) => handleInputChange('humidity', e.target.value)}
                    helperText="Current humidity level"
                  />
                </Grid>
                
                <Grid item xs={12}>
                  <TextField
                    fullWidth
                    label="Recent Rainfall (mm)"
                    type="number"
                    value={formData.rainfall}
                    onChange={(e) => handleInputChange('rainfall', e.target.value)}
                    helperText="Rainfall in the last 24 hours"
                  />
                </Grid>
              </Grid>
              
              <Box sx={{ mt: 3 }}>
                <Button
                  type="submit"
                  variant="contained"
                  color="primary"
                  size="large"
                  fullWidth
                  disabled={loading}
                >
                  {loading ? 'Analyzing...' : 'Get Irrigation Advice'}
                </Button>
              </Box>
            </form>
          </Paper>
        </Grid>

        {/* Results */}
        <Grid item xs={12} md={6}>
          {result ? (
            <Paper elevation={2} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom sx={{ mb: 3, color: 'success.main' }}>
                🌱 Irrigation Recommendation
              </Typography>
              
              <Card sx={{ mb: 3, border: '2px solid', borderColor: 'success.main' }}>
                <CardContent>
                  <Typography variant="h5" color="success.main" gutterBottom>
                    {result.recommendation}
                  </Typography>
                  <Typography variant="body1" paragraph>
                    {result.reason}
                  </Typography>
                  <Typography variant="subtitle1" fontWeight="bold" gutterBottom>
                    Schedule:
                  </Typography>
                  <Typography variant="body1" paragraph>
                    {result.schedule}
                  </Typography>
                </CardContent>
              </Card>
              
              <Typography variant="h6" gutterBottom>
                💡 Pro Tips
              </Typography>
              <Box component="ul" sx={{ pl: 2 }}>
                {result.tips.map((tip, index) => (
                  <Typography key={index} component="li" variant="body2" sx={{ mb: 1 }}>
                    {tip}
                  </Typography>
                ))}
              </Box>
            </Paper>
          ) : (
            <Paper elevation={2} sx={{ p: 3, textAlign: 'center' }}>
              <InfoIcon sx={{ fontSize: 60, color: 'text.secondary', mb: 2 }} />
              <Typography variant="h6" color="text.secondary" gutterBottom>
                Ready for Analysis
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Fill in the form on the left to get personalized irrigation advice based on your field conditions.
              </Typography>
            </Paper>
          )}
        </Grid>
      </Grid>

      {/* Additional Information */}
      <Paper elevation={1} sx={{ p: 3, mt: 4 }}>
        <Typography variant="h6" gutterBottom>
          📚 Irrigation Best Practices
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={4}>
            <Typography variant="subtitle2" color="primary.main" gutterBottom>
              Timing
            </Typography>
            <Typography variant="body2">
              Water early morning or evening to minimize evaporation losses.
            </Typography>
          </Grid>
          <Grid item xs={12} md={4}>
            <Typography variant="subtitle2" color="primary.main" gutterBottom>
              Frequency
            </Typography>
            <Typography variant="body2">
              Adjust based on soil type, crop stage, and weather conditions.
            </Typography>
          </Grid>
          <Grid item xs={12} md={4}>
            <Typography variant="subtitle2" color="primary.main" gutterBottom>
              Efficiency
            </Typography>
            <Typography variant="body2">
              Use drip irrigation and mulching to conserve water.
            </Typography>
          </Grid>
        </Grid>
      </Paper>
    </Container>
  );
}

export default Irrigation;
