# FarmLink-360 Frontend

A modern React application for the FarmLink-360 AI-Powered Agricultural Advisory System.

## Features

- 🌾 **Dashboard**: Farmer profile management and weather information
- 💧 **Irrigation Advisor**: Smart irrigation recommendations based on field conditions
- 🐛 **Pest Control**: AI-powered pest identification and treatment plans
- 📊 **Market Optimizer**: Real-time mandi prices and market analysis
- 💳 **Credit Assistant**: Loan eligibility and financial guidance

## Tech Stack

- **React 18** with modern hooks
- **Material-UI (MUI)** for beautiful, responsive components
- **React Router** for navigation
- **Axios** for API communication
- **Custom green theme** optimized for agricultural use

## Getting Started

### Prerequisites

- Node.js (v16 or higher)
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm start
```

3. Open [http://localhost:3000](http://localhost:3000) in your browser

### Building for Production

```bash
npm run build
```

## Project Structure

```
src/
├── components/          # Reusable UI components
│   └── Navbar.js       # Navigation component
├── pages/              # Main application pages
│   ├── Dashboard.js    # Main dashboard
│   ├── Irrigation.js   # Irrigation advisor
│   ├── PestControl.js  # Pest control tools
│   ├── Market.js       # Market price optimizer
│   └── Credit.js       # Credit & loan assistant
├── App.js              # Main application component
└── index.js            # Application entry point
```

## Backend Integration

The frontend is configured to communicate with the FastAPI backend running on `http://localhost:8000`. The proxy configuration in `package.json` handles CORS during development.

## Available Scripts

- `npm start` - Start development server
- `npm run build` - Build for production
- `npm test` - Run tests
- `npm run eject` - Eject from Create React App (not recommended)

## Customization

### Theme Colors

The application uses a custom green theme optimized for agricultural applications. You can modify the theme in `src/App.js`:

```javascript
const theme = createTheme({
  palette: {
    primary: {
      main: '#2e7d32', // Green
    },
    // ... other colors
  },
});
```

### Adding New Pages

1. Create a new component in `src/pages/`
2. Add the route in `src/App.js`
3. Add navigation item in `src/components/Navbar.js`

## Contributing

1. Follow the existing code style
2. Use Material-UI components for consistency
3. Test your changes thoroughly
4. Update documentation as needed
