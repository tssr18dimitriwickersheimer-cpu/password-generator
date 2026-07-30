#!/usr/bin/env python3
"""
password_generator.py

Générateur de mots de passe sécurisés en ligne de commande.

Utilise le module `secrets` (et non `random`) car `secrets` est conçu
pour la génération de valeurs cryptographiquement sûres, adapté aux
mots de passe, tokens et clés — contrairement à `random`, prévisible
et donc inadapté à un usage sécuritaire.
"""

import argparse
import secrets
import string
import sys
import math

def generate_password(length: int = 16, use_symbols: bool = True) -> str:
    """
    Génère un mot de passe aléatoire sécurisé.

    Garantit la présence d'au moins un caractère de chaque catégorie
    utilisée (minuscule, majuscule, chiffre, et symbole si activé),
    afin de respecter les exigences classiques de complexité.

    Args:
        length: longueur du mot de passe (minimum 8).
        use_symbols: inclure des symboles de ponctuation.

    Returns:
        Le mot de passe généré.

    Raises:
        ValueError: si length < 8, ou si la longueur est trop faible
            pour inclure toutes les catégories de caractères requises.
    """
    if length < 8:
        raise ValueError("La longueur minimale recommandée est de 8 caractères.")

    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.?/"

    pools = [lower, upper, digits]
    if use_symbols:
        pools.append(symbols)

    if length < len(pools):
        raise ValueError(
            f"La longueur ({length}) est trop courte pour inclure "
            f"toutes les catégories de caractères requises ({len(pools)})."
        )

    # Garantit au moins un caractère de chaque catégorie
    password_chars = [secrets.choice(pool) for pool in pools]

    # Complète le reste avec l'ensemble combiné
    all_chars = "".join(pools)
    password_chars += [secrets.choice(all_chars) for _ in range(length - len(pools))]

    # Mélange pour éviter un ordre prévisible (catégories toujours au même endroit)
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)

def estimate_strength(password: str) -> tuple[float, str]:
    """
    Estime la force d'un mot de passe via son entropie en bits.

    Returns:
        Un tuple (entropie_en_bits, label_de_force)
    """
    pool_size = 0
    if any(c in string.ascii_lowercase for c in password):
        pool_size += 26
    if any(c in string.ascii_uppercase for c in password):
        pool_size += 26
    if any(c in string.digits for c in password):
        pool_size += 10
    if any(c not in string.ascii_letters + string.digits for c in password):
        pool_size += 32  # approximation pour les symboles

    if pool_size == 0:
        return 0.0, "vide"

    entropy = len(password) * math.log2(pool_size)

    if entropy < 28:
        label = "très faible"
    elif entropy < 36:
        label = "faible"
    elif entropy < 60:
        label = "correct"
    elif entropy < 128:
        label = "fort"
    else:
        label = "très fort"

    return round(entropy, 1), label

def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Génère un ou plusieurs mots de passe sécurisés."
    )
    parser.add_argument(
        "-l", "--length",
        type=int,
        default=16,
        help="Longueur du mot de passe (défaut : 16, minimum : 8).",
    )
    parser.add_argument(
        "-n", "--count",
        type=int,
        default=1,
        help="Nombre de mots de passe à générer (défaut : 1).",
    )
    parser.add_argument(
        "--no-symbols",
        action="store_true",
        help="Exclure les symboles de ponctuation.",
    )
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    try:
        for _ in range(args.count):
            pwd = generate_password(length=args.length, use_symbols=not args.no_symbols)
            entropy, strength = estimate_strength(pwd)
            print(f"{pwd}  (entropie: {entropy} bits — {strength})")
    except ValueError as e:
        print(f"Erreur : {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
