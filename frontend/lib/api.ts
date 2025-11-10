import axios from 'axios'

const BASE = process.env.NEXT_PUBLIC_API_BASE_URL || ''
const client = axios.create({
  baseURL: BASE,
  timeout: 30_000,
  headers: {
    'Content-Type': 'application/json'
  }
})

// Chat / History
export async function sendChatMessage(sessionId: string, message: string) {
  const resp = await client.post(`/chatbot/send`, { session_id: sessionId, message })
  return resp.data
}

export async function getChatHistory(sessionId: string) {
  const resp = await client.get(`/history/${encodeURIComponent(sessionId)}`)
  return resp.data
}

// Campaigns
export async function createCampaign(payload: any) {
  const resp = await client.post(`/campaigns/create`, payload)
  return resp.data
}

export async function getCampaign(id: string) {
  const resp = await client.get(`/campaigns/${id}`)
  return resp.data
}

// Social posting
export async function postToSocial(payload: any) {
  const resp = await client.post(`/social/post`, payload)
  return resp.data
}

// Products & try-on
export async function listProducts() {
  const resp = await client.get('/products')
  return resp.data
}

export async function tryOn(productId: string, imageData: FormData) {
  const resp = await client.post(`/nano_banana/try-on/${productId}`, imageData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return resp.data
}

// Orders & payments
export async function createOrder(orderPayload: any) {
  const resp = await client.post('/orders/create', orderPayload)
  return resp.data
}

// Analytics
export async function fetchAnalytics(range = '24h') {
  const resp = await client.get(`/analytics?range=${encodeURIComponent(range)}`)
  return resp.data
}

export default client
