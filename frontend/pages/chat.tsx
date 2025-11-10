import React, { useState } from 'react'
import { sendChatMessage, getChatHistory } from '../lib/api'

export default function ChatPage() {
  const [sessionId] = useState('demo-session')
  const [message, setMessage] = useState('')
  const [history, setHistory] = useState<any[]>([])

  async function send() {
    if (!message) return
    const res = await sendChatMessage(sessionId, message)
    setHistory(prev => [...prev, { user: message, bot: res }])
    setMessage('')
  }

  return (
    <main style={{ padding: 18 }}>
      <h2>Chat with Agents</h2>
      <div style={{ marginBottom: 8 }}>
        <input value={message} onChange={e => setMessage(e.target.value)} placeholder="Say something" style={{ width: '60%' }} />
        <button onClick={send} style={{ marginLeft: 8 }}>Send</button>
      </div>
      <section>
        {history.map((h, i) => (
          <div key={i} style={{ marginBottom: 10 }}>
            <div><strong>You:</strong> {h.user}</div>
            <div><strong>Bot:</strong> {JSON.stringify(h.bot)}</div>
          </div>
        ))}
      </section>
    </main>
  )
}
