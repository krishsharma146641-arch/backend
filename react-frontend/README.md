# AgroVision - Smart Farm Analytics Dashboard

A production-grade React + Tailwind CSS dashboard for large-scale farm analytics (10k+ hectares).

## Features

- **Home Dashboard**: Analysis status overview with key metrics
- **Zone Analysis**: Detailed zone-wise stress analysis with NDVI, density, and disease detection
- **Weather Advisor**: Rain-safe spray timing and weather monitoring
- **Profitability Analysis**: ROI calculations and financial insights
- **Agentic AI Suggestions**: Hardcoded context-aware recommendations
- **Responsive Design**: Mobile-friendly with elegant animations
- **Mock Data**: Comprehensive simulated data with textual + numeric insights

## Tech Stack

- React 18
- Tailwind CSS
- Vite
- React Router
- Recharts (for charts)
- Framer Motion (for animations)
- Lucide React (for icons)

## Installation

```bash
cd react-frontend
npm install
```

## Development

```bash
npm run dev
```

The app will be available at `http://localhost:3000`

## Build

```bash
npm run build
```

## Project Structure

```
react-frontend/
├── src/
│   ├── components/
│   │   ├── DashboardLayout.jsx
│   │   ├── AgenticAI.jsx
│   │   ├── StatusCard.jsx
│   │   └── ProgressLoader.jsx
│   ├── pages/
│   │   ├── Home.jsx
│   │   ├── ZoneAnalysis.jsx
│   │   ├── WeatherAdvisor.jsx
│   │   └── Profitability.jsx
│   ├── data/
│   │   └── mockData.js
│   ├── App.jsx
│   ├── main.jsx
│   └── index.css
├── package.json
├── tailwind.config.js
└── vite.config.js
```

## Key Features

### Textual + Numeric Insights
All data includes detailed textual explanations alongside numeric values:
- Disease detection includes impact, treatment, and economic implications
- Zone analysis includes actionable recommendations
- Profitability includes ROI breakdowns and payback periods

### Agentic AI Suggestions
Hardcoded AI suggestions based on detected conditions:
- Leaf Rust detection → Immediate fungicide recommendation
- Low density → Re-sow or irrigation increase
- Upcoming rain → Delay spray operations
- High NDVI → Maintain current practices

### Responsive Cards
- Elegant card designs with hover effects
- Color-coded status indicators
- Smooth animations using Framer Motion

### Progress Loaders
- Mock transition loaders for async operations
- Professional loading states

## Mock Data

All data is hardcoded in `src/data/mockData.js` including:
- Farm statistics (12,450 Ha)
- NDVI data with zone analysis
- Disease detection (Leaf Rust)
- Plant density analysis
- Spray recommendations
- Weather forecasts
- Profitability calculations

## Notes

- All data is simulated/hardcoded for demo purposes
- AI suggestions are pre-programmed based on conditions
- Charts use Recharts library
- Animations use Framer Motion
- Responsive design works on all screen sizes

## License

MIT

