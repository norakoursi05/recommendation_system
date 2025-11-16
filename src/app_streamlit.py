import streamlit as st
import pandas as pd
from recommender import get_similar_reviews
from preprocess import preprocess_dataframe

# ---------------------------
# CONFIGURATION DE L'APP
# ---------------------------
st.set_page_config(page_title="🎬 Recommandations de critiques", layout="wide")
st.title("🎥 Recommandations de critiques similaires (SensCritique)")

# ---------------------------
# CHARGEMENT DES DONNÉES
# ---------------------------
@st.cache_data
def load_data():
    """Charge et pré-traite les jeux de données."""
    df_fightclub = pd.read_csv("data/fightclub_critiques.csv")
    df_interstellar = pd.read_csv("data/interstellar_critique.csv")

    # Nettoyage des données pour accélérer les recherches
    df_fightclub = preprocess_dataframe(df_fightclub)
    df_interstellar = preprocess_dataframe(df_interstellar)

    return {"fightclub": df_fightclub, "interstellar": df_interstellar}

data = load_data()

# ---------------------------
# INTERFACE UTILISATEUR
# ---------------------------
film_choice = st.selectbox("🎞️ Choisis un film :", ["fightclub", "interstellar"])
user_input = st.text_area("📝 Écris ta critique ici :", height=150)
top_n = st.slider("Combien de recommandations veux-tu ?", 3, 10, 5)

if st.button("🔍 Trouver des critiques similaires"):
    if user_input.strip():
        df_selected = data[film_choice]
        recommandations = get_similar_reviews(df_selected, user_input, top_n=top_n)

        st.markdown(f"### 🎯 Résultats pour *{film_choice.capitalize()}* :")
        for _, row in recommandations.iterrows():
            with st.container():
                st.markdown(f"**{row['review_title'] if pd.notna(row['review_title']) else '(sans titre)'}**")
                st.markdown(f"⭐ **Note :** {row['rating']} | 👤 **Auteur :** {row['username']}")
                st.markdown(f"🧠 **Similarité :** {row['similarity_score']:.2f}")
                st.markdown(f"💬 {row['review_content'][:300]}...")
                st.markdown(f"[🔗 Voir la critique complète]({row['URL']})")
                st.markdown("---")
    else:
        st.warning("⚠️ Merci d’écrire une critique avant de lancer la recherche.")
