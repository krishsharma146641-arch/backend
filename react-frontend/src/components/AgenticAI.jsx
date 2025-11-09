import React from 'react'
import { AlertTriangle, CheckCircle, CloudRain, Lightbulb } from 'lucide-react'

const iconMap = {
  critical: AlertTriangle,
  high: AlertTriangle,
  medium: CloudRain,
  low: CheckCircle,
}

const colorMap = {
  critical: 'bg-red-50 border-red-200 text-red-800',
  high: 'bg-orange-50 border-orange-200 text-orange-800',
  medium: 'bg-yellow-50 border-yellow-200 text-yellow-800',
  low: 'bg-green-50 border-green-200 text-green-800',
}

const iconColorMap = {
  critical: 'text-red-600',
  high: 'text-orange-600',
  medium: 'text-yellow-600',
  low: 'text-green-600',
}

export default function AgenticAI({ suggestions }) {
  const sortedSuggestions = suggestions.sort((a, b) => {
    const priorityOrder = { critical: 0, high: 1, medium: 2, low: 3 }
    return priorityOrder[a.priority] - priorityOrder[b.priority]
  })

  return (
    <div className="mt-8">
      <div className="flex items-center space-x-3 mb-6">
        <div className="w-10 h-10 bg-gradient-to-br from-purple-500 to-indigo-600 rounded-lg flex items-center justify-center">
          <Lightbulb className="w-6 h-6 text-white" />
        </div>
        <div>
          <h2 className="text-2xl font-bold text-gray-900">🤖 Agentic AI Suggestions</h2>
          <p className="text-sm text-gray-600">Context-aware recommendations for your farm</p>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {sortedSuggestions.map((suggestion, index) => {
          const Icon = iconMap[suggestion.priority] || Lightbulb
          const bgColor = colorMap[suggestion.priority] || 'bg-gray-50'
          const iconColor = iconColorMap[suggestion.priority] || 'text-gray-600'

          return (
            <div 
              key={suggestion.id}
              className={`card card-hover border-2 ${bgColor} animate-fade-in`}
              style={{ animationDelay: `${index * 0.1}s` }}
            >
              <div className="flex items-start space-x-4">
                <div className={`flex-shrink-0 w-12 h-12 rounded-lg flex items-center justify-center ${bgColor.replace('50', '100')}`}>
                  <Icon className={`w-6 h-6 ${iconColor}`} />
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center justify-between mb-2">
                    <h3 className="text-lg font-semibold text-gray-900">{suggestion.condition}</h3>
                    <span className={`badge ${
                      suggestion.priority === 'critical' ? 'badge-danger' :
                      suggestion.priority === 'high' ? 'badge-warning' :
                      suggestion.priority === 'medium' ? 'badge-info' :
                      'badge-success'
                    }`}>
                      {suggestion.priority.toUpperCase()}
                    </span>
                  </div>
                  
                  {suggestion.zone && (
                    <p className="text-sm text-gray-600 mb-2">
                      <span className="font-medium">Location:</span> {suggestion.zone}
                      {suggestion.area && ` (${suggestion.area})`}
                    </p>
                  )}
                  
                  {suggestion.timing && (
                    <p className="text-sm text-gray-600 mb-2">
                      <span className="font-medium">Timing:</span> {suggestion.timing}
                    </p>
                  )}
                  
                  <p className="text-sm text-gray-700 mb-3 leading-relaxed">
                    {suggestion.suggestion}
                  </p>
                  
                  <div className="flex items-center justify-between pt-3 border-t border-gray-200">
                    <div>
                      <p className="text-xs font-semibold text-gray-600 uppercase">Recommended Action</p>
                      <p className="text-sm font-medium text-gray-900">{suggestion.action}</p>
                    </div>
                    <div className="text-right">
                      <p className="text-xs font-semibold text-gray-600 uppercase">Impact</p>
                      <p className="text-sm font-medium text-primary-600">{suggestion.impact}</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
