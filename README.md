# Classification of News by Topic

Классификация новостных статей BBC по темам (business, entertainment, politics, sport, tech).
Пользователь вставляет текст новости — модель определяет тему и показывает вероятности по всем классам.

## Запуск

Нужен только Docker:

```bash
make up        # сайт: http://localhost:8080, API: http://localhost:8000/docs
make ml        # обучить модель
make test      # тесты (4 passed)
make down      # остановить
```

Или локально (Python 3.10 + uv, Node 24):

```bash
cd backend && uv sync && uv run uvicorn main:app --reload   # API: :8000
cd frontend && npm install && npm run dev                   # сайт: :5173
uv run --project backend python -m ml.main                  # обучение модели
uv run --project backend pytest tests/test_basic.py -v      # тесты
```

## Части работы

| Часть | Что делает |
|---|---|
| `data/` | Датасет BBC News: 2225 статей, 5 тем (`text` — признаки, `category` — тема) |
| `ml/` | Обучение: TF-IDF, своя реализация наивного Байеса vs LogisticRegression, кросс-валидация (5 фолдов), precision/recall, confusion matrix. Лучшая модель (F1 = 0.986) сохраняется в `model/` |
| `model/` | Обученный пайплайн `news_classifier.pkl` |
| `backend/` | FastAPI: `POST /predict` (текст → тема + вероятности), `GET /stats`, `GET /health`. Слои: routes → services → dto → utils |
| `frontend/` | React + TypeScript (Vite, FSD, shadcn, SCSS-модули): форма классификатора и страница статистики датасета |
| `tests/` | Тесты API и модели (pytest) |
| `reports/` | Графики ошибок модели (confusion matrix) |

## Архитектура

```mermaid
flowchart LR
    U[Пользователь] --> FE[Frontend<br/>React + TypeScript<br/>nginx :8080]

    subgraph BACKEND[Backend — FastAPI :8000]
        R[Routes<br/>/predict /stats /health] --> S[Services<br/>Classifier / Dataset]
        S --- DTO[DTO<br/>pydantic-контракты]
    end

    FE -->|HTTP /api/*| R
    S --> M[(Модель<br/>news_classifier.pkl)]
    S --> D[(Хранилище данных<br/>bbc-text.csv)]
    ML[ML-пакет<br/>обучение: кросс-валидация,<br/>наивный Байес vs LogReg] --> M
    D --> ML
    T[Тесты pytest<br/>test_basic.py] --> R

    style M fill:#fff3d6
    style D fill:#e8f0ff
```

