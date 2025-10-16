import { useAppSelector } from '../utils/redux'

export default function Cart() {
  const items = useAppSelector(s => s.cart.items)
  return (
    <div>
      <h1 className="text-2xl font-semibold mb-4">Your Cart</h1>
      <ul className="space-y-2">
        {items.map(i => (
          <li key={i.sku} className="bg-white p-3 rounded shadow">SKU {i.sku} x {i.quantity}</li>
        ))}
      </ul>
    </div>
  )
}


