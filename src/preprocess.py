import re
import pandas as pd

def clean_text(text):
    """Nettoie un texte en supprimant HTML, ponctuation, etc."""
    if not isinstance(text, str):
        return ""
    text = re.sub(r"<.*?>", " ", text)      # Supprimer HTML
    text = re.sub(r"[^a-zA-ZÀ-ÿ\s]", " ", text)  # Garder lettres et espaces
    text = re.sub(r"\s+", " ", text).strip().lower()
    return text

def preprocess_dataframe(df):
    """Ajoute une colonne clean_review dans le dataframe."""
    df = df.copy()
    df["clean_review_content"] = df["review_content"].apply(clean_text)
    return df

if __name__ == "__main__":
    df = pd.read_csv("data/fightclub_critiques.csv")
    df = preprocess_dataframe(df)
    print(df[["review_content", "clean_review_content"]].head())
