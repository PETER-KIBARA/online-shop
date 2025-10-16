import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'

export default function Product() {
  const { id } = useParams()
  const [product, setProduct] = useState<any>(null)
  useEffect(() => {
    fetch(`/api/products/${id}/`).then(r => r.json()).then(setProduct)
  }, [id])

  if (!product) return <div>Loading...</div>
  return (
    <div>
      <h1 className="text-2xl font-semibold mb-2">{product.title}</h1>
      <p className="text-gray-600">{product.description}</p>
    </div>
  )
}


