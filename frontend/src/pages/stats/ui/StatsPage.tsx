import { useEffect, useState, useCallback } from 'react'

import { fetchStats } from '@/shared/api/news'
import type { StatsResponse } from '@/shared/api/types'
import { Card, CardContent, CardHeader, CardTitle } from '@/shared/ui/card'
import { ErrorState } from '@/shared/ui/error-state'
import { TopicBars } from '@/widgets/topic-bars/ui/TopicBars'
import styles from './stats-page.module.scss'

export function StatsPage() {
  const [stats, setStats] = useState<StatsResponse | null>(null)
  const [error, setError] = useState<string | null>(null)

  const load = useCallback(() => {
    setError(null)
    fetchStats()
      .then(setStats)
      .catch((e: Error) => setError(e.message))
  }, [])

  useEffect(load, [load])

  if (error) {
    return (
      <main className={styles.page}>
        <ErrorState description={error} onRetry={load} />
      </main>
    )
  }

  if (!stats) {
    return (
      <main className={styles.page}>
        <p className={styles.muted}>Загрузка…</p>
      </main>
    )
  }

  const maxCount = Math.max(...stats.categories.map((c) => c.count))

  return (
    <main className={styles.page}>
      <h1 className={styles.title}>Данные для обучения</h1>

      <div className={styles.grid}>
        <Card>
          <CardContent className={styles.statCard}>
            <span className={styles.muted}>Всего статей</span>
            <div className={styles.num}>{stats.total_articles}</div>
          </CardContent>
        </Card>
        <Card>
          <CardContent className={styles.statCard}>
            <span className={styles.muted}>Тем</span>
            <div className={styles.num}>{stats.num_categories}</div>
          </CardContent>
        </Card>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Количество статей по темам</CardTitle>
        </CardHeader>
        <CardContent>
          <TopicBars
            items={stats.categories.map((c) => ({
              name: c.name,
              percent: (c.count / maxCount) * 100,
              label: String(c.count),
            }))}
          />
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Средняя длина статьи</CardTitle>
        </CardHeader>
        <CardContent className={styles.avgList}>
          {stats.categories.map((c) => (
            <div key={c.name} className={styles.avgRow}>
              <span>{c.name}</span>
              <span className={styles.muted}>
                {Math.round(c.avg_length).toLocaleString('ru-RU')} симв.
              </span>
            </div>
          ))}
        </CardContent>
      </Card>
    </main>
  )
}
