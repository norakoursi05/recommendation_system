# Système de recommandation de critiques (SensCritique)

Ce projet a été réalisé dans le cadre d’un test technique.  
Il permet à un utilisateur de saisir une critique de film et d’obtenir automatiquement des critiques similaires provenant de SensCritique.

Les recommandations sont basées sur des embeddings sémantiques et une mesure de similarité cosinus.

---

## Fonctionnalités

- Recommandation de critiques similaires pour un film donné  
- Analyse d’une critique saisie librement par l’utilisateur  
- Embeddings multilingues via **SentenceTransformers (MiniLM)**  
- API REST minimale via **Flask**  
- Interface utilisateur interactive via **Streamlit**  
- Prétraitement automatique des critiques (suppression HTML, nettoyage, etc.)  

---

##  Architecture (résumé)

    Données CSV (SensCritique)
    ↓
    Prétraitement du texte (cleaning & normalisation)
    ↓
    Embeddings avec MiniLM (SentenceTransformers)
    ↓
    Similarité cosinus
    ↓
    Recommandation des critiques les plus proches
    ↓
    Interface Streamlit ou API Flask

