import React from 'react'
import { CheckCircle, Clock, AlertCircle, XCircle } from 'lucide-react'

const statusConfig = {
  completed: {
    icon: CheckCircle,
    color: 'text-green-600',
    bgColor: 'bg-green-50',
    borderColor: 'border-green-200',
    label: 'Completed'
  },
  pending: {
    icon: Clock,
    color: 'text-yellow-600',
    bgColor: 'bg-yellow-50',
    borderColor: 'border-yellow-200',
    label: 'Pending'
  },
  warning: {
    icon: AlertCircle,
    color: 'text-orange-600',
    bgColor: 'bg-orange-50',
    borderColor: 'border-orange-200',
    label: 'Warning'
  },
  error: {
    icon: XCircle,
    color: 'text-red-600',
    bgColor: 'bg-red-50',
    borderColor: 'border-red-200',
    label: 'Error'
  }
}

export default function StatusCard({ title, status, timestamp, details, onClick }) {
  const config = statusConfig[status] || statusConfig.pending
  const Icon = config.icon

  return (
    <div
      onClick={onClick}
      className={`
        card card-hover cursor-pointer transition-transform duration-200 hover:scale-105
        ${config.bgColor} ${config.borderColor}
        border-2
      `}
    >
      <div className="flex items-start justify-between">
        <div className="flex-1">
          <div className="flex items-center space-x-3 mb-2">
            <Icon className={`w-6 h-6 ${config.color}`} />
            <h3 className="text-lg font-semibold text-gray-900">{title}</h3>
          </div>
          
          <span className={`badge ${
            status === 'completed' ? 'badge-success' :
            status === 'pending' ? 'badge-warning' :
            status === 'warning' ? 'badge-warning' :
            'badge-danger'
          }`}>
            {config.label}
          </span>
          
          {timestamp && (
            <p className="text-sm text-gray-600 mt-2">
              Last updated: {new Date(timestamp).toLocaleString()}
            </p>
          )}
          
          {details && (
            <p className="text-sm text-gray-700 mt-3 leading-relaxed">
              {details}
            </p>
          )}
        </div>
      </div>
    </div>
  )
}

