import React from 'react'
import Link from 'next/link'

export default function Home() {
  return (
    <main style={{ padding: 24, fontFamily: 'Inter, system-ui' }}>
      <h1>AI Agent Demo Dashboard</h1>
      <p>Lightweight frontend to orchestrate Cloud Run agents for the hackathon demo.</p>
      <ul>
        <li><Link href="/chat">Chat</Link></li>
        <li><Link href="/campaigns">Campaigns</Link></li>
        <li><Link href="/social">Social</Link></li>
        <li><Link href="/gallery">Gallery / Try-on</Link></li>
        <li><Link href="/checkout">Checkout</Link></li>
        <li><Link href="/admin">Admin</Link></li>
      </ul>
    </main>
  )
}
