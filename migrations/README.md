# Alembic Migrations pour UMMISCO Backend

## 📋 Configuration

Alembic est configuré pour gérer les migrations de la base de données PostgreSQL `Sensante`.

## 🚀 Commandes de base

### Créer une nouvelle migration
```bash
# Générer une migration automatique (détecte les changements dans les modèles)
alembic revision --autogenerate -m "Description de la migration"

# Exemple : Ajouter un nouveau champ à User
alembic revision --autogenerate -m "Add phone field to User"
```

### Appliquer les migrations
```bash
# Appliquer toutes les migrations non encore appliquées
alembic upgrade head

# Appliquer une migration spécifique
alembic upgrade <revision_id>
```

### Revenir en arrière
```bash
# Revenir d'une migration
alembic downgrade -1

# Revenir à une révision spécifique
alembic downgrade <revision_id>
```

### Voir l'historique
```bash
# Lister toutes les migrations
alembic history

# Voir les différences entre la base et les modèles
alembic current
```

## 📝 Bonnes pratiques

1. **Toujours** utiliser `--autogenerate` pour créer les migrations
2. **Vérifiez** toujours le code généré avant de commiter
3. **Testez** les migrations avant de les déployer en production
4. **Ne modifiez pas** les migrations déjà appliquées

## ⚠️ Dépannage

### Problème : "No module named 'alembic'"
```bash
pip install alembic
```

### Problème : "table already exists"
```bash
# Si les tables existent déjà, créez une migration initiale manuellement
alembic stamp head  # Marque toutes les migrations comme appliquées
```

### Problème : Erreur de connexion à la base
Vérifiez que PostgreSQL est lancé et que les credentials dans `alembic.ini` sont corrects.

## 🔧 Fichiers importants

- `alembic.ini` : Configuration de la connexion à la base
- `env.py` : Import des modèles et configuration metadata
- `versions/` : Dossier contenant toutes les migrations

## 📊 Statut

- ✅ Alembic initialisé
- ✅ Configuration complétée
- ✅ Migration initiale générée
- ✅ Toutes les tables incluses
