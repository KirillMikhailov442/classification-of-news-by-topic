import numpy as np


class OwnNaiveBayes:
    # Мульиномиальный наивный Байес, написанный вручную (без sklearn).
    # Для каждой темы считаем, как часто встречается каждое слово; новая
    # статья относится к теме, где её слова в сумме «ожидаются» чаще.

    def __init__(self, alpha: float = 1.0):
        # alpha — сглаживание Лапласа: не даём нулевым вероятностям
        # обнулять весь результат, если слова нет в обучающей теме
        self.alpha = alpha

    def fit(self, X, y):
        y = np.asarray(y)
        n_docs, n_words = X.shape
        self.classes_ = np.unique(y)
        # априорные вероятности тем: ln(P(тема)) = ln(доля статей темы)
        self.log_priors_ = np.log(
            np.array([(y == c).sum() / n_docs for c in self.classes_])
        )
        # логарифм правдоподобия каждого слова в каждой теме
        self.log_likelihood_ = np.zeros((len(self.classes_), n_words))
        for i, c in enumerate(self.classes_):
            word_counts = np.asarray(X[y == c].sum(axis=0)).ravel()
            smoothed = word_counts + self.alpha
            self.log_likelihood_[i] = np.log(smoothed / smoothed.sum())
        return self

    def predict(self, X):
        # оценка темы c: ln P(c) + сумма по словам (счёт * ln P(слово|c))
        scores = np.asarray(X @ self.log_likelihood_.T) + self.log_priors_
        return self.classes_[np.argmax(scores, axis=1)]
