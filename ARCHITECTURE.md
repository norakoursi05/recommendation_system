Architecture du système de recommandation

Ce document présente l’architecture complète du système de recommandation de critiques, ainsi que la justification des choix techniques.
Le projet repose sur un pipeline NLP simple mais efficace, basé sur des embeddings de phrases et une recherche par similarité cosinus.

1. Présentation générale

L’objectif du système est de recommander les critiques les plus similaires à une critique saisie par un utilisateur.
L'ensemble repose sur une approche NLP moderne utilisant des sentence embeddings multilingues.

Le système est composé de quatre grandes étapes :

Chargement et prétraitement des données

Vectorisation des critiques (embeddings)

Calcul de similarité et recommandation

Exposition via API Flask et interface Streamlit

2. Schéma global de l’architecture

Voici le schéma global du pipeline fonctionnel :
![Architecture du système](docs/architecture.png)

3. Description détaillée du pipeline
3.1. Données

Les données proviennent de fichiers CSV contenant des critiques SensCritique.
Chaque critique comporte :

texte (review_content)

titre

note utilisateur

auteur

URL source

dates, vues, ID…

Le format CSV est adapté car il est léger, lisible et facile à manipuler via Pandas.

3.2. Prétraitement du texte (preprocess.py)

Avant d’effectuer la vectorisation, le texte doit être nettoyé.
Le module preprocess.py réalise les opérations suivantes :

Suppression des balises HTML via BeautifulSoup

Passage en minuscule

Suppression de la ponctuation

Suppression des stopwords français

Nettoyage léger des mots

Justification académique

Un texte brut contient du bruit lexical (balises HTML, majuscules, mots fréquents), ce qui peut perturber la représentation vectorielle.
Le prétraitement améliore la cohérence du signal linguistique tout en préservant la sémantique utile.

3.3. Vectorisation (vectorizer.py)

Le module encode les critiques en utilisant :

➤ Modèle utilisé

sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2

Avantages :

Multilingue (support du français)

Embeddings compacts (384 dimensions)

Très performant pour des tâches de similarité textuelle

Temps d’inférence faible (idéal pour une API locale)

Modèle léger ne nécessitant pas de GPU

Pourquoi des embeddings ?

Les embeddings capturent la sémantique plutôt que les mots isolés.
Deux textes proches auront deux vecteurs proches dans l’espace vectoriel.

3.4. Calcul de similarité et recommandation (recommender.py)

La recommandation fonctionne en trois étapes :

Vectorisation de la critique saisie par l’utilisateur

Comparaison avec tous les embeddings existants

Tri décroissant des scores de similarité (cosinus)

La similarité cosinus est utilisée car :

elle est robuste aux différences de longueur des textes

elle mesure l’orientation (le sens), pas la norme

largement utilisée pour des tâches de recherche sémantique

Formule :
sim(a, b) = cos(θ) = (a ⋅ b) / (||a|| × ||b||)


Le système retourne les Top-N critiques les plus proches.

4. Application (API + Interface)
4.1. API Flask (app.py)

Une API minimale permet de :

envoyer une critique utilisateur

récupérer les critiques similaires au format JSON

Endpoint principal :
POST /recommend


L’API peut être utilisée par n’importe quel front-end ou outil (Postman, Curl…).

4.2. Interface Streamlit (app_streamlit.py)

Streamlit offre une interface interactive permettant de :

sélectionner le film

saisir une critique

afficher les recommandations sous forme structurée

visualiser la similarité, le titre, l’auteur, la note et la source

Pourquoi Streamlit ?

simple à mettre en place

idéal pour démontrer un prototype NLP

compatible avec Pandas

interface claire sans HTML/CSS

5. Justification des choix techniques
Technologie	Rôle	Justification
Python	Langage principal	riche en librairies NLP, simple à lire
Pandas	Chargement / nettoyage des données	efficace pour manipuler des tableaux
BeautifulSoup	Suppression HTML	évite le bruit dans le texte
SentenceTransformers	embeddings	performance + vitesse
MiniLM	modèle NLP	multilingue, léger, idéal pour similarité
Scikit-Learn	Similarité cosinus	méthode standard
Flask	API backend	simple, rapide, parfait pour un test
Streamlit	Interface UI	très bon pour la visualisation NLP
6. Structure du projet
recommendation_system/
│
├── data/
│   ├── fightclub_critiques.csv
│   └── interstellar_critique.csv
│
├── src/
│   ├── preprocess.py
│   ├── vectorizer.py
│   ├── recommender.py
│   ├── app_streamlit.py
│   └── app.py
│
├── ARCHITECTURE.md
├── README.md
└── requirements.txt

7. Conclusion

L’architecture adoptée est volontairement simple, modulaire et efficace.
Elle exploite des techniques NLP modernes afin de fournir une recommandation pertinente tout en restant légère et facile à déployer.

Elle permet également d’ajouter rapidement de nouveaux films, de nouveaux modèles d’embeddings, ou de nouveaux formats d’interface sans modifier le cœur du système.