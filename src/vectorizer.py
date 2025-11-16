import pandas as pd
from sentence_transformers import SentenceTransformer
from preprocess import preprocess_dataframe


def vectorize_reviews(df, column_name="clean_review_content"):
    """
    Crée des vecteurs de représentation pour chaque critique,
    à partir d’un modèle de phrases préentraîné (multilingue).
    """

    # Chargement du modèle de représentation de phrases
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

    # Conversion de chaque texte nettoyé en vecteur numérique
    print(f"Encodage de {len(df)} critiques avec le modèle SentenceTransformer...")
    review_vectors = model.encode(df[column_name].tolist(), show_progress_bar=True)

    return review_vectors, model


if __name__ == "__main__":

    # Charger un petit échantillon de données
    df = pd.read_csv("data/fightclub_critiques.csv")

    # Nettoyage du texte
    df_clean = preprocess_dataframe(df)

    # Vectorisation
    vectors, model = vectorize_reviews(df_clean)

    print(f"\nEncodage terminé : {vectors.shape[0]} critiques → vecteurs de taille {vectors.shape[1]}")
