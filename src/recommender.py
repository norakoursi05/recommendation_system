import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

from preprocess import preprocess_dataframe
from vectorizer import vectorize_reviews


def get_similar_reviews(df, user_review, top_n=5):
    """
    Retourne les critiques les plus proches d'une critique donnée,
    en utilisant la similarité cosinus sur des embeddings de phrases.
    """

    # On charge le modèle d'embedding une seule fois (multilingue et léger)
    model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

    # Nettoyage du texte utilisateur
    user_df = pd.DataFrame({"review_content": [user_review]})
    user_df = preprocess_dataframe(user_df)

    # On vectorise la critique utilisateur
    user_vector = model.encode(user_df["clean_review_content"].tolist())

    # On vectorise toutes les critiques existantes
    all_vectors, _ = vectorize_reviews(df)

    # Calcul des similarités cosinus entre la critique utilisateur et toutes les autres
    similarity_scores = cosine_similarity(user_vector, all_vectors)[0]

    # On trie les scores par ordre décroissant
    best_indices = np.argsort(similarity_scores)[::-1][:top_n]

    # On prépare le DataFrame final avec les résultats
    results = df.iloc[best_indices][
        ["review_title", "review_content", "rating", "username", "URL"]
    ].copy()

    # On ajoute la colonne de score
    results["similarity_score"] = similarity_scores[best_indices]

    return results


if __name__ == "__main__":
    # Exemple de test rapide
    df = pd.read_csv("data/fightclub_critiques.csv")
    df = preprocess_dataframe(df)

    query = "J'ai aimé le message du film et les acteurs, mais la violence était trop présente."
    recommandations = get_similar_reviews(df, query, top_n=5)

    print("\nCritiques similaires :\n")
    for _, row in recommandations.iterrows():
        # Si le titre est manquant, on met "(sans titre)"
        title = row["review_title"] if pd.notna(row["review_title"]) else "(sans titre)"
        print(f"{title} (score: {row['similarity_score']:.2f})")
        print(f"→ {row['review_content'][:200]}...\n")

