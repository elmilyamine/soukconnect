from decimal import Decimal

import pytest

from soukconnect.actions_panier import (
    AjouterArticle,
    ChangerQuantite,
    Historique,
    RetirerArticle,
)
from soukconnect.client import Client
from soukconnect.exceptions import StockInsuffisant
from soukconnect.panier import Panier
from soukconnect.produit import ProduitEnStock


def nouveau_panier() -> Panier:
    return Panier(Client("Youssef Alaoui", "youssef@example.ma", "Casablanca"))


def huile(stock: int = 10) -> ProduitEnStock:
    return ProduitEnStock(
        "ARG-250",
        "Huile d'argan 250 ml",
        Decimal("149.90"),
        stock,
    )


def test_ajouter_puis_annuler():
    panier, produit = nouveau_panier(), huile()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 2))

    assert panier.quantite_de(produit) == 2
    assert historique.peut_annuler()

    historique.annuler()

    assert panier.quantite_de(produit) == 0
    assert historique.peut_retablir()


def test_retirer_puis_annuler():
    panier, produit = nouveau_panier(), huile()
    historique = Historique()

    panier.ajouter(produit, 3)
    historique.executer(RetirerArticle(panier, produit))

    assert panier.quantite_de(produit) == 0

    historique.annuler()

    assert panier.quantite_de(produit) == 3


def test_changer_quantite_puis_annuler():
    panier, produit = nouveau_panier(), huile()
    historique = Historique()

    panier.ajouter(produit, 2)
    historique.executer(ChangerQuantite(panier, produit, 5))

    assert panier.quantite_de(produit) == 5

    historique.annuler()

    assert panier.quantite_de(produit) == 2


def test_annuler_puis_retablir():
    panier, produit = nouveau_panier(), huile()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 2))
    historique.annuler()

    assert panier.quantite_de(produit) == 0

    historique.retablir()

    assert panier.quantite_de(produit) == 2


def test_une_nouvelle_action_efface_le_redo():
    panier, produit = nouveau_panier(), huile()
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 1))
    historique.annuler()

    assert historique.peut_retablir()

    historique.executer(AjouterArticle(panier, produit, 2))

    assert not historique.peut_retablir()
    assert panier.quantite_de(produit) == 2


def test_une_action_echouee_n_est_pas_empilee():
    panier, produit = nouveau_panier(), huile(stock=3)
    historique = Historique()

    with pytest.raises(StockInsuffisant):
        historique.executer(AjouterArticle(panier, produit, 5))

    assert not historique.peut_annuler()
    assert panier.quantite_de(produit) == 0


def test_une_action_echouee_ne_detruit_pas_le_redo():
    panier, produit = nouveau_panier(), huile(stock=3)
    historique = Historique()

    historique.executer(AjouterArticle(panier, produit, 1))
    historique.annuler()

    with pytest.raises(StockInsuffisant):
        historique.executer(AjouterArticle(panier, produit, 5))

    assert historique.peut_retablir()

    historique.retablir()

    assert panier.quantite_de(produit) == 1


def test_historique_vide():
    historique = Historique()

    assert historique.annuler() is None
    assert historique.retablir() is None
    assert not historique.peut_annuler()
    assert not historique.peut_retablir()
