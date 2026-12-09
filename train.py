"""
Training entry point for the Bikol Dialect Translator.

This launcher loads the cleaned aligned workbook, creates the same shared
70/15/15 English-source-group split used in the notebook, then executes the
notebook's Phase 2 NLLB + LoRA training cell.

Run:
    python train.py --data path/to/corpus.xlsx

The workbook must contain: English, Bato, Caramoran.
A GPU is strongly recommended.
"""
import argparse
import html
import re
import unicodedata
from pathlib import Path

import nbformat
import pandas as pd
from sklearn.model_selection import train_test_split

EXPECTED = ["English", "Bato", "Caramoran"]
SEED = 42


def clean_text(value):
    if pd.isna(value):
        return ""
    value = unicodedata.normalize("NFC", str(value))
    value = re.sub(r"<[^>]+>", " ", value)
    value = html.unescape(value)
    value = re.sub(r"[\t\r\n]+", " ", value)
    return re.sub(r"\s+", " ", value).strip()


def normalize_source(text):
    text = unicodedata.normalize("NFC", str(text))
    return re.sub(r"\s+", " ", text).strip().casefold()


def build_splits(df):
    split_df = df[EXPECTED].copy()
    for col in EXPECTED:
        split_df[col] = split_df[col].fillna("").astype(str).str.strip()
    split_df = split_df[(split_df[EXPECTED] != "").all(axis=1)].copy()
    split_df["source_key"] = split_df["English"].map(normalize_source)

    unique_sources = sorted(split_df["source_key"].unique().tolist())
    if len(unique_sources) < 3:
        raise ValueError("At least 3 unique English source groups are required.")

    train_sources, remaining = train_test_split(
        unique_sources, train_size=0.70, random_state=SEED, shuffle=True
    )
    val_sources, test_sources = train_test_split(
        remaining, test_size=0.50, random_state=SEED, shuffle=True
    )

    train_set, val_set, test_set = map(set, (train_sources, val_sources, test_sources))
    assert train_set.isdisjoint(val_set)
    assert train_set.isdisjoint(test_set)
    assert val_set.isdisjoint(test_set)

    rows = {
        "train": split_df[split_df["source_key"].isin(train_set)],
        "validation": split_df[split_df["source_key"].isin(val_set)],
        "test": split_df[split_df["source_key"].isin(test_set)],
    }

    splits = {}
    for dialect in ["Bato", "Caramoran"]:
        def pairs(frame):
            return frame[["English", dialect]].rename(
                columns={"English": "source", dialect: "target"}
            ).reset_index(drop=True)
        splits[dialect] = (
            pairs(rows["train"]), pairs(rows["validation"]), pairs(rows["test"])
        )

    # Zero-overlap verification, matching the notebook's intended checks.
    for dialect, triplet in splits.items():
        source_sets = [set(part["source"].map(normalize_source)) for part in triplet]
        assert source_sets[0].isdisjoint(source_sets[1])
        assert source_sets[0].isdisjoint(source_sets[2])
        assert source_sets[1].isdisjoint(source_sets[2])

    print("Prepared shared source-group splits:")
    for dialect, triplet in splits.items():
        print(f"{dialect}: train={len(triplet[0])}, validation={len(triplet[1])}, test={len(triplet[2])}")
    return splits


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, help="Path to the aligned .xlsx/.xls/.csv corpus")
    args = parser.parse_args()

    data_path = Path(args.data)
    if not data_path.exists():
        raise FileNotFoundError(data_path)

    if data_path.suffix.lower() == ".csv":
        raw = pd.read_csv(data_path)
    else:
        raw = pd.read_excel(data_path)

    missing = [col for col in EXPECTED if col not in raw.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = raw[EXPECTED].copy()
    for col in EXPECTED:
        df[col] = df[col].apply(clean_text)
    df = df[(df[EXPECTED] != "").all(axis=1)]
    df = df.drop_duplicates(subset=EXPECTED).reset_index(drop=True)

    print("Cleaned aligned rows:", len(df))
    splits = build_splits(df)

    notebook_path = Path(__file__).parent / "notebooks" / "Tusi_Chavez.ipynb"
    notebook = nbformat.read(notebook_path, as_version=4)

    # Phase 2 training implementation is kept in the notebook to avoid
    # maintaining a second, divergent copy of the model-training routine.
    namespace = {
        "df": df,
        "splits": splits,
        "normalize_source": normalize_source,
    }
    training_cell = notebook.cells[22].source
    exec(compile(training_cell, f"{notebook_path}:Phase2-training-cell", "exec"), namespace)


if __name__ == "__main__":
    main()
