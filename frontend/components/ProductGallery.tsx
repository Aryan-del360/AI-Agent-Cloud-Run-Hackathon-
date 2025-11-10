import React from 'react'

export default function ProductGallery({ products }: { products: any[] }) {
  return (
    <div>
      {products.map((p, i) => (
        <div key={i} style={{ marginBottom: 8 }}>
          <div><strong>{p.name}</strong></div>
          <div>{p.description}</div>
        </div>
      ))}
    </div>
  )
}
