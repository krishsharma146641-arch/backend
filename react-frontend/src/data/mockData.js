// Mock data with detailed textual + numeric insights
export const farmStats = {
  totalArea: 12450, // hectares
  activeFields: 8,
  lastUpdate: '2024-01-15T10:30:00Z',
  status: 'operational'
}

export const ndviData = {
  overall: {
    mean: 0.68,
    min: 0.32,
    max: 0.89,
    std: 0.12,
    status: 'healthy',
    insight: 'Overall field health is excellent with 68% average NDVI. The vegetation index indicates robust crop growth across most areas. Minor stress zones detected in approximately 15% of the field require attention.'
  },
  zones: {
    zoneA: {
      name: 'Zone A - Healthy',
      area: 8745, // hectares
      percentage: 70.2,
      ndviRange: '0.65 - 0.89',
      status: 'excellent',
      insight: 'Zone A represents 70.2% of your farm (8,745 Ha) with excellent vegetation health. NDVI values between 0.65-0.89 indicate robust, dense crop coverage. Maintain current irrigation and fertilization schedules. This zone is on track for optimal yield.'
    },
    zoneB: {
      name: 'Zone B - Mild Stress',
      area: 2490, // hectares
      percentage: 20.0,
      ndviRange: '0.45 - 0.64',
      status: 'moderate',
      insight: 'Zone B covers 20% of your farm (2,490 Ha) showing mild stress indicators. NDVI values of 0.45-0.64 suggest reduced vegetation density or early stress signs. Recommended action: Increase irrigation by 15-20% and apply nitrogen fertilizer. Expected improvement: +12% yield recovery within 2-3 weeks.'
    },
    zoneC: {
      name: 'Zone C - High Stress',
      area: 1215, // hectares
      percentage: 9.8,
      ndviRange: '0.32 - 0.44',
      status: 'critical',
      insight: 'Zone C represents 9.8% of your farm (1,215 Ha) in critical condition. Low NDVI values (0.32-0.44) indicate severe stress, possible disease, or nutrient deficiency. Immediate intervention required: Soil testing, targeted fertilization, and potential re-planting in severely affected areas. Without action, estimated yield loss: 25-30% in this zone.'
    }
  }
}

export const diseaseData = {
  detected: true,
  disease: 'Leaf Rust (Puccinia triticina)',
  confidence: 0.87,
  affectedArea: 0.4, // hectares
  riskLevel: 'high',
  location: 'Zone C - Southern Sector',
  details: {
    severity: 'Moderate to Severe',
    spreadRate: 'Rapid',
    impact: 'Leaf rust detected in 0.4 hectares within Zone C. This fungal disease causes orange-brown pustules on leaves, reducing photosynthesis and grain fill. If untreated, it can spread to adjacent fields within 7-10 days.',
    economicImpact: {
      yieldLoss: 25, // percentage
      revenueLoss: 12500, // USD
      affectedCrop: 'Wheat - Triticum aestivum'
    },
    treatment: {
      immediate: 'Apply fungicide Mancozeb @ 2.5g/L with immediate effect. Treat surrounding 50m buffer zone to prevent spread.',
      cost: 450, // USD per hectare
      expectedRecovery: 8, // percentage yield improvement
      timeframe: '7-14 days for visible improvement'
    },
    prevention: 'Monitor weather conditions (humidity >80% increases risk). Consider resistant varieties for next planting season.'
  }
}

export const densityData = {
  overall: {
    status: 'moderate',
    averageDensity: 72, // percentage
    insight: 'Plant density analysis shows 72% average coverage across all zones. While adequate for most crops, Zone B shows sparse coverage requiring attention.'
  },
  byZone: {
    zoneA: {
      density: 85,
      status: 'optimal',
      insight: 'Zone A maintains optimal plant density at 85%. Excellent seed distribution and germination rates observed.'
    },
    zoneB: {
      density: 58,
      status: 'low',
      insight: 'Zone B shows low plant density at 58%, indicating potential gaps in seed distribution or poor germination. Recommended action: Re-sow sparse areas or increase irrigation. Expected gain: +12% yield improvement with proper intervention.'
    },
    zoneC: {
      density: 45,
      status: 'critical',
      insight: 'Zone C has critical low density at 45%. Significant gaps detected, likely due to poor soil conditions or disease impact. Immediate re-planting recommended in affected patches. Estimated yield recovery: +18% with proper re-sowing.'
    }
  }
}

