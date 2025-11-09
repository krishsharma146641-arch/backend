import React, { useState } from 'react'
import { BarChart3 } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts'
import AgenticAI from '../components/AgenticAI'
import { ndviData, diseaseData, densityData, sprayData, aiSuggestions } from '../data/mockData'

const COLORS = ['#22c55e', '#f59e0b', '#ef4444']

export default function ZoneAnalysis() {
  const [selectedZone, setSelectedZone] = useState('all')

  const zoneData = [
    { name: 'Zone A', area: ndviData.zones.zoneA.area, percentage: ndviData.zones.zoneA.percentage, status: 'Healthy' },
    { name: 'Zone B', area: ndviData.zones.zoneB.area, percentage: ndviData.zones.zoneB.percentage, status: 'Mild Stress' },
    { name: 'Zone C', area: ndviData.zones.zoneC.area, percentage: ndviData.zones.zoneC.percentage, status: 'High Stress' },
  ]

  const densityDataChart = [
    { name: 'Zone A', density: densityData.byZone.zoneA.density, optimal: 85 },
    { name: 'Zone B', density: densityData.byZone.zoneB.density, optimal: 85 },
    { name: 'Zone C', density: densityData.byZone.zoneC.density, optimal: 85 },
  ]

  const zones = [
    {
      ...ndviData.zones.zoneA,
      density: densityData.byZone.zoneA,
      color: 'green'
    },
    {
      ...ndviData.zones.zoneB,
      density: densityData.byZone.zoneB,
      color: 'yellow'
    },
    {
      ...ndviData.zones.zoneC,
      density: densityData.byZone.zoneC,
      disease: diseaseData,
      color: 'red'
    }
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Zone Analysis</h1>
        <p className="text-gray-600">Detailed analysis of farm zones with stress levels and recommendations</p>
      </div>

      {/* Zone Overview Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {zones.map((zone, index) => {
          const isCritical = zone.status === 'critical'
          const hasDisease = zone.disease && zone.disease.detected
          
          return (
            <div
              key={zone.name}
              className={`card card-hover border-2 animate-fade-in ${
                zone.color === 'green' ? 'border-green-200 bg-green-50' :
                zone.color === 'yellow' ? 'border-yellow-200 bg-yellow-50' :
                'border-red-200 bg-red-50'
              }`}
            >
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-xl font-bold text-gray-900">{zone.name}</h3>
                {isCritical && (
                  <span className="badge badge-danger">Critical</span>
                )}
                {hasDisease && (
                  <span className="badge badge-warning">Disease Detected</span>
                )}
              </div>
              
              <div className="space-y-3">
                <div>
                  <p className="text-sm text-gray-600">Area Coverage</p>
                  <p className="text-2xl font-bold text-gray-900">
                    {zone.area.toLocaleString()} Ha
                  </p>
                  <p className="text-sm text-gray-600">{zone.percentage}% of total farm</p>
                </div>
                
                <div>
                  <p className="text-sm text-gray-600">NDVI Range</p>
                  <p className="text-lg font-semibold text-gray-900">{zone.ndviRange}</p>
                </div>
                
                <div>
                  <p className="text-sm text-gray-600">Plant Density</p>
                  <p className="text-lg font-semibold text-gray-900">
                    {zone.density.density}% {zone.density.status === 'optimal' ? '✅' : zone.density.status === 'low' ? '⚠️' : '🚨'}
                  </p>
                </div>
                
                <div className="pt-3 border-t border-gray-200">
                  <p className="text-sm text-gray-700 leading-relaxed">{zone.insight}</p>
                </div>
                
                {zone.density.insight && (
                  <div className="pt-3 border-t border-gray-200">
                    <p className="text-sm font-medium text-gray-900 mb-1">Density Analysis:</p>
                    <p className="text-sm text-gray-700 leading-relaxed">{zone.density.insight}</p>
                  </div>
                )}
                
                {hasDisease && (
                  <div className="pt-3 border-t border-red-300 bg-red-50 rounded-lg p-3">
                    <p className="text-sm font-bold text-red-900 mb-2">🚨 Disease Alert</p>
                    <p className="text-sm text-red-800 mb-2">
                      <strong>{zone.disease.disease}</strong> detected in {zone.disease.affectedArea} Ha
                    </p>
                    <p className="text-sm text-red-700 mb-2">{zone.disease.details.impact}</p>
                    <p className="text-sm font-semibold text-red-900">
                      Yield Loss Risk: {zone.disease.details.economicImpact.yieldLoss}%
                    </p>
                    <p className="text-sm text-red-800">
                      Potential Revenue Loss: ${zone.disease.details.economicImpact.revenueLoss.toLocaleString()}
                    </p>
                    <div className="mt-3 pt-3 border-t border-red-200">
                      <p className="text-xs font-semibold text-red-900 uppercase mb-1">Immediate Action Required</p>
                      <p className="text-sm text-red-800">{zone.disease.details.treatment.immediate}</p>
                      <p className="text-sm text-red-700 mt-2">
                        Expected Recovery: +{zone.disease.details.treatment.expectedRecovery}% yield within {zone.disease.details.treatment.timeframe}
                      </p>
                    </div>
                  </div>
                )}
              </div>
            </div>
          )
        })}
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Area Distribution */}
        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Zone Area Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={zoneData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percentage }) => `${name}: ${percentage}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="percentage"
              >
                {zoneData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index]} />
                ))}
              </Pie>
              <Tooltip />
              <Legend />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Density Comparison */}
        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Plant Density by Zone</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={densityDataChart}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis domain={[0, 100]} />
              <Tooltip />
              <Legend />
              <Bar dataKey="density" fill="#8b5cf6" name="Current Density %" />
              <Bar dataKey="optimal" fill="#22c55e" name="Optimal Density %" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Spray Plan Details */}
      {selectedZone === 'all' || selectedZone === 'zoneC' ? (
        <div className="card border-2 border-blue-200 bg-blue-50">
          <div className="flex items-center space-x-3 mb-4">
            <BarChart3 className="w-6 h-6 text-blue-600" />
            <h3 className="text-xl font-bold text-gray-900">Spray Plan Recommendation</h3>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="font-semibold text-gray-900 mb-3">Treatment Details</h4>
              <div className="space-y-2 text-sm">
                <p><strong>Pesticide:</strong> {sprayData.recommendation.pesticide}</p>
                <p><strong>Dose:</strong> {sprayData.recommendation.dose} g/L</p>
                <p><strong>Water Volume:</strong> {sprayData.recommendation.waterVolume} L/Ha</p>
                <p><strong>Target Area:</strong> {sprayData.recommendation.targetArea} Ha</p>
                <p><strong>Method:</strong> {sprayData.recommendation.applicationMethod}</p>
                <p><strong>Timing:</strong> {sprayData.recommendation.timing}</p>
              </div>
            </div>
            
            <div>
              <h4 className="font-semibold text-gray-900 mb-3">Cost Analysis</h4>
              <div className="space-y-2 text-sm">
                <p><strong>Total Cost:</strong> ${sprayData.cost.totalCost.toLocaleString()}</p>
                <p><strong>Cost per Hectare:</strong> ${sprayData.cost.costPerHectare.toFixed(2)}</p>
                <div className="pt-2 border-t border-gray-200">
                  <p className="text-green-700 font-semibold">
                    💰 Savings vs Blanket Spray: ${sprayData.cost.savings.vsBlanketSpray.toLocaleString()}
                  </p>
                  <p className="text-sm text-gray-700">{sprayData.cost.savings.insight}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      ) : null}

      {/* Agentic AI Suggestions */}
      <AgenticAI suggestions={aiSuggestions.filter(s => s.zone && s.zone.includes('Zone'))} />
    </div>
  )
}

