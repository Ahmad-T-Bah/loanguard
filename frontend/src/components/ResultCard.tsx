interface RiskFactor {
  name: string
  importance: number
}

interface PredictionResult {
  risk_score: number
  recommendation: string
  confidence: number
  probability_of_default: number
  top_risk_factors: RiskFactor[]
}

interface ResultCardProps {
  result: PredictionResult
}

export default function ResultCard({ result }: ResultCardProps) {
  const getRecommendationColor = () => {
    switch (result.recommendation) {
      case 'Approve':
        return 'bg-green-100 border-green-300'
      case 'Review':
        return 'bg-yellow-100 border-yellow-300'
      case 'Deny':
        return 'bg-red-100 border-red-300'
      default:
        return 'bg-gray-100 border-gray-300'
    }
  }

  const getProgressBarColor = () => {
    if (result.risk_score < 25) return 'bg-green-500'
    if (result.risk_score < 55) return 'bg-yellow-500'
    return 'bg-red-500'
  }

  const getRecommendationTextColor = () => {
    switch (result.recommendation) {
      case 'Approve':
        return 'text-green-700'
      case 'Review':
        return 'text-yellow-700'
      case 'Deny':
        return 'text-red-700'
      default:
        return 'text-gray-700'
    }
  }

  return (
    <div className={`bg-white rounded-lg shadow-lg p-8 max-w-2xl border-l-4 ${getRecommendationColor()}`}>
      <div className="flex items-center justify-between mb-6">
        <h2 className="text-3xl font-bold text-gray-800">Risk Assessment Result</h2>
        <span className={`text-4xl font-bold ${getRecommendationTextColor()}`}>
          {result.recommendation}
        </span>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
        <div className="bg-gray-50 p-6 rounded-lg">
          <h3 className="text-sm font-semibold text-gray-600 uppercase mb-2">Risk Score</h3>
          <p className="text-4xl font-bold text-gray-900 mb-3">{result.risk_score}</p>
          <div className="progress-bar">
            <div
              className={`progress-fill ${getProgressBarColor()}`}
              style={{ width: `${result.risk_score}%` }}
            ></div>
          </div>
          <p className="text-xs text-gray-500 mt-2">0 = Low Risk, 100 = High Risk</p>
        </div>

        <div className="bg-gray-50 p-6 rounded-lg">
          <h3 className="text-sm font-semibold text-gray-600 uppercase mb-2">Confidence</h3>
          <p className="text-4xl font-bold text-gray-900 mb-2">{result.confidence}%</p>
          <h3 className="text-sm font-semibold text-gray-600 uppercase mb-2 mt-4">
            Probability of Default
          </h3>
          <p className="text-2xl font-bold text-gray-900">
            {(result.probability_of_default * 100).toFixed(2)}%
          </p>
        </div>
      </div>

      <div className="bg-gray-50 p-6 rounded-lg">
        <h3 className="text-lg font-semibold text-gray-800 mb-4">Top Risk Factors</h3>
        <ol className="space-y-2">
          {result.top_risk_factors.map((factor, idx) => (
            <li key={idx} className="flex items-center text-gray-700">
              <span className="bg-purple-600 text-white rounded-full w-7 h-7 flex items-center justify-center text-sm font-semibold mr-3">
                {idx + 1}
              </span>
              <span className="flex-1">{factor.name}</span>
              <span className="text-gray-600 font-mono text-sm">
                {(factor.importance * 100).toFixed(2)}%
              </span>
            </li>
          ))}
        </ol>
      </div>

      <div className="mt-6 p-4 bg-blue-50 border border-blue-200 rounded-lg text-sm text-blue-800">
        <strong>Decision Thresholds:</strong> Approve ({"<"} 25%), Review (25-55%), Deny ({">"}55%)
      </div>
    </div>
  )
}
