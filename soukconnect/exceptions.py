"""Exceptions métier de SoukConnect."""


class ErreurSoukConnectError(Exception):
    """Racine de toutes les erreurs métier du projet."""


class StockInsuffisantError(ErreurSoukConnectError):
    """La quantité demandée dépasse le stock disponible."""

    def __init__(self, sku: str, demande: int, disponible: int):
        super().__init__(
            f"Stock insuffisant pour {sku} : {demande} demandé(s), {disponible} disponible(s)"
        )
        self.sku = sku
        self.demande = demande
        self.disponible = disponible


class QuantiteInvalideError(ErreurSoukConnectError):
    """Une quantité doit être un entier strictement positif."""


class PanierVideError(ErreurSoukConnectError):
    """On ne peut pas commander un panier vide."""


class TransitionInterditeError(ErreurSoukConnectError):
    """Le statut actuel de la commande n'autorise pas cette action."""


class PaiementRefuseError(ErreurSoukConnectError):
    """Un paiement a été refusé."""


# Alias de compatibilité avec les anciens noms
StockInsuffisant = StockInsuffisantError
QuantiteInvalide = QuantiteInvalideError
PanierVide = PanierVideError
TransitionInterdite = TransitionInterditeError
PaiementRefuse = PaiementRefuseError
