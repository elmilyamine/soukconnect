import pytest

from soukconnect.cooperative import Cooperative


def test_creation_cooperative():
    coop = Cooperative("Artisans Atlas", "Marrakech")

    assert coop.nom == "Artisans Atlas"
    assert coop.ville == "Marrakech"


def test_nettoyage_nom_et_ville():
    coop = Cooperative("  Artisans Atlas  ", " Marrakech ")

    assert coop.nom == "Artisans Atlas"
    assert coop.ville == "Marrakech"


def test_nom_obligatoire():
    with pytest.raises(ValueError):
        Cooperative("   ", "Marrakech")


def test_produits_vide():
    coop = Cooperative("Artisans Atlas", "Marrakech")

    assert coop.produits == ()
