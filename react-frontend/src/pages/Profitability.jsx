import React from 'react'
import { DollarSign, TrendingUp, Calendar, Target } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, LineChart, Line } from 'recharts'
import AgenticAI from '../components/AgenticAI'
import { profitabilityData, aiSuggestions } from '../data/mockData'

export default function Profitability() {
  const profitChartData = [
    { name: 'Investment', value: profitabilityData.intervention.cost.total, type: 'Cost' },
    { name: 'Revenue Gain', value: profitabilityData.intervention.benefits.additionalRevenue, type: 'Return' },
    { name: 'Net Profit', value: profitabilityData.intervention.benefits.netProfit, type: 'Profit' },
  ]

  const zoneProfitData = [
    {
      name: 'Zone B',
      investment: profitabilityData.byZone.zoneB.interventionCost,
      return: profitabilityData.byZone.zoneB.revenueGain,
      netProfit: profitabilityData.byZone.zoneB.netProfit,
      yieldGain: profitabilityData.byZone.zoneB.yieldGain
    },
    {
      name: 'Zone C',
      investment: profitabilityData.byZone.zoneC.interventionCost,
      return: profitabilityData.byZone.zoneC.revenueGain,
      netProfit: profitabilityData.byZone.zoneC.netProfit,
      yieldGain: profitabilityData.byZone.zoneC.yieldGain
    }
  ]

  const roiData = [
    { zone: 'Zone B', roi: ((profitabilityData.byZone.zoneB.revenueGain - profitabilityData.byZone.zoneB.interventionCost) / profitabilityData.byZone.zoneB.interventionCost * 100).toFixed(1) },
    { zone: 'Zone C', roi: ((profitabilityData.byZone.zoneC.revenueGain - profitabilityData.byZone.zoneC.interventionCost) / profitabilityData.byZone.zoneC.interventionCost * 100).toFixed(1) },
    { zone: 'Overall', roi: profitabilityData.summary.roi.toFixed(1) },
  ]

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Profitability Analysis</h1>
        <p className="text-gray-600">ROI analysis and financial insights for farm interventions</p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <div className="card card-hover bg-gradient-to-br from-green-50 to-emerald-50 border-green-200 animate-fade-in">
          <div className="flex items-center justify-between mb-4">
            <DollarSign className="w-8 h-8 text-green-600" />
            <span className="badge badge-success">+{profitabilityData.summary.roi}% ROI</span>
          </div>
          <h3 className="text-sm font-medium text-gray-600 mb-1">Total Investment</h3>
          <p className="text-3xl font-bold text-gray-900">
            ${(profitabilityData.intervention.cost.total / 1000).toFixed(0)}K
          </p>
          <p className="text-xs text-gray-600 mt-2">
            Strategic intervention across stress zones
          </p>
        </div>

        <div className="card card-hover bg-gradient-to-br from-blue-50 to-cyan-50 border-blue-200 animate-fade-in" style={{ animationDelay: '0.1s' }}>
          <div className="flex items-center justify-between mb-4">
            <TrendingUp className="w-8 h-8 text-blue-600" />
            <span className="badge badge-info">Return</span>
          </div>
          <h3 className="text-sm font-medium text-gray-600 mb-1">Total Return</h3>
          <p className="text-3xl font-bold text-gray-900">
            ${(profitabilityData.intervention.benefits.additionalRevenue / 1000000).toFixed(2)}M
          </p>
          <p className="text-xs text-gray-600 mt-2">
            Additional revenue from interventions
          </p>
        </div>

        <div className="card card-hover bg-gradient-to-br from-purple-50 to-pink-50 border-purple-200 animate-fade-in" style={{ animationDelay: '0.2s' }}>
          <div className="flex items-center justify-between mb-4">
            <Target className="w-8 h-8 text-purple-600" />
            <span className="badge badge-success">Profit</span>
          </div>
          <h3 className="text-sm font-medium text-gray-600 mb-1">Net Profit</h3>
          <p className="text-3xl font-bold text-gray-900">
            ${(profitabilityData.intervention.benefits.netProfit / 1000).toFixed(0)}K
          </p>
          <p className="text-xs text-gray-600 mt-2">
            After all intervention costs
          </p>
        </div>

        <div className="card card-hover bg-gradient-to-br from-yellow-50 to-orange-50 border-yellow-200 animate-fade-in" style={{ animationDelay: '0.3s' }}>
          <div className="flex items-center justify-between mb-4">
            <Calendar className="w-8 h-8 text-yellow-600" />
            <span className="badge badge-warning">Timeline</span>
          </div>
          <h3 className="text-sm font-medium text-gray-600 mb-1">Payback Period</h3>
          <p className="text-3xl font-bold text-gray-900">
            {profitabilityData.summary.paybackPeriod}
          </p>
          <p className="text-xs text-gray-600 mt-2">
            Time to recover investment
          </p>
        </div>
      </div>

      {/* Summary Card */}
      <div className="card bg-gradient-to-r from-green-50 to-emerald-50 border-2 border-green-200">
        <div className="flex items-start space-x-4">
          <div className="w-12 h-12 bg-green-600 rounded-lg flex items-center justify-center flex-shrink-0">
            <TrendingUp className="w-6 h-6 text-white" />
          </div>
          <div className="flex-1">
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Profitability Summary</h2>
            <p className="text-gray-700 leading-relaxed mb-4">
              {profitabilityData.summary.insight}
            </p>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4">
              <div>
                <p className="text-sm text-gray-600">Total Investment</p>
                <p className="text-lg font-bold text-gray-900">
                  ${profitabilityData.summary.totalInvestment.toLocaleString()}
                </p>
              </div>
              <div>
                <p className="text-sm text-gray-600">Total Return</p>
                <p className="text-lg font-bold text-gray-900">
                  ${profitabilityData.summary.totalReturn.toLocaleString()}
                </p>
              </div>
              <div>
                <p className="text-sm text-gray-600">Net Profit</p>
                <p className="text-lg font-bold text-green-600">
                  ${profitabilityData.summary.netProfit.toLocaleString()}
                </p>
              </div>
              <div>
                <p className="text-sm text-gray-600">ROI</p>
                <p className="text-lg font-bold text-green-600">
                  {profitabilityData.summary.roi}%
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Profit Breakdown */}
        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Investment vs Return</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={profitChartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip formatter={(value) => `$${value.toLocaleString()}`} />
              <Legend />
              <Bar dataKey="value" fill="#22c55e" name="Amount (USD)" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* ROI by Zone */}
        <div className="card">
          <h3 className="text-xl font-bold text-gray-900 mb-4">ROI by Zone</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={roiData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="zone" />
              <YAxis />
              <Tooltip formatter={(value) => `${value}%`} />
              <Legend />
              <Bar dataKey="roi" fill="#8b5cf6" name="ROI %" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Zone-wise Profitability */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {/* Zone B */}
        <div className="card border-2 border-yellow-200 bg-yellow-50">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Zone B Profitability</h3>
          <div className="space-y-4">
            <div>
              <p className="text-sm text-gray-600 mb-1">Yield Gain</p>
              <p className="text-2xl font-bold text-gray-900">
                {profitabilityData.byZone.zoneB.yieldGain.toFixed(1)} tons
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Revenue Gain</p>
              <p className="text-2xl font-bold text-green-600">
                ${profitabilityData.byZone.zoneB.revenueGain.toLocaleString()}
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Intervention Cost</p>
              <p className="text-2xl font-bold text-red-600">
                ${profitabilityData.byZone.zoneB.interventionCost.toLocaleString()}
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Net Profit</p>
              <p className={`text-2xl font-bold ${
                profitabilityData.byZone.zoneB.netProfit >= 0 ? 'text-green-600' : 'text-red-600'
              }`}>
                ${profitabilityData.byZone.zoneB.netProfit.toLocaleString()}
              </p>
            </div>
            <div className="pt-4 border-t border-yellow-200">
              <p className="text-sm text-gray-700 leading-relaxed">
                {profitabilityData.byZone.zoneB.insight}
              </p>
            </div>
          </div>
        </div>

        {/* Zone C */}
        <div className="card border-2 border-red-200 bg-red-50">
          <h3 className="text-xl font-bold text-gray-900 mb-4">Zone C Profitability</h3>
          <div className="space-y-4">
            <div>
              <p className="text-sm text-gray-600 mb-1">Yield Gain</p>
              <p className="text-2xl font-bold text-gray-900">
                {profitabilityData.byZone.zoneC.yieldGain.toFixed(1)} tons
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Revenue Gain</p>
              <p className="text-2xl font-bold text-green-600">
                ${profitabilityData.byZone.zoneC.revenueGain.toLocaleString()}
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Intervention Cost</p>
              <p className="text-2xl font-bold text-red-600">
                ${profitabilityData.byZone.zoneC.interventionCost.toLocaleString()}
              </p>
            </div>
            <div>
              <p className="text-sm text-gray-600 mb-1">Net Profit</p>
              <p className={`text-2xl font-bold ${
                profitabilityData.byZone.zoneC.netProfit >= 0 ? 'text-green-600' : 'text-red-600'
              }`}>
                ${profitabilityData.byZone.zoneC.netProfit.toLocaleString()}
              </p>
            </div>
            <div className="pt-4 border-t border-red-200">
              <p className="text-sm text-gray-700 leading-relaxed">
                {profitabilityData.byZone.zoneC.insight}
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* Cost Breakdown */}
      <div className="card">
        <h3 className="text-xl font-bold text-gray-900 mb-4">Intervention Cost Breakdown</h3>
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="p-4 bg-blue-50 rounded-lg">
            <p className="text-sm text-gray-600 mb-1">Fertilization</p>
            <p className="text-2xl font-bold text-gray-900">
              ${(profitabilityData.intervention.cost.fertilization / 1000).toFixed(0)}K
            </p>
          </div>
          <div className="p-4 bg-green-50 rounded-lg">
            <p className="text-sm text-gray-600 mb-1">Pesticide</p>
            <p className="text-2xl font-bold text-gray-900">
              ${(profitabilityData.intervention.cost.pesticide / 1000).toFixed(0)}K
            </p>
          </div>
          <div className="p-4 bg-purple-50 rounded-lg">
            <p className="text-sm text-gray-600 mb-1">Irrigation</p>
            <p className="text-2xl font-bold text-gray-900">
              ${(profitabilityData.intervention.cost.irrigation / 1000).toFixed(0)}K
            </p>
          </div>
          <div className="p-4 bg-yellow-50 rounded-lg">
            <p className="text-sm text-gray-600 mb-1">Labor</p>
            <p className="text-2xl font-bold text-gray-900">
              ${(profitabilityData.intervention.cost.labor / 1000).toFixed(0)}K
            </p>
          </div>
        </div>
      </div>

      {/* Agentic AI Suggestions */}
      <AgenticAI suggestions={aiSuggestions.filter(s => s.condition.includes('Profit') || s.condition.includes('Loss') || s.condition.includes('Revenue'))} />
    </div>
  )
}

