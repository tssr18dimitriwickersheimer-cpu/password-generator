# 🔐 Password Generator

Générateur de mots de passe sécurisés en ligne de commande, écrit en Python.

## Pourquoi ce projet ?

La plupart des générateurs de mots de passe "débutant" utilisent le module
`random`, qui n'est **pas cryptographiquement sûr** : ses valeurs sont
prévisibles si l'on connaît l'état interne du générateur. Ce script utilise
à la place le module [`secrets`](https://docs.python.org/3/library/secrets.html),
conçu par la bibliothèque standard Python spécifiquement pour générer des
tokens, clés et mots de passe.

Le mot de passe généré garantit également la présence d'au moins un
caractère de chaque catégorie (minuscule, majuscule, chiffre, symbole),
afin de respecter les exigences classiques de complexité.

## Installation

```bash
git clone https://github.com/D-Wicker/password-generator.git
cd password-generator
```

Aucune dépendance externe : uniquement la bibliothèque standard Python (≥ 3.8).

## Utilisation

```bash
# Mot de passe par défaut (16 caractères, avec symboles)
python3 password_generator.py

# Longueur personnalisée
python3 password_generator.py --length 24

# Générer plusieurs mots de passe d'un coup
python3 password_generator.py --count 5

# Sans symboles (utile pour certains formulaires restrictifs)
python3 password_generator.py --no-symbols

# Combiner les options
python3 password_generator.py -l 32 -n 3 --no-symbols
```

### Exemple de sortie

```
$ python3 password_generator.py --length 20
Xk8#mQ2p!Rv7@nL4tYw$  (entropie: 131.1 bits — très fort)
```

## Tests

```bash
python3 -m unittest test_password_generator.py -v
```

## Structure du projet

```
.
├── .github/
│   └── workflows/
│       └── ci.yml              ---> Pipeline d'intégration continue
├── password_generator.py       ---> Script principal (CLI)
├── test_password_generator.py  # Tests unitaires
├── README.md
├── .gitignore
└── LICENSE
```

## Pistes d'évolution

- [ ] Export vers un fichier / intégration avec un gestionnaire de mots de passe
- [ ] Interface graphique simple (Tkinter) ou web (Flask)

## Licence

Ce projet est sous licence MIT — voir le fichier [LICENSE](LICENSE).

---

*Projet réalisé dans le cadre de ma formation en Licence Systèmes, Réseaux et Cloud Computing.*