export const sprayData = {
  recommendation: {
    pesticide: 'Mancozeb 75% WP',
    dose: 2.5, // g/L
    waterVolume: 500, // liters per hectare
    targetArea: 1.215, // hectares (Zone C)
    applicationMethod: 'Aerial Spray (Drone)',
    timing: 'Early morning (6-8 AM)',
    weatherCondition: 'Clear, wind speed < 10 km/h'
  },
  cost: {
    pesticideCost: 550, // USD
    applicationCost: 180, // USD
    totalCost: 730, // USD
    costPerHectare: 600.82, // USD
    savings: {
      vsBlanketSpray: 2450, // USD
      percentage: 77, // percentage
      insight: 'Precision spraying saves $2,450 compared to blanket application across entire field. Targeted approach reduces chemical usage by 77% while maintaining effectiveness.'
    }
  },
  effectiveness: {
    expectedControl: 85, // percentage
    residualEffect: '14-21 days',
    reapplicationNeeded: 'After 3 weeks if conditions persist'
  }
}

export const weatherData = {
  current: {
    condition: 'Partly Cloudy',
    temperature: 24.5, // Celsius
    humidity: 65, // percentage
    windSpeed: 8.2, // km/h
    precipitation: 0
  },
  forecast: {
    next3Hours: {
      condition: 'Light Rain',
      probability: 45,
      timing: '14:00 - 17:00',
      recommendation: '⚠️ Delay pesticide spray. Rain expected within 3 hours. Ideal window: Tomorrow 6-10 AM when conditions are clear and wind speed is optimal.'
    },
    next24Hours: {
      condition: 'Clear',
      probability: 85,
      timing: '06:00 - 10:00',
      recommendation: '✅ Optimal spray window identified. Clear conditions expected tomorrow morning (6-10 AM) with low wind speed. Perfect timing for pesticide application.'
    },
    next7Days: {
      rainyDays: 2,
      optimalSprayDays: 4,
      insight: 'Weather forecast shows 4 optimal spray days in the next week. Plan applications during clear, low-wind periods for maximum effectiveness.'
    }
  },
  alerts: [
    {
      type: 'rain',
      message: 'Rain expected in 3 hours. Delay all field operations.',
      severity: 'warning',
      action: 'Reschedule spray application to tomorrow 6-10 AM'
    }
  ]
}

export const profitabilityData = {
  current: {
    cropType: 'Wheat',
    totalArea: 12450, // hectares
    expectedYield: 4.2, // tons per hectare
    totalYield: 52290, // tons
    marketPrice: 280, // USD per ton
    totalRevenue: 14641200, // USD
  },
  intervention: {
    cost: {
      fertilization: 125000, // USD
      pesticide: 73000, // USD
      irrigation: 45000, // USD
      labor: 32000, // USD
      total: 275000, // USD
    },
    benefits: {
      yieldImprovement: 8.5, // percentage
      additionalYield: 4444.65, // tons
      additionalRevenue: 1244502, // USD
      netProfit: 969502, // USD
      roi: 352.5, // percentage
    }
  },
  byZone: {
    zoneB: {
      yieldGain: 298.8, // tons (12% improvement on 2,490 Ha)
      revenueGain: 83664, // USD
      interventionCost: 125000, // USD
      netProfit: -41336, // USD (short term, but long-term benefits)
      insight: 'Zone B intervention shows negative short-term ROI but prevents further degradation. Long-term benefits include soil health improvement and yield stability.'
    },
    zoneC: {
      yieldGain: 547.2, // tons (18% improvement on 1,215 Ha with disease treatment)
      revenueGain: 153216, // USD
      interventionCost: 150000, // USD (includes disease treatment)
      netProfit: 3216, // USD
      insight: 'Zone C intervention is critical. Disease treatment prevents 25% yield loss, saving approximately $12,500 in potential losses. Immediate action recommended.'
    }
  },
  summary: {
    totalInvestment: 275000, // USD
    totalReturn: 1244502, // USD
    netProfit: 969502, // USD
    roi: 352.5, // percentage
    paybackPeriod: '2.6 months',
    insight: 'Strategic intervention across stress zones yields 352.5% ROI. The $275,000 investment generates $1.24M in additional revenue, with net profit of $969,502. Payback period: 2.6 months. This represents excellent value for large-scale farm operations.'
  }
}

