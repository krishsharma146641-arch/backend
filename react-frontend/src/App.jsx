import React from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import DashboardLayout from './components/DashboardLayout'
import Home from './pages/Home'
import ZoneAnalysis from './pages/ZoneAnalysis'
import WeatherAdvisor from './pages/WeatherAdvisor'
import Profitability from './pages/Profitability'

function App() {
  return (
    <Router>
      <DashboardLayout>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/zone-analysis" element={<ZoneAnalysis />} />
          <Route path="/weather" element={<WeatherAdvisor />} />
          <Route path="/profitability" element={<Profitability />} />
        </Routes>
      </DashboardLayout>
    </Router>
  )
}

export default App

