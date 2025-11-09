# AgroVision React Dashboard - Setup Guide

## Prerequisites

- Node.js 16+ installed
- npm or yarn package manager

## Installation Steps

1. **Navigate to the react-frontend directory:**
   ```bash
   cd react-frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the development server:**
   ```bash
   npm run dev
   ```

4. **Open your browser:**
   The app will automatically open at `http://localhost:3000`

## Project Structure

```
react-frontend/
├── src/
│   ├── components/          # Reusable components
│   │   ├── DashboardLayout.jsx
│   │   ├── AgenticAI.jsx
│   │   ├── StatusCard.jsx
│   │   └── ProgressLoader.jsx
│   ├── pages/               # Page components
│   │   ├── Home.jsx
│   │   ├── ZoneAnalysis.jsx
│   │   ├── WeatherAdvisor.jsx
│   │   └── Profitability.jsx
│   ├── data/                # Mock data
│   │   └── mockData.js
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── package.json
├── tailwind.config.js
└── vite.config.js
```

## Features

### 1. Home Dashboard
- Farm statistics overview
- Analysis status cards
- Agentic AI suggestions
- Quick navigation to other pages

### 2. Zone Analysis
- Three-zone breakdown (Healthy, Mild Stress, High Stress)
- NDVI analysis with detailed insights
- Disease detection with treatment recommendations
- Plant density analysis
- Spray plan recommendations
- Interactive charts

### 3. Weather Advisor
- Real-time weather monitoring
- Rain-safe spray timing
- 3-hour and 24-hour forecasts
- 7-day forecast summary
- Weather alerts

### 4. Profitability Analysis
- ROI calculations (352.5% ROI)
- Cost breakdown
- Zone-wise profitability
- Investment vs return analysis
- Payback period calculation

### 5. Agentic AI Suggestions
Hardcoded AI recommendations based on:
- Disease detection → Treatment recommendations
- Low density → Re-sow or irrigation increase
- Upcoming rain → Delay spray operations
- High NDVI → Maintain current practices
- Critical stress → Immediate intervention

## Mock Data

All data is hardcoded in `src/data/mockData.js`:
- Farm: 12,450 hectares
- Zones: Zone A (8,745 Ha), Zone B (2,490 Ha), Zone C (1,215 Ha)
- Disease: Leaf Rust in Zone C (0.4 Ha)
- Weather: Current and forecast data
- Profitability: ROI, costs, returns

## Customization

### Modify Mock Data
Edit `src/data/mockData.js` to change:
- Farm statistics
- Zone data
- Disease information
- Weather forecasts
- Profitability calculations
- AI suggestions

### Change Colors
Edit `tailwind.config.js` to customize:
- Primary colors
- Accent colors
- Theme variables

### Add New Pages
1. Create a new component in `src/pages/`
2. Add route in `src/App.jsx`
3. Add navigation item in `src/components/DashboardLayout.jsx`

## Build for Production

```bash
npm run build
```

The built files will be in the `dist/` directory.

## Troubleshooting

### Port already in use
Change the port in `vite.config.js`:
```javascript
server: {
  port: 3001, // Change to any available port
}
```

### Dependencies not installing
```bash
rm -rf node_modules package-lock.json
npm install
```

### Tailwind not working
Ensure `postcss.config.js` exists and `tailwind.config.js` is properly configured.

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## License

MIT

