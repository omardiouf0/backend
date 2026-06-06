# UMMISCO Backend - Déploiement Docker

Ce guide explique comment déployer le backend UMMISCO avec Docker et Docker Compose.

## 📋 Prérequis

- [Docker](https://www.docker.com/get-started) (version 20.10+)
- [Docker Compose](https://docs.docker.com/compose/install/) (version 1.27+)
- 2 Go de RAM minimum

---

## 🚀 Déploiement Rapide

### 1. Cloner le projet (si ce n'est pas déjà fait)
```bash
git clone <repository-url> ummisco
cd ummisco
```

### 2. Configurer l'environnement

Copiez le fichier de configuration Docker :
```bash
# Pour le développement
cp docker.env .env

# Pour la production, créez un .env avec des valeurs sécurisées
cp docker.env .env
# Puis éditez .env avec vos propres valeurs
```

### 3. Lancer les conteneurs

#### Développement (backend + PostgreSQL)
```bash
docker-compose up -d
```

#### Production (backend + PostgreSQL + Nginx + Redis)
```bash
docker-compose --profile production up -d
```

### 4. Vérifier le déploiement

```bash
# Voir les conteneurs en cours
docker-compose ps

# Voir les logs
docker-compose logs -f backend

# Tester l'API
curl http://localhost:8000/
curl http://localhost:8000/api/health/
```

---

## 📦 Services Disponibles

| Service | Port | URL | Description |
|---------|------|-----|-------------|
| Backend API | 8000 | http://localhost:8000 | FastAPI Backend |
| PostgreSQL | 5432 | localhost:5432 | Base de données |
| Nginx (prod) | 80/443 | http://localhost | Reverse Proxy |
| Redis (prod) | 6379 | localhost:6379 | Cache |

---

## 🎯 Commandes Utiles

### Démarrer
```bash
docker-compose up -d
```

### Arrêter
```bash
docker-compose down
```

### Arrêter et supprimer les volumes
```bash
docker-compose down -v
```

### Reconstruire l'image
```bash
docker-compose build --no-cache
```

### Appliquer les migrations manuellement
```bash
docker-compose exec backend alembic upgrade head
```

### Accéder à la base de données
```bash
docker-compose exec postgres psql -U ummisco_user -d ummisco
```

### Voir les logs
```bash
docker-compose logs -f backend
docker-compose logs -f postgres
```

### Exécuter des tests
```bash
docker-compose exec backend python -m pytest
```

---

## 🔧 Configuration

### Variables d'environnement

Éditez le fichier `.env` pour configurer :

```env
# Base de données
POSTGRES_DB=ummisco
POSTGRES_USER=ummisco_user
POSTGRES_PASSWORD=ummisco_pass

# JWT
JWT_SECRET_KEY=votre-clé-sécurisée-ici
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Application
DEBUG=false
LOG_LEVEL=INFO
```

> ⚠️ **IMPORTANT** : Changez `JWT_SECRET_KEY` en production !
> Générez une clé sécurisée : `python -c "import secrets; print(secrets.token_hex(32))"`

### Configuration PostgreSQL

La base de données est configurée automatiquement avec :
- Nom : `ummisco`
- Utilisateur : `ummisco_user`
- Mot de passe : `ummisco_pass`

Vous pouvez modifier ces valeurs dans le `.env` ou directement dans `docker-compose.yml`.

---

## 🌐 Accéder à l'API

### Swagger UI (Documentation)
```
http://localhost:8000/docs
```

### ReDoc (Documentation alternative)
```
http://localhost:8000/redoc
```

### OpenAPI JSON
```
http://localhost:8000/openapi.json
```

---

## 📊 Initialisation de la Base de Données

### Automatique (recommandé)

Le `docker-compose.yml` est configuré pour appliquer les migrations automatiquement au démarrage :
```yaml
command: sh -c "alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port 8000"
```

### Manuel

Si vous préférez appliquer les migrations manuellement :

1. Modifiez `docker-compose.yml` pour enlever la commande personnalisée
2. Lancez les conteneurs : `docker-compose up -d`
3. Appliquez les migrations : `docker-compose exec backend alembic upgrade head`

---

## 🔒 Sécurité en Production

### 1. Utiliser des variables d'environnement sécurisées

Ne jamais commiter `.env` dans git !

### 2. Changer tous les mots de passe par défaut

- `POSTGRES_PASSWORD`
- `JWT_SECRET_KEY`

### 3. Activer le profile production

```bash
docker-compose --profile production up -d
```

Cela active Nginx et Redis.

### 4. Configurer HTTPS avec Nginx

1. Créez un dossier `certs/`
2. Ajoutez vos certificats SSL :
   - `certs/ssl.crt`
   - `certs/ssl.key`
3. Configurez `nginx.conf` pour utiliser SSL

---

## 🛠️ Dépannage

### Problème : Le conteneur backend crash au démarrage

**Cause possible** : Les migrations échouent

**Solution** :
```bash
docker-compose logs backend
# Corrigez le problème dans les migrations, puis :
docker-compose down
docker-compose up -d
```

### Problème : Impossible de se connecter à PostgreSQL

**Cause possible** : Mauvaises informations de connexion

**Solution** :
```bash
# Vérifiez que PostgreSQL est en bonne santé
docker-compose ps

# Testez la connexion
docker-compose exec backend python -c "
from app.db.session import SessionLocal
try:
    db = SessionLocal()
    print('Connection successful!')
    db.close()
except Exception as e:
    print(f'Connection failed: {e}')
"
```

### Problème : Erreur de contrainte sur le rôle utilisateur

**Cause possible** : Migration non appliquée

**Solution** :
```bash
docker-compose exec backend alembic upgrade head
```

### Problème : Port 8000 déjà utilisé

**Cause possible** : Un autre service utilise le port

**Solution** :
```bash
# Trouvez le processus
netstat -ano | findstr :8000

# Arrêtez le processus ou changez le port dans docker-compose.yml
```

---

## 📝 Structure des Fichiers Docker

```
ummisco/
├── Dockerfile              # Configuration de l'image backend
├── docker-compose.yml      # Orchestration des services
├── docker.env              # Variables d'environnement par défaut
├── .dockerignore            # Fichiers à exclure du build
└── nginx.conf               # Configuration Nginx (optionnel)
```

---

## 🎓 Bonnes Pratiques

1. **Ne jamais utiliser `--root`** dans Docker
2. **Toujours utiliser des images spécifiques** (ex: `python:3.12-slim`)
3. **Minimiser la taille des images** avec multi-stage build
4. **Utiliser des health checks** pour tous les services
5. **Configurer le restart policy** à `unless-stopped`
6. **Séparer les configurations** (dev vs prod)
7. **Ne pas commiter les secrets** dans git

---

## 📞 Support

Pour les problèmes liés à Docker :
1. Vérifiez les logs : `docker-compose logs`
2. Consultez la documentation Docker
3. Vérifiez que les ports ne sont pas bloqués par un firewall
