"""OPTIONAL: fine-tune a multilingual transformer on the same dataset and compare it with the
TF-IDF models from ml/train.py.

!!  This script was written but NOT run when the project was built: the build environment had
!!  no internet access (so no model download) and no GPU.  Run it yourself, ideally on a free
!!  Google Colab GPU, then put the resulting numbers in your report.

Setup:      pip install transformers datasets accelerate torch scikit-learn pandas
Usage:      python ml/finetune_transformer.py --model distilbert-base-multilingual-cased --epochs 3
            (xlm-roberta-base is larger and usually better on Hindi/Marathi; google/muril-base-cased is
             trained on Indian languages and is a strong choice if you can download it.)
Output:     ml/artifacts/transformer/  (model + tokenizer)  and  ml/artifacts/transformer_metrics.json

Use the SAME template-disjoint test split so the comparison with TF-IDF is fair.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="distilbert-base-multilingual-cased")
    ap.add_argument("--epochs", type=int, default=3)
    ap.add_argument("--batch", type=int, default=16)
    ap.add_argument("--lr", type=float, default=3e-5)
    ap.add_argument("--max_len", type=int, default=128)
    args = ap.parse_args()

    import torch
    from datasets import Dataset
    from transformers import (AutoModelForSequenceClassification, AutoTokenizer, Trainer,
                              TrainingArguments)

    from surakshasathi.text_utils import normalize

    df = pd.read_csv(ROOT / "dataset" / "scam_dataset.csv")
    # Same masking of urls / numbers as the TF-IDF pipeline, but keep original casing & scripts.
    df["text_in"] = df.text.map(lambda t: normalize(t))
    train, test = df[df.split == "train"], df[df.split == "test"]

    tok = AutoTokenizer.from_pretrained(args.model)

    def enc(batch):
        return tok(batch["text_in"], truncation=True, padding="max_length", max_length=args.max_len)

    to_ds = lambda d: Dataset.from_pandas(d[["text_in", "label"]].reset_index(drop=True)).map(enc, batched=True)  # noqa: E731
    ds_train, ds_test = to_ds(train), to_ds(test)

    model = AutoModelForSequenceClassification.from_pretrained(args.model, num_labels=2)

    def compute(p):
        pred = np.argmax(p.predictions, axis=1)
        y = p.label_ids
        return {"accuracy": accuracy_score(y, pred), "precision": precision_score(y, pred),
                "recall": recall_score(y, pred), "f1": f1_score(y, pred)}

    out = ROOT / "artifacts" / "transformer"
    targs = TrainingArguments(output_dir=str(out / "runs"), num_train_epochs=args.epochs,
                              per_device_train_batch_size=args.batch, per_device_eval_batch_size=64,
                              learning_rate=args.lr, weight_decay=0.01, eval_strategy="epoch",
                              save_strategy="no", logging_steps=20, report_to=[],
                              fp16=torch.cuda.is_available())
    trainer = Trainer(model=model, args=targs, train_dataset=ds_train, eval_dataset=ds_test, compute_metrics=compute)
    trainer.train()
    metrics = trainer.evaluate()
    print(metrics)

    out.mkdir(parents=True, exist_ok=True)
    trainer.save_model(str(out))
    tok.save_pretrained(str(out))
    (ROOT / "artifacts" / "transformer_metrics.json").write_text(json.dumps(
        {"model": args.model, "epochs": args.epochs, "test_metrics": metrics}, indent=2), encoding="utf-8")
    print(f"Saved to {out}")


if __name__ == "__main__":
    main()
