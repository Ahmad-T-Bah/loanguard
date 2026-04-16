'use client'

import { useState } from 'react'
import ResultCard from './ResultCard'

interface FormData {
  loan_amnt: string
  int_rate: string
  annual_inc: string
  dti: string
  delinq_2yrs: string
  fico_range_low: string
  open_acc: string
  revol_util: string
  term: string
}

interface PredictionResult {
  risk_score: number
  recommendation: string
  confidence: number
  probability_of_default: number
  top_risk_factors: Array<{
    name: string
    importance: number
  }>
}

const FIELD_LABELS: Record<keyof FormData, string> = {
  loan_amnt: 'Loan Amount ($)',
  int_rate: 'Interest Rate (%)',
  annual_inc: 'Annual Income ($)',
  dti: 'Debt-to-Income Ratio (%)',
  delinq_2yrs: 'Delinquencies (2yr)',
  fico_range_low: 'FICO Score',
  open_acc: 'Open Accounts',
  revol_util: 'Revolving Utilization (%)',
  term: 'Loan Term (months)',
}

const DEFAULT_VALUES: FormData = {
  loan_amnt: '15000',
  int_rate: '12',
  annual_inc: '80000',
  dti: '25',
  delinq_2yrs: '0',
  fico_range_low: '720',
  open_acc: '8',
  revol_util: '45',
  term: '60',
}

export default function LoanForm() {
  const [formData, setFormData] = useState<FormData>(DEFAULT_VALUES)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [result, setResult] = useState<PredictionResult | null>(null)

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target
    setFormData(prev => ({
      ...prev,
      [name]: value
    }))
    setError(null)
  }

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setLoading(true)
    setError(null)
    setResult(null)

    try {
      const payload = {
        loan_amnt: parseFloat(formData.loan_amnt),
        int_rate: parseFloat(formData.int_rate),
        annual_inc: parseFloat(formData.annual_inc),
        dti: parseFloat(formData.dti),
        delinq_2yrs: parseFloat(formData.delinq_2yrs),
        fico_range_low: parseFloat(formData.fico_range_low),
        open_acc: parseFloat(formData.open_acc),
        revol_util: parseFloat(formData.revol_util),
        term: parseFloat(formData.term),
      }

      const response = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
      })

      if (!response.ok) {
        throw new Error('API request failed')
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError(
        'Unable to reach the API. Make sure the backend is running on http://localhost:8000'
      )
      console.error('API Error:', err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="w-full">
      <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow-lg p-8 max-w-2xl">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {(Object.keys(formData) as Array<keyof FormData>).map(field => (
            <div key={field}>
              <label htmlFor={field} className="block text-sm font-medium text-gray-700 mb-2">
                {FIELD_LABELS[field]}
              </label>
              <input
                id={field}
                type="number"
                name={field}
                value={formData[field]}
                onChange={handleChange}
                step="any"
                required
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-purple-500 focus:border-transparent outline-none transition"
              />
            </div>
          ))}
        </div>

        {error && (
          <div className="mt-6 p-4 bg-red-100 border border-red-400 text-red-700 rounded-lg">
            {error}
          </div>
        )}

        <button
          type="submit"
          disabled={loading}
          className="mt-8 w-full bg-gradient-to-r from-purple-600 to-pink-600 text-white font-semibold py-3 rounded-lg hover:shadow-lg transition disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {loading ? 'Analyzing...' : 'Get Risk Assessment'}
        </button>
      </form>

      {result && (
        <div className="mt-8 fade-in">
          <ResultCard result={result} />
        </div>
      )}
    </div>
  )
}
