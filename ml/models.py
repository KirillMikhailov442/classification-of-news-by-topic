from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

from ml.naive_bayes import OwnNaiveBayes
from ml.vectorizers import make_vectorizer


def build_models() -> dict[str, Pipeline]:
    # Два принципиально разных алгоритма:
    # 1) Наивный Байес — простое правило, написанное вручную: новость
    #    относится к теме, где её слова встречаются чаще (вероятностный
    #    генеративный подход).
    # 2) LogisticRegression из библиотеки — учит прямые границы между темами
    #    в векторном пространстве TF-IDF (дискриминативный подход).
    # Сравнение покажет, какой из них лучше улавливает наши данные.
    return {
        "Наивный Байес (своя реализация)": Pipeline(
            [
                ("vectorizer", make_vectorizer("counts")),
                ("classifier", OwnNaiveBayes(alpha=1.0)),
            ]
        ),
        "LogisticRegression (TF-IDF)": Pipeline(
            [
                ("vectorizer", make_vectorizer("tfidf")),
                ("classifier", LogisticRegression(C=10, max_iter=1000)),
            ]
        ),
    }
