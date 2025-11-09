import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { 
  BarChart3,
  Sprout,
  DollarSign,
  Activity
} from 'lucide-react'
import StatusCard from '../components/StatusCard'
import AgenticAI from '../components/AgenticAI'
import ProgressLoader from '../components/ProgressLoader'
import { analysisStatus, farmStats, ndviData, aiSuggestions } from '../data/mockData'

export default function Home() {
  const navigate = useNavigate()
  const [isLoading, setIsLoading] = useState(false)

  const handleCardClick = (route) => {
    setIsLoading(true)
    setTimeout(() => {
      setIsLoading(false)
      navigate(route)
    }, 800)
  }

  const stats = [
    {
      title: 'Total Farm Area',
      value: farmStats.totalArea.toLocaleString(),
      unit: 'Ha',
      icon: Sprout,
      color: 'text-green-600',
      bgColor: 'bg-green-50',
      change: '+2.5%',
      changeType: 'positive'
    },
    {
      title: 'Average NDVI',
      value: (ndviData.overall.mean * 100).toFixed(1),
      unit: '%',
      icon: Activity,
      color: 'text-blue-600',
      bgColor: 'bg-blue-50',
      change: '+5.2%',
      changeType: 'positive',
      insight: ndviData.overall.insight
    },
    {
      title: 'Active Fields',
      value: farmStats.activeFields,
      unit: 'Fields',
      icon: BarChart3,
      color: 'text-purple-600',
      bgColor: 'bg-purple-50',
      change: 'Stable',
      changeType: 'neutral'
    },
    {
      title: 'Expected Revenue',
      value: '$14.6M',
      unit: '',
      icon: DollarSign,
      color: 'text-emerald-600',
      bgColor: 'bg-emerald-50',
      change: '+12.8%',
      changeType: 'positive'
    }
  ]

  const analysisCards = [
    {
      title: 'NDVI Health Map',
      status: analysisStatus.ndvi.status === 'healthy' ? 'completed' : 'pending',
      timestamp: analysisStatus.ndvi.timestamp,
      details: ndviData.overall.insight,
      route: '/zone-analysis'
    },
    {
      title: 'Zone Analysis',
      status: analysisStatus.zoneAnalysis.status === 'complete' ? 'completed' : 'pending',
      timestamp: analysisStatus.zoneAnalysis.timestamp,
      details: 'Three zones identified: Zone A (70.2% - Healthy), Zone B (20% - Mild Stress), Zone C (9.8% - High Stress). Detailed analysis available.',
      route: '/zone-analysis'
    },
    {
      title: 'Disease Detection',
      status: analysisStatus.diseaseDetection.status === 'disease_detected' ? 'warning' : 'completed',
      timestamp: analysisStatus.diseaseDetection.timestamp,
      details: 'Leaf Rust detected in Zone C (0.4 Ha). High risk area requiring immediate intervention. Estimated yield loss risk: 25% if untreated.',
      route: '/zone-analysis'
    },
    {
      title: 'Density Analysis',
      status: analysisStatus.densityAnalysis.status === 'moderate' ? 'warning' : 'completed',
      timestamp: analysisStatus.densityAnalysis.timestamp,
      details: 'Average plant density: 72%. Zone B shows low density (58%) requiring attention. Zone C critical at 45%.',
      route: '/zone-analysis'
    },
    {
      title: 'Spray Plan',
      status: analysisStatus.sprayPlan.status === 'recommended' ? 'completed' : 'pending',
      timestamp: analysisStatus.sprayPlan.timestamp,
      details: 'Precision spray plan generated for Zone C. Mancozeb @ 2.5g/L recommended. Cost savings: $2,450 vs blanket spray.',
      route: '/zone-analysis'
    },
    {
      title: 'Weather Monitoring',
      status: analysisStatus.weather.status === 'monitoring' ? 'completed' : 'pending',
      timestamp: analysisStatus.weather.timestamp,
      details: 'Rain expected in 3 hours. Optimal spray window: Tomorrow 6-10 AM. Weather conditions monitored in real-time.',
      route: '/weather'
    },
    {
      title: 'Profitability Analysis',
      status: analysisStatus.profitability.status === 'calculated' ? 'completed' : 'pending',
      timestamp: analysisStatus.profitability.timestamp,
      details: 'ROI: 352.5%. Net profit: $969,502. Strategic intervention yields excellent returns for large-scale operations.',
      route: '/profitability'
    }
  ]

  return (
    <div className="space-y-6">
      <ProgressLoader isLoading={isLoading} message="Loading analysis..." />
      
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Farm Dashboard</h1>
        <p className="text-gray-600">Overview of your farm's health and analytics</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {stats.map((stat, index) => {
          const Icon = stat.icon
          return (
            <div
              key={stat.title}
              className={`card card-hover ${stat.bgColor} animate-fade-in`}
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <div className="flex items-center justify-between mb-4">
                <div className={`w-12 h-12 rounded-lg ${stat.bgColor} flex items-center justify-center`}>
                  <Icon className={`w-6 h-6 ${stat.color}`} />
                </div>
                {stat.changeType === 'positive' && (
                  <span className="badge badge-success">{stat.change}</span>
                )}
              </div>
              <h3 className="text-sm font-medium text-gray-600 mb-1">{stat.title}</h3>
              <p className="text-3xl font-bold text-gray-900">
                {stat.value} <span className="text-lg text-gray-500">{stat.unit}</span>
              </p>
              {stat.insight && (
                <p className="text-xs text-gray-600 mt-3 leading-relaxed">{stat.insight}</p>
              )}
            </div>
          )
        })}
      </div>

      {/* Analysis Status */}
      <div>
        <h2 className="text-2xl font-bold text-gray-900 mb-4">Analysis Status</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {analysisCards.map((card, index) => (
            <div
              key={card.title}
              className="animate-fade-in"
              style={{ animationDelay: `${index * 0.05}s` }}
            >
              <StatusCard
                title={card.title}
                status={card.status}
                timestamp={card.timestamp}
                details={card.details}
                onClick={() => handleCardClick(card.route)}
              />
            </div>
          ))}
        </div>
      </div>

      {/* Agentic AI Suggestions */}
      <AgenticAI suggestions={aiSuggestions} />
    </div>
  )
}

