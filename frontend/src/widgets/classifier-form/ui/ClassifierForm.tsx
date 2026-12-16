import { ArrowUp } from 'lucide-react'
import { useEffect } from 'react'
import { toast } from 'sonner'

import type { UseClassifyNewsResult } from '@/features/classify-news/model/useClassifyNews'
import { formatPercent, formatWords } from '@/shared/lib/format'
import { cn } from '@/shared/lib/utils'
import { Badge } from '@/shared/ui/badge'
import { Button } from '@/shared/ui/button'
import { Card, CardContent, CardHeader, CardTitle } from '@/shared/ui/card'
import { Textarea } from '@/shared/ui/textarea'
import { TopicBars } from '@/widgets/topic-bars/ui/TopicBars'
import styles from './classifier-form.module.scss'

const MIN_WORDS = 3 

interface ClassifierFormProps {
  
  form: UseClassifyNewsResult
  className?: string
}

export function ClassifierForm({ form, className }: ClassifierFormProps) {
  const { text, loading, error, result, setText, classify } = form

  const wordCount = text.trim() ? text.trim().split(/\s+/).length : 0

  useEffect(() => {
    if (error) {
      toast.error('Не удалось отправить запрос', { description: error })
    }
  }, [error])

  const handleSubmit = () => {
    void classify()
  }

  return (
    <div className={cn(styles.root, className)}>
      <Card className={styles.inputCard}>
        <Textarea
          aria-label="Текст новости"
          className={styles.textarea}
          placeholder="Вставьте текст новости…"
          value={text}
          onChange={(event) => setText(event.target.value)}
          onKeyDown={(event) => {
            
            if (event.key === 'Enter' && !event.shiftKey) {
              event.preventDefault()
              handleSubmit()
            }
          }}
        />
        <div className={styles.inputFooter}>
          <span
            className={cn(
              styles.wordCount,
              wordCount > 0 && wordCount < MIN_WORDS && styles.warning,
            )}
          >
            {wordCount === 0
              ? formatWords(wordCount)
              : wordCount < MIN_WORDS
                ? `нужно минимум ${MIN_WORDS} слова`
                : formatWords(wordCount)}
          </span>
          <Button
            aria-label="Определить тему"
            className={styles.sendButton}
            disabled={loading || wordCount < MIN_WORDS}
            onClick={handleSubmit}
          >
            <ArrowUp />
          </Button>
        </div>
      </Card>

      {result && (
        <Card>
          <CardHeader>
            <div className={styles.resultHead}>
              <span className={styles.muted}>Тема</span>
              <Badge variant="secondary">
                уверенность {formatPercent(result.confidence)}
              </Badge>
            </div>
            <CardTitle className={styles.topic}>{result.category}</CardTitle>
          </CardHeader>
          <CardContent className={styles.probabilities}>
            <b>Вероятности по темам</b>
            <TopicBars
              items={(
                Object.entries(result.probabilities) as [string, number][]
              ).map(([name, probability]) => ({
                name,
                percent: probability * 100,
                label: formatPercent(probability),
              }))}
            />
          </CardContent>
        </Card>
      )}
    </div>
  )
}
