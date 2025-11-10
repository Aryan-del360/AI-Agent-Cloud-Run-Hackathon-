import React, { useState } from 'react'
import { createCampaign } from '../lib/api'

export default function CampaignForm() {
  const [name, setName] = useState('')
  const [message, setMessage] = useState('')
  const [status, setStatus] = useState<string | null>(null)

  async function submit() {
    setStatus('creating')
    try {
      await createCampaign({ name, message })
      setStatus('created')
    } catch (e) {
      setStatus('error')
    }
  }

  return (
    <div>
      <div>
        <input placeholder="Campaign name" value={name} onChange={e => setName(e.target.value)} />
      </div>
      <div>
        <textarea placeholder="Message" value={message} onChange={e => setMessage(e.target.value)} />
      </div>
      <div>
        <button onClick={submit}>Create</button>
        {status && <span style={{ marginLeft: 8 }}>{status}</span>}
      </div>
    </div>
  )
}
