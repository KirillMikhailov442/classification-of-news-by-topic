

export function formatPercent(value: number): string {
  return `${(value * 100).toLocaleString('ru-RU', {
    maximumFractionDigits: 1,
  })}%`
}

export function formatArticles(count: number): string {
  return `${count.toLocaleString('ru-RU')} ${plural(count, 'статья', 'статьи', 'статей')}`
}

export function formatWords(count: number): string {
  return `${count} ${plural(count, 'слово', 'слова', 'слов')}`
}

export function plural(
  count: number,
  one: string,
  few: string,
  many: string,
): string {
  const mod100 = count % 100
  if (mod100 >= 11 && mod100 <= 14) return many
  switch (count % 10) {
    case 1:
      return one
    case 2:
    case 3:
    case 4:
      return few
    default:
      return many
  }
}