// Agentic AI Suggestions (Hardcoded)
export const aiSuggestions = [
  {
    id: 1,
    condition: 'Leaf Rust Detected',
    zone: 'Zone C',
    area: '0.4 Ha',
    severity: 'High',
    suggestion: '⚠️ Rust detected in Zone C (0.4 Ha). Loss risk: 25%. Suggest immediate fungicide application (Mancozeb @2.5g/L) with 50m buffer zone treatment. Expected recovery: +8% yield within 7-14 days. Estimated cost: $450. Potential loss prevented: $12,500.',
    priority: 'critical',
    action: 'Apply fungicide immediately',
    impact: 'Prevents 25% yield loss in affected area'
  },
  {
    id: 2,
    condition: 'Low Plant Density',
    zone: 'Zone B',
    area: '2,490 Ha',
    severity: 'Moderate',
    suggestion: '🌾 Sparse plant cover detected in Zone B (2,490 Ha). Current density: 58%. Recommended: Re-sow sparse areas or increase irrigation by 15-20%. Expected gain: +12% yield improvement. Intervention cost: $125,000. Expected return: $83,664 additional revenue.',
    priority: 'high',
    action: 'Re-sow or increase irrigation',
    impact: '+12% yield improvement potential'
  },
  {
    id: 3,
    condition: 'Upcoming Rain',
    timing: '3 hours',
    severity: 'Medium',
    suggestion: '🌧️ Rain expected within 3 hours (45% probability, 14:00-17:00). Delay all pesticide spray operations. Ideal window: Tomorrow 6-10 AM when conditions are clear, wind speed optimal, and humidity low. This ensures maximum spray effectiveness and prevents wash-off.',
    priority: 'high',
    action: 'Reschedule spray to tomorrow 6-10 AM',
    impact: 'Prevents spray waste and ensures effectiveness'
  },
  {
    id: 4,
    condition: 'High NDVI - Optimal Health',
    zone: 'Zone A',
    area: '8,745 Ha',
    severity: 'None',
    suggestion: '✅ Zone A shows excellent vegetation health (8,745 Ha, 70.2% of farm). NDVI range: 0.65-0.89 indicates robust crop growth. Maintain current irrigation and fertilization schedules. This zone is on track for optimal yield. No intervention needed.',
    priority: 'low',
    action: 'Maintain current practices',
    impact: 'Sustains optimal yield performance'
  },
  {
    id: 5,
    condition: 'Critical Stress Zone',
    zone: 'Zone C',
    area: '1,215 Ha',
    severity: 'Critical',
    suggestion: '🚨 Zone C in critical condition (1,215 Ha, 9.8% of farm). Low NDVI (0.32-0.44) indicates severe stress. Immediate action: Soil testing, targeted fertilization, disease treatment. Without intervention: 25-30% yield loss estimated. With proper treatment: +18% yield recovery possible. Total intervention cost: $150,000. Expected return: $153,216.',
    priority: 'critical',
    action: 'Immediate comprehensive intervention',
    impact: 'Prevents 25-30% yield loss, enables recovery'
  },
  {
    id: 6,
    condition: 'Optimal Spray Window',
    timing: 'Tomorrow 6-10 AM',
    severity: 'None',
    suggestion: '✅ Optimal spray window identified for tomorrow morning (6-10 AM). Clear conditions expected with low wind speed (8 km/h), perfect for pesticide application. Plan Zone C treatment during this window for maximum effectiveness. Expected control: 85%.',
    priority: 'medium',
    action: 'Schedule spray for tomorrow 6-10 AM',
    impact: 'Maximum spray effectiveness (85% control)'
  }
]

export const analysisStatus = {
  ndvi: { completed: true, timestamp: '2024-01-15T09:00:00Z', status: 'healthy' },
  zoneAnalysis: { completed: true, timestamp: '2024-01-15T09:15:00Z', status: 'complete' },
  diseaseDetection: { completed: true, timestamp: '2024-01-15T09:30:00Z', status: 'disease_detected' },
  densityAnalysis: { completed: true, timestamp: '2024-01-15T09:45:00Z', status: 'moderate' },
  sprayPlan: { completed: true, timestamp: '2024-01-15T10:00:00Z', status: 'recommended' },
  weather: { completed: true, timestamp: '2024-01-15T10:15:00Z', status: 'monitoring' },
  profitability: { completed: true, timestamp: '2024-01-15T10:30:00Z', status: 'calculated' }
}

