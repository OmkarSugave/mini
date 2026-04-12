# dataset.py

import pandas as pd


def load_dataset():
    """
    Load career dataset (CSV)
    """
    df = pd.read_csv("career_dataset.csv")
    return df


def preprocess(df):
    """
    Convert dataset into usable format
    """

    features = df[[
        "programming", "math", "communication",
        "business", "ai_knowledge",
        "discipline", "consistency",
        "risk_taking", "focus"
    ]]

    labels = df["career"]

    return features, labels