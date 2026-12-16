

import { cn } from '@/shared/lib/utils'
import styles from './topic-bars.module.scss'

export interface TopicBarItem {
  
  name: string
  
  percent: number
  
  label: string
}

interface TopicBarsProps {
  items: TopicBarItem[]
  className?: string
}

export function TopicBars({ items, className }: TopicBarsProps) {
  return (
    <div className={cn(styles.rows, className)}>
      {items.map((item) => (
        <div key={item.name} className={styles.row}>
          <span className={styles.name}>{item.name}</span>
          <span className={styles.track}>
            <i className={styles.fill} style={{ width: `${item.percent}%` }} />
          </span>
          <span className={styles.label}>{item.label}</span>
        </div>
      ))}
    </div>
  )
}
