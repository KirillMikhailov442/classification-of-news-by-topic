import joblib
import numpy as np
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
)

from ml.config import MODEL_PATH
from ml.data import load_data, split_data
from ml.evaluation import cross_validate, print_diagnostics
from ml.models import build_models


def main():
    # --- Блок 1: подготовка данных ---
    X, y = load_data()

    X_train, X_test, y_train, y_test = split_data(X, y)
    print(f"\nОбучающая часть: {len(X_train)} статей, "
          f"итоговый тест: {len(X_test)} статей")

    # --- Блок 2: обучение и диагностика ---
    models = build_models()
    results = {}
    for name, model in models.items():
        oof_pred, folds = cross_validate(model, X_train, y_train)
        print_diagnostics(name, y_train, oof_pred, folds)
        results[name] = {"f1_cv": folds["f1_macro"].mean(), "model": model}

    # --- Блок 3: финальный отбор и сохранение ---
    # выбираем модель с лучшей и наиболее стабильной метрикой —
    # усреднённый по 5 фолдам macro-F1 (учитывает все 5 тем одинаково)
    best_name = max(results, key=lambda n: results[n]["f1_cv"])
    best_model = results[best_name]["model"]
    print(f"\nЛучшая модель по кросс-валидации: {best_name} "
          f"(F1(macro) = {results[best_name]['f1_cv']:.3f})")

    # обучаем лучшую модель на всей обучающей части и ОДИН раз проверяем
    # на отложенных данных — это и есть итоговый результат проекта
    best_model.fit(X_train, y_train)
    test_pred = best_model.predict(X_test)
    print("\nИтоговая проверка на отложенных данных (20%):")
    print(classification_report(y_test, test_pred, digits=3))
    final_f1 = f1_score(y_test, test_pred, average="macro")
    final_acc = accuracy_score(y_test, test_pred)

    # самая частая путаница финальной модели
    classes = sorted(y_test.unique())
    cm_final = confusion_matrix(y_test, test_pred, labels=classes)
    i, j = np.unravel_index(
        np.argmax(cm_final - np.diag(np.diag(cm_final))), cm_final.shape
    )
    confused_pair = (classes[i], classes[j])
    confusion_count = cm_final[i, j]

    # сохраняем весь пайплайн (векторизатор + модель) в один файл,
    # чтобы приложение могло использовать его без повторного обучения
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(best_model, MODEL_PATH)
    print(f"Модель сохранена: {MODEL_PATH}")

    print("\n" + "=" * 70)
    print(
        f"Лучшая модель — {best_name}. "
        f"Её ключевая метрика на новых данных — F1(macro) = {final_f1:.3f} "
        f"(accuracy = {final_acc:.3f}). "
        f"Чаще всего она путает {confused_pair[0]} и {confused_pair[1]} "
        f"({confusion_count} из {len(y_test)} статей)."
    )


if __name__ == "__main__":
    main()
