# Quick Start Guide

## Installation

1. Navigate to the react-frontend directory:
```bash
cd react-frontend
```

2. Install dependencies:
```bash
npm install
```

## Running the Application

Start the development server:
```bash
npm run dev
```

The application will open at `http://localhost:3000`

## Building for Production

Build the application:
```bash
npm run build
```

Preview the production build:
```bash
npm run preview
```

## Features Overview

### Home Page
- Dashboard with key farm metrics
- Analysis status cards
- Agentic AI suggestions

### Zone Analysis
- Three-zone breakdown (Healthy, Mild Stress, High Stress)
- NDVI analysis
- Disease detection with detailed insights
- Plant density analysis
- Spray plan recommendations

### Weather Advisor
- Real-time weather monitoring
- Rain-safe spray timing
- 7-day forecast
- Weather alerts

### Profitability
- ROI calculations
- Cost breakdown
- Zone-wise profitability
- Investment vs return analysis

## Mock Data

All data is hardcoded in `src/data/mockData.js`. This includes:
- Farm statistics (12,450 Ha)
- NDVI zone data
- Disease detection data
- Weather forecasts
- Profitability calculations
- AI suggestions

## Customization

- Modify mock data in `src/data/mockData.js`
- Update AI suggestions in the same file
- Customize colors in `tailwind.config.js`
- Modify components in `src/components/` and `src/pages/`

## Troubleshooting

If you encounter issues:

1. Clear node_modules and reinstall:
```bash
rm -rf node_modules package-lock.json
npm install
```

2. Check Node.js version (requires Node 16+):
```bash
node --version
```

3. Clear Vite cache:
```bash
rm -rf node_modules/.vite
```

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

