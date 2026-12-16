import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import Pipeline

from ml.config import N_SPLITS, RANDOM_STATE, REPORTS_DIR


def cross_validate(model: Pipeline, X: pd.Series, y: pd.Series):
    # Кросс-валидация: данные несколько раз по-разному делятся на обучение
    # и проверку. На каждом фолде модель обучается на 4/5 данных и
    # проверяется на оставшейся 1/5. Усреднение по фолдам даёт стабильную
    # оценку качества, а не «удачное» разбиение. Векторизатор клонируется
    # внутри каждого фолда, чтобы слова из проверочной части не «утекали»
    # в словарь модели (нет утечки данных).
    splitter = StratifiedKFold(n_splits=N_SPLITS, shuffle=True,
                               random_state=RANDOM_STATE)
    oof_pred = np.empty(len(y), dtype=object)
    fold_metrics = []

    for fold, (train_idx, val_idx) in enumerate(splitter.split(X, y), 1):
        fold_model = clone(model)
        fold_model.fit(X.iloc[train_idx], y.iloc[train_idx])
        pred = fold_model.predict(X.iloc[val_idx])
        oof_pred[val_idx] = pred

        fold_metrics.append(
            {
                "fold": fold,
                "accuracy": accuracy_score(y.iloc[val_idx], pred),
                "precision_macro": precision_score(
                    y.iloc[val_idx], pred, average="macro"
                ),
                "recall_macro": recall_score(
                    y.iloc[val_idx], pred, average="macro"
                ),
                "f1_macro": f1_score(y.iloc[val_idx], pred, average="macro"),
            }
        )
    return oof_pred, pd.DataFrame(fold_metrics)


def print_diagnostics(name: str, y_true: pd.Series, oof_pred, folds: pd.DataFrame):
    print(f"\n{'=' * 70}\nМодель: {name}\n{'=' * 70}")
    print(
        folds.set_index("fold")
        .round(3)
        .to_string()
    )
    print(
        f"\nСреднее по фолдам: accuracy={folds['accuracy'].mean():.3f}, "
        f"precision(macro)={folds['precision_macro'].mean():.3f}, "
        f"recall(macro)={folds['recall_macro'].mean():.3f}, "
        f"F1(macro)={folds['f1_macro'].mean():.3f}"
    )

    # precision/recall по каждому классу — видно, КАК модель ошибается,
    # а не только итоговый счёт
    print("\nМетрики по классам (на предсказаниях out-of-fold):")
    print(classification_report(y_true, oof_pred, digits=3))

    classes = sorted(y_true.unique())
    cm = confusion_matrix(y_true, oof_pred, labels=classes)
    plot_confusion_matrix(cm, classes, name)

    # главная ошибка: на каких темах модель чаще всего ошибается
    print("Топ-3 путаницы тем:")
    confusions = []
    for i, true_c in enumerate(classes):
        for j, pred_c in enumerate(classes):
            if i != j and cm[i, j] > 0:
                confusions.append((cm[i, j], true_c, pred_c))
    for count, true_c, pred_c in sorted(confusions, reverse=True)[:3]:
        print(f"  {true_c:>13} -> {pred_c:<13}: {count} раз")


def plot_confusion_matrix(cm, classes, model_name: str):
    REPORTS_DIR.mkdir(exist_ok=True)

    fig, ax = plt.subplots(figsize=(7, 6))
    image = ax.imshow(cm, cmap="Blues")
    fig.colorbar(image, ax=ax)
    ax.set_xticks(range(len(classes)), classes, rotation=45)
    ax.set_yticks(range(len(classes)), classes)
    for i in range(len(classes)):
        for j in range(len(classes)):
            ax.text(j, i, cm[i, j], ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black")
    ax.set_xlabel("Предсказано")
    ax.set_ylabel("Истинная тема")
    ax.set_title(f"Confusion matrix: {model_name}")
    fig.tight_layout()
    safe_name = model_name.split()[0].lower()
    fig.savefig(REPORTS_DIR / f"confusion_matrix_{safe_name}.png", dpi=120)
    plt.close(fig)
