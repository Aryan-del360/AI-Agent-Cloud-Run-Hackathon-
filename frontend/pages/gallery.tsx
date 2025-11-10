import React, { useState } from 'react'
import { listProducts, tryOn } from '../lib/api'

export default function GalleryPage() {
  const [products, setProducts] = useState<any[]>([])
  const [preview, setPreview] = useState<string | null>(null)

  async function load() {
    const data = await listProducts()
    setProducts(data || [])
  }

  async function handleTryOn(productId: string) {
    // placeholder: in real app we'd open file picker and send FormData
    setPreview(null)
    // const result = await tryOn(productId, formData)
    // setPreview(result.imageUrl)
    alert('Try-on flow not wired in this demo')
  }

  return (
    <main style={{ padding: 18 }}>
      <h2>Product Gallery & Try-on</h2>
      <div style={{ marginBottom: 8 }}>
        <button onClick={load}>Load Products</button>
      </div>
      <div>
        {products.map((p, i) => (
          <div key={i} style={{ marginBottom: 8 }}>
            <div><strong>{p.name}</strong></div>
            <div>{p.description}</div>
            <button onClick={() => handleTryOn(p.id)}>Try on</button>
          </div>
        ))}
      </div>
      {preview && <div><h3>Preview</h3><img src={preview} alt="try-on" style={{ maxWidth: 320 }} /></div>}
    </main>
  )
}
