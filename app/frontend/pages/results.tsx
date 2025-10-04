import Header from '../components/Header'
import { useRouter } from 'next/router'

export default function Results() {
  const router = useRouter()
  const { session_id, risk, band } = router.query as any
  const pdfUrl = session_id ? `http://localhost:8000/api/session/${session_id}/report.pdf` : '#'
  return (
    <div>
      <Header />
      <div className="container">
        <h2>Results</h2>
        {risk && band ? (
          <>
            <p>Risk: <strong>{risk}</strong> ({band})</p>
            <a className="btn" href={pdfUrl} target="_blank" rel="noreferrer">Download PDF</a>
          </>
        ) : (
          <p>No results yet.</p>
        )}
      </div>
    </div>
  )
}
