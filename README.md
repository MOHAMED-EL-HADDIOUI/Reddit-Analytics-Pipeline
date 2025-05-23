# Reddit Analytics Pipeline

[![GitHub](https://img.shields.io/badge/GitHub-Repository-blue?logo=github)](https://github.com/MOHAMED-EL-HADDIOUI/Reddit-Analytics-Pipeline.git)

Un pipeline d'analyse de données Reddit moderne, orchestré avec Apache Airflow, pour extraire, stocker, charger et visualiser les données du subreddit [r/dataengineering](https://www.reddit.com/r/dataengineering/).

## Fonctionnalités

- Extraction automatisée des posts Reddit via l'API PRAW
- Stockage local des données au format CSV
- Chargement des données dans une base PostgreSQL locale
- Orchestration complète avec Apache Airflow (Docker Compose)
- Visualisation interactive des données (Plotly)

## Prérequis

- Python 3.8+
- Docker & Docker Compose
- Reddit API credentials ([Créer une application Reddit](https://www.reddit.com/prefs/apps))

## Installation

1. **Cloner le dépôt**
   ```bash
   git clone https://github.com/MOHAMED-EL-HADDIOUI/Reddit-Analytics-Pipeline.git
   cd Reddit-Analytics-Pipeline
   ```
2. **Installer les dépendances Python**
   ```bash
   pip install -r requirements.txt
   ```
3. **Configurer les accès Reddit et PostgreSQL**
   - Modifier `airflow/extraction/configuration.conf` avec vos identifiants Reddit et PostgreSQL.

## Lancement du pipeline (via Docker Compose)

1. **Démarrer les services**
   ```bash
   docker-compose up -d
   ```
2. **Accéder à Airflow**
   - URL : http://localhost:8080
   - Identifiants : airflow / airflow
3. **Déclencher le pipeline**
   - Activer et lancer le DAG `reddit_analytics_pipeline` dans l'UI Airflow.

## Visualisation des données

Après extraction, générez les visualisations interactives :
```bash
python airflow/visualization/visualize_data.py
```
Les fichiers HTML seront dans le dossier `visualizations/`.

## Structure du projet

```
.
├── airflow/
│   ├── dags/
│   │   └── reddit_analytics_pipeline.py
│   ├── extraction/
│   │   ├── configuration.conf
│   │   ├── extract_reddit_etl.py
│   │   ├── load_postgres_etl.py
│   │   └── validation.py
│   └── visualization/
│       └── visualize_data.py
├── data/
├── visualizations/
├── requirements.txt
├── docker-compose.yaml
└── README.md
```

## Licence

Ce projet est open-source sous licence MIT.

---

Pour toute question, contactez [MOHAMED-EL-HADDIOUI](https://github.com/MOHAMED-EL-HADDIOUI).
