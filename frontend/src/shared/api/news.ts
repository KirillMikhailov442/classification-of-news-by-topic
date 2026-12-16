const API_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000'

import type {
  PredictResponse,
  StatsResponse,
} from './types'

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let response: Response
  try {
    response = await fetch(`${API_URL}${path}`, {
      headers: { 'Content-Type': 'application/json' },
      ...init,
    })
  } catch {
    throw new Error('Сервер недоступен. Запустите бэкенд и попробуйте снова.')
  }
  if (!response.ok) {
    const body = await response.json().catch(() => null)
    throw new Error(body?.detail ?? 'Ошибка сервера')
  }
  return response.json() as Promise<T>
}

export function predictNews(text: string): Promise<PredictResponse> {
  return request<PredictResponse>('/predict', {
    method: 'POST',
    body: JSON.stringify({ text }),
  })
}

export function fetchStats(): Promise<StatsResponse> {
  return request<StatsResponse>('/stats')
}
