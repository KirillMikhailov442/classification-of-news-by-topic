export interface PredictResponse {
  category: string
  confidence: number
  probabilities: Record<string, number>
}

export interface CategoryStat {
  name: string
  count: number
  avg_length: number
}

export interface StatsResponse {
  total_articles: number
  num_categories: number
  categories: CategoryStat[]
}
