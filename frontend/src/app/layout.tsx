import type { Metadata } from 'next'
import './globals.css'

export const metadata: Metadata = {
  title: 'LoanGuard',
  description: 'Loan Default Risk Assessment Tool',
  icons: {
    icon: 'data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><text y="20" font-size="20">🛡️</text></svg>',
  },
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body>
        {children}
      </body>
    </html>
  )
}
