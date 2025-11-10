import useSWR from 'swr'
import api from '../lib/api'

export function useProducts() {
  const { data, error } = useSWR('/products', () => api.get('/products').then(r => r.data))
  return { products: data, isLoading: !error && !data, isError: error }
}

export default function useAgent() {
  return { useProducts }
}
