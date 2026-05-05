# 🔐 Système d'Inscription et Connexion en Python

## Structure du projet

```
auth_system/
├── auth.py              ← Programme principal
└── utilisateurs.json    ← Créé automatiquement au 1er usage
```

## Lancer le programme

```bash
python auth.py
```

## Fonctionnalités

- ✅ Inscription avec nom + mot de passe
- ✅ Connexion avec vérification
- ✅ Stockage persistant en JSON
- ✅ Hachage SHA-256 des mots de passe

---

## 🔒 Pourquoi sécuriser les mots de passe ?

### ❌ Stockage en clair (DANGEREUX)
```json
{ "alice": { "mot_de_passe": "monSecret123" } }
```
Si quelqu'un accède au fichier → il voit TOUS les mots de passe directement.

### ✅ Stockage avec hash (SÉCURISÉ)
```json
{ "alice": { "mot_de_passe": "a665a45920422f9d..." } }
```
M�me en volant le fichier, il est impossible de retrouver le mot de passe original.

### Pourquoi c'est crucial ?

1. **Les fuites de données arrivent.** Même les grandes entreprises se font pirater.
2. **Les gens réutilisent leurs mots de passe.** Si un pirate vole le mot de passe
   de ton site, il essaiera sur Gmail, les banques, etc.
3. **Tu es responsable de tes utilisateurs.** Stocker des mots de passe en clair
   est une faute grave (légale et éthique).

### SHA-256 vs bcrypt

Ce projet utilise **SHA-256** pour la simplicité (débutant).
En production, on utilise **bcrypt** ou **argon2** qui sont plus résistants
aux attaques par force brute (ils sont volontairement lents à calculer).

---
