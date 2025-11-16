from flask import Flask, request, jsonify
import pandas as pd

# Import des fonctions du projet
from recommender import get_similar_reviews
from preprocess import preprocess_dataframe

# Initialisation de l'application Flask
app = Flask(__name__)

# --- Chargement des jeux de données ---
datasets = {
    "fightclub": pd.read_csv("data/fightclub_critiques.csv"),
    "interstellar": pd.read_csv("data/interstellar_critique.csv")
}

# --- Prétraitement des données au démarrage (gain de temps ensuite) ---
for name, df in datasets.items():
    print(f"Prétraitement du dataset {name}...")
    datasets[name] = preprocess_dataframe(df)
print("Datasets prêts !")

# --- Endpoint principal ---
@app.route("/recommend", methods=["POST"])
def recommend():
    """Retourne les critiques les plus similaires à un texte donné."""
    try:
        data = request.get_json()

        # Vérification des champs requis
        film = data.get("film")
        critique = data.get("critique")

        if not film or film not in datasets:
            return jsonify({"error": "Veuillez spécifier un film valide (fightclub ou interstellar)."}), 400
        if not critique:
            return jsonify({"error": "Veuillez fournir une critique à comparer."}), 400

        # Appel à la fonction de recommandation
        df = datasets[film]
        recommandations = get_similar_reviews(df, critique, top_n=5)

        # Formatage du résultat
        results = []
        for _, row in recommandations.iterrows():
            title = row["review_title"] if pd.notna(row["review_title"]) else "(sans titre)"
            results.append({
                "titre": title,
                "auteur": row["username"],
                "note": row["rating"],
                "similarite": round(row["similarity_score"], 2),
                "extrait": row["review_content"][:250],
                "url": row["URL"]
            })

        return jsonify(results)

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
