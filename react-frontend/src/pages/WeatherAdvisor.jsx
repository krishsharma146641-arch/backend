import React, { useState } from 'react'
import { Cloud, CloudRain, Sun, Wind, Droplets, AlertTriangle, CheckCircle, Calendar } from 'lucide-react'
import AgenticAI from '../components/AgenticAI'
import ProgressLoader from '../components/ProgressLoader'
import { weatherData, aiSuggestions } from '../data/mockData'

export default function WeatherAdvisor() {
  const [latitude, setLatitude] = useState('40.7128')
  const [longitude, setLongitude] = useState('-74.0060')
  const [isLoading, setIsLoading] = useState(false)
  const [checked, setChecked] = useState(false)

  const handleCheckWeather = () => {
    setIsLoading(true)
    setTimeout(() => {
      setIsLoading(false)
      setChecked(true)
    }, 1500)
  }

  const weatherIcon = {
    'Clear': Sun,
    'Partly Cloudy': Cloud,
    'Light Rain': CloudRain,
    'Rain': CloudRain,
  }

  const CurrentWeatherIcon = weatherIcon[weatherData.current.condition] || Cloud

  const forecastCards = [
    {
      period: 'Current',
      condition: weatherData.current.condition,
      temp: weatherData.current.temperature,
      humidity: weatherData.current.humidity,
      windSpeed: weatherData.current.windSpeed,
      precipitation: weatherData.current.precipitation,
      recommendation: 'Current conditions are suitable for field operations.'
    },
    {
      period: 'Next 3 Hours',
      condition: weatherData.forecast.next3Hours.condition,
      probability: weatherData.forecast.next3Hours.probability,
      timing: weatherData.forecast.next3Hours.timing,
      recommendation: weatherData.forecast.next3Hours.recommendation,
      alert: true
    },
    {
      period: 'Next 24 Hours',
      condition: weatherData.forecast.next24Hours.condition,
      probability: weatherData.forecast.next24Hours.probability,
      timing: weatherData.forecast.next24Hours.timing,
      recommendation: weatherData.forecast.next24Hours.recommendation,
      optimal: true
    }
  ]

  return (
    <div className="space-y-6">
      <ProgressLoader isLoading={isLoading} message="Checking weather conditions..." />
      
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-2">Weather Advisor</h1>
        <p className="text-gray-600">Rain-safe spray timing and weather monitoring for optimal field operations</p>
      </div>

      {/* Location Input */}
      <div className="card">
        <h2 className="text-xl font-bold text-gray-900 mb-4">Farm Location</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Latitude
            </label>
            <input
              type="text"
              value={latitude}
              onChange={(e) => setLatitude(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              placeholder="40.7128"
            />
          </div>
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Longitude
            </label>
            <input
              type="text"
              value={longitude}
              onChange={(e) => setLongitude(e.target.value)}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              placeholder="-74.0060"
            />
          </div>
        </div>
        <button
          onClick={handleCheckWeather}
          className="mt-4 btn-primary"
        >
          Check Weather Conditions
        </button>
      </div>

      {/* Weather Forecast Cards */}
      {checked && (
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {forecastCards.map((forecast, index) => {
            const Icon = weatherIcon[forecast.condition] || Cloud
            const isAlert = forecast.alert
            const isOptimal = forecast.optimal
            
            return (
              <div
                key={forecast.period}
                className={`card card-hover border-2 animate-fade-in ${
                  isAlert ? 'border-red-200 bg-red-50' :
                  isOptimal ? 'border-green-200 bg-green-50' :
                  'border-gray-200'
                }`}
              >
                <div className="flex items-center justify-between mb-4">
                  <h3 className="text-lg font-bold text-gray-900">{forecast.period}</h3>
                  {isAlert && <AlertTriangle className="w-6 h-6 text-red-600" />}
                  {isOptimal && <CheckCircle className="w-6 h-6 text-green-600" />}
                </div>
                
                <div className="flex items-center space-x-4 mb-4">
                  <div className="w-16 h-16 bg-gray-100 rounded-lg flex items-center justify-center">
                    <Icon className="w-8 h-8 text-gray-600" />
                  </div>
                  <div>
                    <p className="text-2xl font-bold text-gray-900">{forecast.condition}</p>
                    {forecast.temp && (
                      <p className="text-lg text-gray-600">{forecast.temp}°C</p>
                    )}
                  </div>
                </div>
                
                <div className="space-y-2 text-sm mb-4">
                  {forecast.humidity && (
                    <div className="flex items-center space-x-2">
                      <Droplets className="w-4 h-4 text-blue-600" />
                      <span>Humidity: {forecast.humidity}%</span>
                    </div>
                  )}
                  {forecast.windSpeed && (
                    <div className="flex items-center space-x-2">
                      <Wind className="w-4 h-4 text-gray-600" />
                      <span>Wind: {forecast.windSpeed} km/h</span>
                    </div>
                  )}
                  {forecast.probability && (
                    <div className="flex items-center space-x-2">
                      <CloudRain className="w-4 h-4 text-blue-600" />
                      <span>Rain Probability: {forecast.probability}%</span>
                    </div>
                  )}
                  {forecast.timing && (
                    <div className="flex items-center space-x-2">
                      <Calendar className="w-4 h-4 text-gray-600" />
                      <span>{forecast.timing}</span>
                    </div>
                  )}
                </div>
                
                <div className={`pt-4 border-t ${
                  isAlert ? 'border-red-200' :
                  isOptimal ? 'border-green-200' :
                  'border-gray-200'
                }`}>
                  <p className={`text-sm leading-relaxed ${
                    isAlert ? 'text-red-800' :
                    isOptimal ? 'text-green-800' :
                    'text-gray-700'
                  }`}>
                    {forecast.recommendation}
                  </p>
                </div>
              </div>
            )
          })}
        </div>
      )}

      {/* Current Weather Details */}
      {checked && (
        <div className="card">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Current Weather Conditions</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            <div className="text-center p-4 bg-gray-50 rounded-lg">
              <Cloud className="w-8 h-8 text-gray-600 mx-auto mb-2" />
              <p className="text-sm text-gray-600">Condition</p>
              <p className="text-lg font-semibold text-gray-900">{weatherData.current.condition}</p>
            </div>
            <div className="text-center p-4 bg-gray-50 rounded-lg">
              <Sun className="w-8 h-8 text-yellow-600 mx-auto mb-2" />
              <p className="text-sm text-gray-600">Temperature</p>
              <p className="text-lg font-semibold text-gray-900">{weatherData.current.temperature}°C</p>
            </div>
            <div className="text-center p-4 bg-gray-50 rounded-lg">
              <Droplets className="w-8 h-8 text-blue-600 mx-auto mb-2" />
              <p className="text-sm text-gray-600">Humidity</p>
              <p className="text-lg font-semibold text-gray-900">{weatherData.current.humidity}%</p>
            </div>
            <div className="text-center p-4 bg-gray-50 rounded-lg">
              <Wind className="w-8 h-8 text-gray-600 mx-auto mb-2" />
              <p className="text-sm text-gray-600">Wind Speed</p>
              <p className="text-lg font-semibold text-gray-900">{weatherData.current.windSpeed} km/h</p>
            </div>
          </div>
        </div>
      )}

      {/* Weather Alerts */}
      {checked && weatherData.alerts.length > 0 && (
        <div className="card border-2 border-red-200 bg-red-50">
          <div className="flex items-center space-x-3 mb-4">
            <AlertTriangle className="w-6 h-6 text-red-600" />
            <h2 className="text-xl font-bold text-gray-900">Weather Alerts</h2>
          </div>
          {weatherData.alerts.map((alert, index) => (
            <div key={index} className="mb-3 p-4 bg-white rounded-lg border border-red-200">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <p className="font-semibold text-red-900 mb-1">{alert.message}</p>
                  <p className="text-sm text-red-800">{alert.action}</p>
                </div>
                <span className={`badge ${
                  alert.severity === 'warning' ? 'badge-warning' : 'badge-danger'
                }`}>
                  {alert.severity.toUpperCase()}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* 7-Day Forecast Summary */}
      {checked && (
        <div className="card">
          <h2 className="text-xl font-bold text-gray-900 mb-4">7-Day Forecast Summary</h2>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div className="p-4 bg-blue-50 rounded-lg">
              <p className="text-sm text-gray-600 mb-1">Rainy Days</p>
              <p className="text-3xl font-bold text-blue-600">{weatherData.forecast.next7Days.rainyDays}</p>
            </div>
            <div className="p-4 bg-green-50 rounded-lg">
              <p className="text-sm text-gray-600 mb-1">Optimal Spray Days</p>
              <p className="text-3xl font-bold text-green-600">{weatherData.forecast.next7Days.optimalSprayDays}</p>
            </div>
            <div className="p-4 bg-gray-50 rounded-lg">
              <p className="text-sm text-gray-700 leading-relaxed">{weatherData.forecast.next7Days.insight}</p>
            </div>
          </div>
        </div>
      )}

      {/* Agentic AI Suggestions */}
      {checked && (
        <AgenticAI suggestions={aiSuggestions.filter(s => s.condition.includes('Rain') || s.condition.includes('Spray'))} />
      )}
    </div>
  )
}

