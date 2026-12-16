
import { useCallback, useState } from 'react'

import { predictNews } from '@/shared/api/news'
import type { PredictResponse } from '@/shared/api/types'

export interface UseClassifyNewsResult {
  text: string
  loading: boolean
  error: string | null
  result: PredictResponse | null
  setText: (text: string) => void
  classify: () => Promise<void>
  reset: () => void
}

export function useClassifyNews(): UseClassifyNewsResult {
  const [text, setText] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [result, setResult] = useState<PredictResponse | null>(null)

  const classify = useCallback(async () => {
    setLoading(true)
    setError(null)
    try {
      setResult(await predictNews(text))
    } catch (e) {
      
      setResult(null)
      setError(e instanceof Error ? e.message : 'Что-то пошло не так')
    } finally {
      setLoading(false)
    }
  }, [text])

  const reset = useCallback(() => {
    setText('')
    setResult(null)
    setError(null)
  }, [])

  return { text, loading, error, result, setText, classify, reset }
}
