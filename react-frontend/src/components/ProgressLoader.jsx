import React from 'react'

export default function ProgressLoader({ isLoading, message = 'Processing...' }) {
  if (!isLoading) return null

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 animate-fade-in">
      <div className="bg-white rounded-lg p-8 max-w-md w-full mx-4 shadow-xl animate-slide-up">
        <div className="flex flex-col items-center">
          <div className="relative w-16 h-16 mb-4">
            <div className="absolute inset-0 border-4 border-primary-200 rounded-full" />
            <div 
              className="absolute inset-0 border-4 border-primary-600 rounded-full border-t-transparent animate-spin"
              style={{ animationDuration: '1s' }}
            />
          </div>
          <p className="text-lg font-semibold text-gray-900">{message}</p>
          <p className="text-sm text-gray-600 mt-2">Please wait while we process your data...</p>
        </div>
      </div>
    </div>
  )
}

