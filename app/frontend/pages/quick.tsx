import { useEffect, useState } from 'react'
import Header from '../components/Header'
import { useRouter } from 'next/router'

export default function QuickScreen() {
  const router = useRouter()
  const { session_id } = router.query as { session_id?: string }
  const [status, setStatus] = useState('idle')
  const [logs, setLogs] = useState<string[]>([])

  useEffect(() => {
    if (!session_id) return
  }, [session_id])

  async function completeTask(task_type: string, metrics: any) {
    await fetch('http://localhost:8000/api/task/complete', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id, task_type, metrics_json: metrics })
    })
    setLogs(l => [...l, `${task_type} done`])
  }

  async function runMockFlow() {
    if (!session_id) return
    setStatus('running')
    await completeTask('picture', { duration_s: 60 })
    await completeTask('fluency', { unique_items: 14 })
    await completeTask('recall', { recalled: 2 })
    await completeTask('stroop', { accuracy: 0.92, interference: 280 })
    await completeTask('trailsA', { total_ms: 52000, errors: 1 })
    await completeTask('trailsB', { total_ms: 78000, errors: 2 })
    await completeTask('nback', { hit_rate: 0.8, false_alarm: 0.2 })
    const res = await fetch('http://localhost:8000/api/score', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id })
    })
    const data = await res.json()
    router.push(`/results?session_id=${session_id}&risk=${data.risk}&band=${data.band}`)
  }

  return (
    <div>
      <Header />
      <div className="container">
        <h2>Quick Screen</h2>
        <p>About 5–7 minutes. In demo, use mocked tasks (no mic).</p>
        <button className="btn" onClick={runMockFlow} disabled={!session_id || status==='running'}>Run Demo Flow</button>
        <ul>
          {logs.map((l,i)=> <li key={i}>{l}</li>)}
        </ul>
      </div>
    </div>
  )
}
