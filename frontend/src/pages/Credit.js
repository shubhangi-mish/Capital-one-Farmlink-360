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
  Chip,
  LinearProgress,
} from '@mui/material';
import { CreditCard as CreditIcon } from '@mui/icons-material';

function Credit() {
  const [formData, setFormData] = useState({
    loanAmount: '',
    purpose: '',
    tenure: 24,
    cropType: '',
    landSize: '',
    income: '',
  });
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    
    // Simulate API call
    setTimeout(() => {
      setResult({
        eligibility: 'Eligible',
        score: 85,
        maxAmount: 500000,
        interestRate: 8.5,
        monthlyEMI: 12500,
        recommendations: [
          'Strong credit profile with good repayment history',
          'Land ownership provides good collateral',
          'Stable income from farming activities',
        ],
        documents: [
          'Aadhaar Card',
          'PAN Card',
          'Land ownership documents',
          'Income certificates',
          'Bank statements (6 months)',
        ],
      });
      setLoading(false);
    }, 2000);
  };

  return (
    <Container maxWidth="lg">
      <Box sx={{ mb: 4 }}>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
          <CreditIcon sx={{ mr: 2, fontSize: 40, color: 'info.main' }} />
          <Typography variant="h4" component="h1" color="info.main">
            Credit & Loan Assistant
          </Typography>
        </Box>
        <Typography variant="body1" color="text.secondary">
          Get AI-powered credit analysis, loan recommendations, and financial guidance for your farming needs.
        </Typography>
      </Box>

      <Grid container spacing={3}>
        <Grid item xs={12} md={5}>
          <Paper elevation={2} sx={{ p: 3 }}>
            <Typography variant="h6" gutterBottom sx={{ mb: 3 }}>
              Loan Application
            </Typography>
            
            <form onSubmit={handleSubmit}>
              <Grid container spacing={2}>
                <Grid item xs={12}>
                  <TextField
                    fullWidth
                    label="Loan Amount (₹)"
                    type="number"
                    value={formData.loanAmount}
                    onChange={(e) => setFormData({...formData, loanAmount: e.target.value})}
                    required
                  />
                </Grid>
                
                <Grid item xs={12}>
                  <FormControl fullWidth required>
                    <InputLabel>Purpose</InputLabel>
                    <Select
                      value={formData.purpose}
                      label="Purpose"
                      onChange={(e) => setFormData({...formData, purpose: e.target.value})}
                    >
                      <MenuItem value="seeds">Seeds & Fertilizers</MenuItem>
                      <MenuItem value="equipment">Farm Equipment</MenuItem>
                      <MenuItem value="irrigation">Irrigation System</MenuItem>
                      <MenuItem value="storage">Storage Facility</MenuItem>
                      <MenuItem value="other">Other</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <FormControl fullWidth required>
                    <InputLabel>Tenure (months)</InputLabel>
                    <Select
                      value={formData.tenure}
                      label="Tenure (months)"
                      onChange={(e) => setFormData({...formData, tenure: e.target.value})}
                    >
                      <MenuItem value={12}>12 months</MenuItem>
                      <MenuItem value={24}>24 months</MenuItem>
                      <MenuItem value={36}>36 months</MenuItem>
                      <MenuItem value={60}>60 months</MenuItem>
                      <MenuItem value={84}>84 months</MenuItem>
                    </Select>
                  </FormControl>
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <FormControl fullWidth>
                    <InputLabel>Crop Type</InputLabel>
                    <Select
                      value={formData.cropType}
                      label="Crop Type"
                      onChange={(e) => setFormData({...formData, cropType: e.target.value})}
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
                    label="Land Size (acres)"
                    type="number"
                    value={formData.landSize}
                    onChange={(e) => setFormData({...formData, landSize: e.target.value})}
                  />
                </Grid>
                
                <Grid item xs={12} sm={6}>
                  <TextField
                    fullWidth
                    label="Monthly Income (₹)"
                    type="number"
                    value={formData.income}
                    onChange={(e) => setFormData({...formData, income: e.target.value})}
                  />
                </Grid>
              </Grid>
              
              <Box sx={{ mt: 3 }}>
                <Button
                  type="submit"
                  variant="contained"
                  color="info"
                  size="large"
                  fullWidth
                  disabled={loading}
                >
                  {loading ? 'Analyzing...' : 'Analyze Credit Profile'}
                </Button>
              </Box>
            </form>
          </Paper>
        </Grid>

        <Grid item xs={12} md={7}>
          {result ? (
            <Paper elevation={2} sx={{ p: 3 }}>
              <Typography variant="h6" gutterBottom sx={{ mb: 3, color: 'info.main' }}>
                💳 Credit Analysis Results
              </Typography>
              
              <Grid container spacing={3}>
                <Grid item xs={12} md={6}>
                  <Card sx={{ border: '2px solid', borderColor: 'success.main' }}>
                    <CardContent sx={{ textAlign: 'center' }}>
                      <Typography variant="h4" color="success.main" gutterBottom>
                        {result.eligibility}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        Credit Status
                      </Typography>
                    </CardContent>
                  </Card>
                </Grid>
                
                <Grid item xs={12} md={6}>
                  <Card>
                    <CardContent sx={{ textAlign: 'center' }}>
                      <Typography variant="h4" color="primary.main" gutterBottom>
                        {result.score}/100
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        Credit Score
                      </Typography>
                      <LinearProgress 
                        variant="determinate" 
                        value={result.score} 
                        sx={{ mt: 1 }}
                      />
                    </CardContent>
                  </Card>
                </Grid>
              </Grid>
              
              <Box sx={{ mt: 3 }}>
                <Typography variant="h6" gutterBottom>
                  📊 Loan Details
                </Typography>
                <Grid container spacing={2}>
                  <Grid item xs={12} sm={4}>
                    <Typography variant="subtitle2" color="text.secondary">
                      Max Loan Amount
                    </Typography>
                    <Typography variant="h6" color="success.main">
                      ₹{result.maxAmount.toLocaleString()}
                    </Typography>
                  </Grid>
                  <Grid item xs={12} sm={4}>
                    <Typography variant="subtitle2" color="text.secondary">
                      Interest Rate
                    </Typography>
                    <Typography variant="h6" color="primary.main">
                      {result.interestRate}%
                    </Typography>
                  </Grid>
                  <Grid item xs={12} sm={4}>
                    <Typography variant="subtitle2" color="text.secondary">
                      Monthly EMI
                    </Typography>
                    <Typography variant="h6" color="info.main">
                      ₹{result.monthlyEMI.toLocaleString()}
                    </Typography>
                  </Grid>
                </Grid>
              </Box>
              
              <Box sx={{ mt: 3 }}>
                <Typography variant="h6" gutterBottom>
                  💡 Recommendations
                </Typography>
                <Box sx={{ mb: 2 }}>
                  {result.recommendations.map((rec, index) => (
                    <Chip
                      key={index}
                      label={rec}
                      color="success"
                      variant="outlined"
                      sx={{ mr: 1, mb: 1 }}
                    />
                  ))}
                </Box>
              </Box>
              
              <Box sx={{ mt: 3 }}>
                <Typography variant="h6" gutterBottom>
                  📋 Required Documents
                </Typography>
                <Grid container spacing={1}>
                  {result.documents.map((doc, index) => (
                    <Grid item xs={12} sm={6} key={index}>
                      <Typography variant="body2" sx={{ display: 'flex', alignItems: 'center' }}>
                        ✓ {doc}
                      </Typography>
                    </Grid>
                  ))}
                </Grid>
              </Box>
            </Paper>
          ) : (
            <Paper elevation={2} sx={{ p: 3, textAlign: 'center' }}>
              <Typography variant="h6" color="text.secondary" gutterBottom>
                Ready for Analysis
              </Typography>
              <Typography variant="body2" color="text.secondary">
                Fill in your loan details to get AI-powered credit analysis and recommendations.
              </Typography>
            </Paper>
          )}
        </Grid>
      </Grid>
    </Container>
  );
}

export default Credit;
