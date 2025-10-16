import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'

type Product = {
  id: number
  title: string
}

export default function Home() {
  const [products, setProducts] = useState<Product[]>([])
  useEffect(() => {
    fetch('/api/products')
      .then(r => r.json())
      .then(d => setProducts(d.results ?? d))
      .catch(() => setProducts([]))
  }, [])

  return (
    <div>
      <h1 className="text-2xl font-semibold mb-4">Featured products</h1>
      <ul className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {products.map(p => (
          <li key={p.id} className="bg-white p-4 rounded shadow">
            <Link to={`/product/${p.id}`} className="font-medium">{p.title}</Link>
          </li>
        ))}
      </ul>
    </div>
  )
}


