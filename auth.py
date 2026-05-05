import json
import hashlib
import os

# Fichier de stockage des utilisateurs
FICHIER_UTILISATEURS = "utilisateurs.json"


# ─────────────────────────────────────────────
# Fonctions de base
# ─────────────────────────────────────────────

def hasher_mot_de_passe(mot_de_passe):
    """Transforme un mot de passe en une empreinte sécurisée (hash SHA-256)."""
    return hashlib.sha256(mot_de_passe.encode()).hexdigest()


def charger_utilisateurs():
    """Charge les utilisateurs depuis le fichier JSON."""
    if not os.path.exists(FICHIER_UTILISATEURS):
        return {}
    with open(FICHIER_UTILISATEURS, "r") as f:
        return json.load(f)


def sauvegarder_utilisateurs(utilisateurs):
    """Sauvegarde les utilisateurs dans le fichier JSON."""
    with open(FICHIER_UTILISATEURS, "w") as f:
        json.dump(utilisateurs, f, indent=4)


# ─────────────────────────────────────────────
# Inscription
# ─────────────────────────────────────────────

def inscrire(nom, mot_de_passe):
    """
    Inscrit un nouvel utilisateur.
    Retourne True si succès, False si le nom existe déjà.
    """
    utilisateurs = charger_utilisateurs()

    if nom in utilisateurs:
        print(f"  ❌ Le nom '{nom}' est déjà pris.")
        return False

    utilisateurs[nom] = {
        "mot_de_passe": hasher_mot_de_passe(mot_de_passe)
    }
    sauvegarder_utilisateurs(utilisateurs)
    print(f"  ✅ Compte créé avec succès pour '{nom}'.")
    return True


# ─────────────────────────────────────────────
# Connexion
# ─────────────────────────────────────────────

def connecter(nom, mot_de_passe):
    """
    Vérifie les identifiants de l'utilisateur.
    Retourne True si la connexion réussit, False sinon.
    """
    utilisateurs = charger_utilisateurs()

    if nom not in utilisateurs:
        print("  ❌ Nom d'utilisateur introuvable.")
        return False

    hash_saisi = hasher_mot_de_passe(mot_de_passe)
    hash_stocke = utilisateurs[nom]["mot_de_passe"]

    if hash_saisi == hash_stocke:
        print(f"  ✅ Connexion réussie. Bienvenue, {nom} !")
        return True
    else:
        print("  ❌ Mot de passe incorrect.")
        return False


# ─────────────────────────────────────────────
# Menu principal
# ─────────────────────────────────────────────

def menu():
    """Affiche le menu interactif."""
    print("\n" + "=" * 40)
    print("   🔐 Système d'Authentification")
    print("=" * 40)
    print("  1. S'inscrire")
    print("  2. Se connecter")
    print("  3. Quitter")
    print("=" * 40)

    choix = input("  Votre choix (1/2/3) : ").strip()
    return choix


def main():
    """Point d'entrée du programme."""
    while True:
        choix = menu()

        if choix == "1":
            print("\n  --- Inscription ---")
            nom = input("  Nom d'utilisateur : ").strip()
            mdp = input("  Mot de passe       : ").strip()
            if nom and mdp:
                inscrire(nom, mdp)
            else:
                print("  ⚠️  Veuillez entrer un nom et un mot de passe.")

        elif choix == "2":
            print("\n  --- Connexion ---")
            nom = input("  Nom d'utilisateur : ").strip()
            mdp = input("  Mot de passe       : ").strip()
            connecter(nom, mdp)

        elif choix == "3":
            print("\n  👋 Au revoir !\n")
            break

        else:
            print("  ⚠️  Choix invalide. Entrez 1, 2 ou 3.")


if __name__ == "__main__":
    main()
