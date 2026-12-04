"""Train and evaluate scam-message classifiers.

Compares three models on a template-disjoint test split, saves the best one and
writes metrics + plots for the project report.

Usage:  python ml/train.py
Output: ml/artifacts/model.joblib, metrics.json, confusion_matrix.png, model_comparison.png
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.sparse import hstack
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score,
                             precision_score, recall_score)
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import FeatureUnion, Pipeline

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))
from surakshasathi.text_utils import normalize  # noqa: E402

DATA = ROOT / "dataset" / "scam_dataset.csv"
ART = ROOT / "artifacts"
ART.mkdir(exist_ok=True)


def make_features() -> FeatureUnion:
    word = TfidfVectorizer(preprocessor=normalize, analyzer="word", ngram_range=(1, 2),
                           min_df=2, sublinear_tf=True)
    char = TfidfVectorizer(preprocessor=normalize, analyzer="char_wb", ngram_range=(2, 5),
                           min_df=3, sublinear_tf=True, max_features=60000)
    return FeatureUnion([("word", word), ("char", char)])


def candidates() -> dict[str, Pipeline]:
    return {
        "Naive Bayes": Pipeline([("f", make_features()), ("c", MultinomialNB(alpha=0.3))]),
        "Logistic Regression": Pipeline([("f", make_features()),
                                         ("c", LogisticRegression(C=4, max_iter=2000, class_weight="balanced"))]),
        "Random Forest": Pipeline([("f", make_features()),
                                   ("c", RandomForestClassifier(n_estimators=250, random_state=42, n_jobs=-1,
                                                                class_weight="balanced"))]),
    }


def metrics(y, p) -> dict:
    return {"accuracy": accuracy_score(y, p), "precision": precision_score(y, p),
            "recall": recall_score(y, p), "f1": f1_score(y, p)}


def main() -> None:
    df = pd.read_csv(DATA)
    train, test = df[df.split == "train"], df[df.split == "test"]
    print(f"train={len(train)}  test={len(test)}  (test templates are unseen during training)\n")

    results, fitted = {}, {}
    for name, pipe in candidates().items():
        pipe.fit(train.text, train.label)
        pred = pipe.predict(test.text)
        results[name] = metrics(test.label, pred)
        fitted[name] = pipe
        print(f"{name:20s} " + "  ".join(f"{k}={v:.3f}" for k, v in results[name].items()))

    # Choose by F1, tie-break on recall (missing a scam is worse than a false alarm)
    best = max(results, key=lambda n: (round(results[n]["f1"], 4), results[n]["recall"]))
    print(f"\nBest model: {best}")

    best_pipe = fitted[best]
    pred = best_pipe.predict(test.text)

    # per-language and per-category breakdowns on test set
    t = test.assign(pred=pred)
    by_lang = {lang: {"n": int(len(g)), "accuracy": float(accuracy_score(g.label, g.pred))}
               for lang, g in t.groupby("language")}
    wrong = t[t.label != t.pred][["text", "label", "pred", "category", "language"]].head(15)
    print("\nPer-language accuracy:", {k: round(v["accuracy"], 3) for k, v in by_lang.items()})
    print(f"Misclassified test messages: {(t.label != t.pred).sum()} / {len(t)}")

    # Final model: refit on ALL data so the deployed model sees every template
    final = candidates()[best]
    final.fit(df.text, df.label)
    joblib.dump(final, ART / "model.joblib")

    out = {
        "best_model": best,
        "n_train": int(len(train)), "n_test": int(len(test)),
        "test_metrics": results,
        "per_language_accuracy": by_lang,
        "confusion_matrix": confusion_matrix(test.label, pred).tolist(),
        "note": "Synthetic, template-based dataset; test split is template-disjoint. "
                "Replace/augment with real labelled data for the final report.",
        "sample_errors": wrong.to_dict(orient="records"),
    }
    (ART / "metrics.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")

    # --- plots -----------------------------------------------------------
    cm = confusion_matrix(test.label, pred)
    fig, ax = plt.subplots(figsize=(4.2, 3.8))
    ax.imshow(cm, cmap="Blues")
    ax.set_xticks([0, 1], ["Safe", "Scam"])
    ax.set_yticks([0, 1], ["Safe", "Scam"])
    ax.set_xlabel("Predicted")
    ax.set_ylabel("Actual")
    ax.set_title(f"Confusion matrix - {best}")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, cm[i, j], ha="center", va="center",
                    color="white" if cm[i, j] > cm.max() / 2 else "black", fontsize=14)
    fig.tight_layout()
    fig.savefig(ART / "confusion_matrix.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3.8))
    names = list(results)
    x = np.arange(len(names))
    w = 0.2
    for i, m in enumerate(["accuracy", "precision", "recall", "f1"]):
        ax.bar(x + (i - 1.5) * w, [results[n][m] for n in names], w, label=m)
    ax.set_xticks(x, names)
    ax.set_ylim(0.5, 1.02)
    ax.set_title("Model comparison (template-disjoint test set)")
    ax.legend(ncol=4, fontsize=8, loc="lower center")
    fig.tight_layout()
    fig.savefig(ART / "model_comparison.png", dpi=150)
    plt.close(fig)
    print(f"\nSaved model + metrics to {ART}")


if __name__ == "__main__":
    main()
