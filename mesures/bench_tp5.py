"""Benchmark TP5 : recherche par prix et complexité des arbres."""

from __future__ import annotations

import argparse
import csv
import random
import statistics
import time
from bisect import bisect_left, bisect_right
from decimal import Decimal
from pathlib import Path
from types import SimpleNamespace

import matplotlib.pyplot as plt

from soukconnect.arbre_prix import ArbrePrix

DOSSIER = Path("docs/mesures")
GRAINE = 2026
NB_SERIES = 5
NB_REQUETES = 20


def creer_produits(n: int) -> list[SimpleNamespace]:
    """Crée des produits de test avec des prix aléatoires."""
    rng = random.Random(GRAINE + n)
    return [SimpleNamespace(prix=Decimal(rng.randrange(100, 100_000)) / 100) for _ in range(n)]


def creer_requetes() -> list[tuple[Decimal, Decimal]]:
    """Crée 20 fourchettes de prix étroites."""
    rng = random.Random(GRAINE)
    requetes = []

    for _ in range(NB_REQUETES):
        minimum = Decimal(rng.randrange(100, 900))
        maximum = minimum + Decimal("10")
        requetes.append((minimum, maximum))

    return requetes


def mesurer(fonction, requetes) -> float:
    """Retourne le temps moyen par requête, en millisecondes."""
    durees = []

    for _ in range(NB_SERIES):
        debut = time.perf_counter()

        for minimum, maximum in requetes:
            fonction(minimum, maximum)

        fin = time.perf_counter()
        durees.append((fin - debut) * 1000 / len(requetes))

    return statistics.median(durees)


def benchmark(n: int, requetes) -> dict:
    produits = creer_produits(n)

    # Construction de l'arbre avec des prix aléatoires.
    arbre = ArbrePrix()
    for produit in produits:
        arbre.inserer(produit)

    # Liste triée et tableau de prix pour bisect.
    produits_tries = sorted(produits, key=lambda p: p.prix)
    prix_tries = [p.prix for p in produits_tries]

    def recherche_lineaire(minimum, maximum):
        return [p for p in produits if minimum <= p.prix <= maximum]

    def recherche_arbre(minimum, maximum):
        return arbre.rechercher_intervalle(minimum, maximum)

    def recherche_bisect(minimum, maximum):
        debut = bisect_left(prix_tries, minimum)
        fin = bisect_right(prix_tries, maximum)
        return produits_tries[debut:fin]

    temps_lineaire = mesurer(recherche_lineaire, requetes)
    temps_arbre = mesurer(recherche_arbre, requetes)
    temps_bisect = mesurer(recherche_bisect, requetes)

    return {
        "n": n,
        "hauteur": arbre.hauteur(),
        "lineaire": temps_lineaire,
        "arbre": temps_arbre,
        "bisect": temps_bisect,
    }


def mesurer_construction_degeneree() -> list[tuple[int, float]]:
    """Mesure la construction d'un ABR avec des prix déjà triés."""
    resultats = []

    for n in (1000, 2000, 4000, 8000):
        arbre = ArbrePrix()
        debut = time.perf_counter()

        for i in range(n):
            produit = SimpleNamespace(prix=Decimal(i))
            arbre.inserer(produit)

        duree = time.perf_counter() - debut
        resultats.append((n, duree))

    return resultats


def sauvegarder_csv(resultats: list[dict]) -> None:
    DOSSIER.mkdir(parents=True, exist_ok=True)
    chemin = DOSSIER / "resultats_tp5.csv"

    with chemin.open("w", newline="", encoding="utf-8") as fichier:
        colonnes = ["n", "hauteur", "lineaire_ms", "arbre_ms", "bisect_ms"]
        writer = csv.DictWriter(fichier, fieldnames=colonnes)
        writer.writeheader()

        for r in resultats:
            writer.writerow(
                {
                    "n": r["n"],
                    "hauteur": r["hauteur"],
                    "lineaire_ms": f"{r['lineaire']:.6f}",
                    "arbre_ms": f"{r['arbre']:.6f}",
                    "bisect_ms": f"{r['bisect']:.6f}",
                }
            )

    print(f"\nCSV sauvegardé : {chemin}")


def sauvegarder_courbe(resultats: list[dict]) -> None:
    DOSSIER.mkdir(parents=True, exist_ok=True)

    tailles = [r["n"] for r in resultats]

    plt.figure(figsize=(9, 5))
    plt.plot(tailles, [r["lineaire"] for r in resultats], marker="o", label="Filtre linéaire")
    plt.plot(tailles, [r["arbre"] for r in resultats], marker="s", label="Arbre binaire")
    plt.plot(tailles, [r["bisect"] for r in resultats], marker="^", label="Liste triée + bisect")

    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Nombre de produits (n)")
    plt.ylabel("Temps moyen par requête (ms)")
    plt.title("TP5 - Comparaison des recherches par prix")
    plt.grid(True, which="both", linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()

    chemin = DOSSIER / "courbe_tp5.png"
    plt.savefig(chemin, dpi=150)
    plt.close()

    print(f"Courbe sauvegardée : {chemin}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--grand",
        action="store_true",
        help="Ajoute un test avec 1 000 000 de produits.",
    )
    args = parser.parse_args()

    tailles = [1000, 10000, 100000]

    if args.grand:
        tailles.append(1000000)

    requetes = creer_requetes()
    resultats = []

    print("\nBenchmark TP5 - Médiane de 5 séries")
    print("-" * 76)
    print(
        f"{'n':>10} | {'hauteur':>10} | {'linéaire (ms)':>14} | "
        f"{'arbre (ms)':>12} | {'bisect (ms)':>12}"
    )
    print("-" * 76)

    for n in tailles:
        print(f"Mesure en cours pour n = {n} ...")
        r = benchmark(n, requetes)
        resultats.append(r)

        print(
            f"{r['n']:>10} | {r['hauteur']:>10} | "
            f"{r['lineaire']:>14.6f} | "
            f"{r['arbre']:>12.6f} | "
            f"{r['bisect']:>12.6f}"
        )

    sauvegarder_csv(resultats)
    sauvegarder_courbe(resultats)

    print("\nConstruction d'un arbre avec des prix déjà triés")
    print("-" * 45)

    for n, duree in mesurer_construction_degeneree():
        print(f"n = {n:>5} : {duree:.6f} seconde(s)")

    print("\nBenchmark terminé.")


if __name__ == "__main__":
    main()
