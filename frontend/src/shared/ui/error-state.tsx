import { CloudOff, RotateCw } from 'lucide-react'

import { cn } from '@/shared/lib/utils'
import { Button } from '@/shared/ui/button'
import styles from './error-state.module.scss'

interface ErrorStateProps {
  
  description?: string
  
  onRetry?: () => void
  className?: string
}

export function ErrorState({ description, onRetry, className }: ErrorStateProps) {
  return (
    <div className={cn(styles.root, className)}>
      <div className={styles.illustration}>
        <CloudOff />
      </div>
      <p className={styles.title}>Не удалось получить данные</p>
      {description && <p className={styles.description}>{description}</p>}
      {onRetry && (
        <Button variant="outline" className={styles.retry} onClick={onRetry}>
          <RotateCw />
          Повторить
        </Button>
      )}
    </div>
  )
}
