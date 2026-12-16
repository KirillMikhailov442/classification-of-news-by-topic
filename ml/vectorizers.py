from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer


def make_vectorizer(kind: str):
    # Превращает текст новости в матрицу чисел:
    # kind='counts' — частоты слов (нужны для наивного Байеса);
    # kind='tfidf' — TF-IDF. TF-IDF уже включает масштабирование:
    # каждый вектор приводится к единичной L2-норме, поэтому отдельно
    # вычитать среднее и делить на std для текстовых признаков не нужно.
    # Общие настройки: стоп-слова английского языка (they, is, the...)
    # и отсечение редких слов, встретившихся менее чем в 2 статьях.
    if kind == "counts":
        return CountVectorizer(stop_words="english", min_df=2)
    return TfidfVectorizer(stop_words="english", min_df=2, sublinear_tf=True)
