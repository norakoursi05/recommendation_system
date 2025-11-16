# Image Python slim (légère et sécurisée)
FROM python:3.12-slim

# Désactivation de la création de .pyc + buffer stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Installation des dépendances système minimales
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Création d’un répertoire d’app
WORKDIR /app

# Copie du fichier requirements
COPY requirements.txt .

# Installation des bibliothèques Python
RUN pip install --no-cache-dir -r requirements.txt

# Copie du reste du projet
COPY . .

# (Optionnel) définir un utilisateur non-root
RUN useradd -m appuser
USER appuser

# Commande par défaut (à adapter au nom de ton script)
CMD ["python", "app_streamlit.py"]