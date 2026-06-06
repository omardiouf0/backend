#!/usr/bin/env python3
"""
Script pour vérifier et créer un utilisateur de test pour UMMISCO.
Crée un utilisateur admin avec email: moussa.diop@ummisco.org et mot de passe: test123
"""

import psycopg2
from psycopg2 import sql, OperationalError
import sys
from app.core.security import hash_password

# Configuration de la base de données (doit correspondre à ton .env)
DB_CONFIG = {
    'host': 'localhost',
    'port': 5432,
    'database': 'Sensante',
    'user': 'postgres',
    'password': 'passer'  # À changer si différent dans ton .env
}

def test_connection():
    """Teste la connexion à la base de données"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.close()
        return True
    except OperationalError as e:
        print(f"❌ Erreur de connexion à la base de données: {e}")
        return False

def user_exists(email):
    """Vérifie si un utilisateur existe"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute('SELECT id, email, role FROM "user" WHERE email = %s', (email,))
        result = cursor.fetchone()
        conn.close()
        return result
    except Exception as e:
        print(f"❌ Erreur lors de la vérification de l'utilisateur: {e}")
        return None

def create_test_user():
    """Crée un utilisateur de test admin"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        
        # D'abord, vérifier si la contrainte existe et la supprimer si nécessaire
        cursor.execute("""
            SELECT constraint_name 
            FROM information_schema.check_constraints 
            WHERE constraint_name = 'user_role_check'
        """)
        if cursor.fetchone():
            print("⚠️  La contrainte 'user_role_check' existe toujours. Tentative de suppression...")
            try:
                cursor.execute('ALTER TABLE "user" DROP CONSTRAINT IF EXISTS user_role_check')
                conn.commit()
                print("✅ Contrainte 'user_role_check' supprimée avec succès")
            except Exception as e:
                print(f"⚠️  Impossible de supprimer la contrainte: {e}")
        
        # Vérifier la nouvelle contrainte
        cursor.execute("""
            SELECT constraint_name 
            FROM information_schema.check_constraints 
            WHERE constraint_name = 'ck_user_role'
        """)
        if not cursor.fetchone():
            print("⚠️  La contrainte 'ck_user_role' n'existe pas. Création...")
            try:
                cursor.execute('ALTER TABLE "user" ADD CONSTRAINT ck_user_role CHECK (role IN ("chercheur", "directeur", "partenaire", "admin"))')
                conn.commit()
                print("✅ Contrainte 'ck_user_role' créée avec succès")
            except Exception as e:
                print(f"⚠️  Impossible de créer la contrainte: {e}")
        
        # Hash du mot de passe
        hashed_password = hash_password("test123")
        
        # Vérifier si l'utilisateur existe déjà
        user = user_exists("moussa.diop@ummisco.org")
        
        if user:
            print(f"✅ Utilisateur trouvé: ID={user[0]}, Email={user[1]}, Rôle={user[2]}")
            # Mettre à jour le rôle si nécessaire
            if user[2] != 'admin':
                cursor.execute('UPDATE "user" SET role = %s, password_hash = %s WHERE email = %s', 
                             ('admin', hashed_password, 'moussa.diop@ummisco.org'))
                conn.commit()
                print("✅ Utilisateur mis à jour avec rôle 'admin' et mot de passe 'test123'")
        else:
            # Créer un nouvel utilisateur
            cursor.execute(
                'INSERT INTO "user" (email, password_hash, role, is_active) VALUES (%s, %s, %s, %s)',
                ('moussa.diop@ummisco.org', hashed_password, 'admin', True)
            )
            conn.commit()
            print("✅ Nouveau utilisateur créé: moussa.diop@ummisco.org / test123 (rôle: admin)")
        
        conn.close()
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la création de l'utilisateur: {e}")
        if 'conn' in locals():
            conn.close()
        return False

def check_all_users():
    """Affiche tous les utilisateurs"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cursor = conn.cursor()
        cursor.execute('SELECT id, email, role, is_active FROM "user" ORDER BY id')
        users = cursor.fetchall()
        conn.close()
        
        print("\n📋 Liste de tous les utilisateurs:")
        print("-" * 60)
        for user in users:
            status = "✅ Actif" if user[3] else "❌ Inactif"
            print(f"  ID: {user[0]}, Email: {user[1]}, Rôle: {user[2]}, {status}")
        print("-" * 60)
        return users
    except Exception as e:
        print(f"❌ Erreur lors de la récupération des utilisateurs: {e}")
        return []

if __name__ == "__main__":
    print("=" * 60)
    print("UMMISCO - Vérification et création d'utilisateur de test")
    print("=" * 60)
    print()
    
    # Tester la connexion
    if not test_connection():
        print("\n❌ Impossible de se connecter à la base de données.")
        print("Vérifiez que:")
        print("  1. PostgreSQL est démarré")
        print("  2. Les informations de connexion sont correctes dans DB_CONFIG")
        print("  3. La base de données 'Sensante' existe")
        sys.exit(1)
    
    print("✅ Connexion à la base de données réussie\n")
    
    # Vérifier les utilisateurs existants
    users = check_all_users()
    
    # Créer/corriger l'utilisateur de test
    print()
    create_test_user()
    
    # Afficher les utilisateurs à nouveau
    print()
    check_all_users()
    
    print("\n" + "=" * 60)
    print("✅ Configuration terminée!")
    print("=" * 60)
    print("\nVous pouvez maintenant vous connecter avec:")
    print("  Email: moussa.diop@ummisco.org")
    print("  Mot de passe: test123")
    print("  Rôle: admin")
    print("\nPour tester le frontend, ouvrez: frontend/index.html")
    print("=" * 60)
