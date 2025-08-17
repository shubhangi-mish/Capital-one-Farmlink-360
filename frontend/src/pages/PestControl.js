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
  Alert,
} from '@mui/material';
import { BugReport as PestIcon, Upload as UploadIcon } from '@mui/icons-material';

function PestControl() {
  const [formData, setFormData] = useState({
    description: '',
    affectedArea: '',
    symptoms: '',
    cropType: '',
    severity: '',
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
        pest: 'Aphids',
        severity: 'Moderate',
        treatment: 'Apply neem oil or insecticidal soap',
        prevention: 'Use companion planting and maintain field hygiene',
        timeline: 'Apply treatment every 7 days for 3 weeks',
      });
      setLoading(false);
    }, 2000);
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
          <PestIcon sx={{ mr: 2, fontSize: 40, color: 'warning.main' }} />
          <Typography variant="h4" component="h1" color="warning.main">
            Pest Control & Disease Management
          </Typography>
        </Box>
        <Typography variant="body1" color="text.secondary">
          Identify pests and diseases, get treatment recommendations, and prevent future outbreaks.
        </Typography>
      </Box>

      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ mb: 3 }}>
              Describe the Problem
            </Typography>
            
            <form onSubmit={handleSubmit}>
              <Grid container spacing={2}>
                <Grid item xs={12}>
                  <TextField
                    fullWidth
                    multiline
                    rows={3}
                    label="Problem Description"
                    value={formData.description}
                    onChange={(e) => handleInputChange('description', e.target.value)}
                    helperText="Describe the pest problem or symptoms you're seeing"
                    required
                  />
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Affected Area"
                    value={formData.affectedArea}
                    onChange={(e) => handleInputChange('affectedArea', e.target.value)}
                    helperText="e.g., leaves, stems, roots"
                  />
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Symptoms"
                    value={formData.symptoms}
                    onChange={(e) => handleInputChange('symptoms', e.target.value)}
                    helperText="e.g., yellowing, spots, wilting"
                  />
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <FormControl fullWidth>
                    <InputLabel>Crop Type</InputLabel>
                    <Select
                      value={formData.cropType}
                      label="Crop Type"
                      onChange={(e) => handleInputChange('cropType', e.target.value)}
                    >
                      <MenuItem value="rice">Rice</MenuItem>
                      <MenuItem value="wheat">Wheat</MenuItem>
                      <MenuItem value="cotton">Cotton</MenuItem>
                      <MenuItem value="vegetables">Vegetables</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <FormControl fullWidth>
                    <InputLabel>Severity</InputLabel>
                    <Select
                      value={formData.severity}
                      label="Severity"
                      onChange={(e) => handleInputChange('severity', e.target.value)}
                    >
                      <MenuItem value="low">Low</MenuItem>
                      <MenuItem value="moderate">Moderate</MenuItem>
                      <MenuItem value="high">High</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12}>
                  <Button
                    variant="outlined"
                    component="label"
                    startIcon={<UploadIcon />}
                    fullWidth
                    sx={{ py: 1.5 }}
                  >
                    Upload Image (Optional)
                    <input type="file" hidden accept="image/*" />
                  </Button>
                </Grid>
              </Grid>
              
              <Box sx={{ mt: 3 }}>
                <Button
                  type="submit"
                  variant="contained"
                  color="warning"
                  size="large"
                  fullWidth
                  disabled={loading}
                >
                  {loading ? 'Analyzing...' : 'Analyze Problem'}
                </Button>
              </Box>
            </form>
          </Paper>
        </Grid>

        <Grid item xs={12} md={6}>
          {result ? (
            <Paper elevation={2} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom sx={{ mb: 3, color: 'warning.main' }}>
                🐛 Analysis Results
              </Typography>
              
              <Card sx={{ mb: 3, border: '2px solid', borderColor: 'warning.main' }}>
                <CardContent>
                  <Typography variant="h5" color="warning.main" gutterBottom>
                    {result.pest}
                  </Typography>
                  <Typography variant="body1" paragraph>
                    Severity: <strong>{result.severity}</strong>
                  </Typography>
                </CardContent>
              </Card>
              
              <Typography variant="h6" gutterBottom>
                💊 Treatment Plan
              </Typography>
              <Typography variant="body1" paragraph>
                {result.treatment}
              </Typography>
              
              <Typography variant="h6" gutterBottom>
                🛡️ Prevention
              </Typography>
              <Typography variant="body1" paragraph>
                {result.prevention}
              </Typography>
              
              <Typography variant="h6" gutterBottom>
                ⏰ Timeline
              </Typography>
              <Typography variant="body1" paragraph>
                {result.timeline}
              </Typography>
            </Paper>
          ) : (
            <Paper elevation={2} sx={{ p: 3, textAlign: 'center' }}>
              <Typography variant="h6" color="text.secondary" gutterBottom>
                Ready for Analysis
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Describe the pest problem to get AI-powered diagnosis and treatment recommendations.
              </Typography>
            </Paper>
          )}
        </Grid>
      </Grid>
    </Container>
  );
}

export default PestControl;
