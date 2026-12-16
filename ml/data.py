import pandas as pd
from sklearn.model_selection import train_test_split

from ml.config import DATA_PATH, RANDOM_STATE


def load_data() -> tuple[pd.Series, pd.Series]:
    df = pd.read_csv(DATA_PATH)

    # Столбец 'text' — это ПРИЗНАКИ (X): текст новости, по которому модель
    # угадывает тему. Столбец 'category' — ПРАВИЛЬНЫЙ ОТВЕТ (y): тема статьи
    # (business / entertainment / politics / sport / tech), которую модель
    # учится предсказывать.
    X = df["text"]
    y = df["category"]

    print(f"Загружено {len(df)} статей, темы: {sorted(y.unique())}")
    print(f"Пропусков в данных: {df.isna().sum().sum()}")
    return X, y


def split_data(X, y):
    # Делим данные на большую обучающую часть (80%) и маленькую итоговую
    # тестовую (20%). Именно так, потому что финальная оценка качества должна
    # быть честной: модель проверяется на текстах, которые она ни разу не
    # видела при обучении и выборе модели.
    # stratify=y сохраняет пропорции всех пяти тем в обеих частях —
    # это важно при небольшом дисбалансе (386...511 статей на тему).
    return train_test_split(
        X, y, test_size=0.2, stratify=y, random_state=RANDOM_STATE
    )
