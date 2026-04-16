import LoanForm from '@/components/LoanForm'

export default function Home() {
  return (
    <main className="min-h-screen py-12 px-4">
      <div className="flex flex-col items-center justify-center">
        <div className="text-center mb-12">
          <h1 className="text-5xl font-bold text-white mb-4 flex items-center justify-center gap-3">
            <span>🛡️</span>
            LoanGuard
          </h1>
          <p className="text-xl text-white opacity-90">
            Intelligent Loan Default Risk Assessment
          </p>
        </div>

        <LoanForm />

        <div className="mt-12 text-center text-white opacity-75 text-sm">
          <p>Built with FastAPI, Next.js, and Machine Learning</p>
        </div>
      </div>
    </main>
  )
}
