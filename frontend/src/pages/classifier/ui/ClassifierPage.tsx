import { cn } from '@/shared/lib/utils'
import { useClassifyNews } from '@/features/classify-news/model/useClassifyNews'
import { ClassifierForm } from '@/widgets/classifier-form/ui/ClassifierForm'
import styles from './classifier-page.module.scss'

export function ClassifierPage() {
  const form = useClassifyNews()
  const hasResult = Boolean(form.result)

  return (
    <main className={cn(styles.page, !hasResult && styles.centered)}>
      <div className={styles.titleBlock}>
        <h1 className={styles.title}>О чём эта новость?</h1>
        <p className={styles.subtitle}>
          Вставьте текст на английском, и модель определит тему
        </p>
      </div>
      <ClassifierForm form={form} />
    </main>
  )
}
