# Hiérarchie des classes — SoukConnect

## 1. Hiérarchie des produits

La classe `Produit` est une classe abstraite qui définit le comportement commun des produits.

Elle impose deux éléments :

- La propriété abstraite `poids_kg`.
- La méthode `delai_livraison_jours()`.

Trois classes concrètes héritent de `Produit` :

- `ProduitEnStock` : représente un produit disponible en stock. Il gère la quantité disponible, la réservation et la libération du stock.
- `ProduitSurMesure` : représente un produit fabriqué à la demande. Son délai de livraison comprend le délai de fabrication et le délai d'expédition.
- `ProduitNumerique` : représente un produit numérique, sans poids et sans délai d'expédition.

Cette hiérarchie utilise l'héritage et le polymorphisme.

## 2. Hiérarchie des moyens de paiement

La classe abstraite `MoyenPaiement` définit le contrat commun des moyens de paiement avec la méthode `payer()`.

Les classes concrètes sont :

- `PaiementCarte` : paiement par carte bancaire.
- `PaiementVirement` : paiement par virement bancaire.
- `PaiementLivraison` : paiement à la livraison.
- `PaiementMobile` : paiement par téléphone mobile.

Chaque classe implémente son propre comportement de paiement et retourne un objet `RecuPaiement`.

Le protocole `PasserelleBancaire` définit le contrat d'une passerelle bancaire. `PasserelleSimulee` en fournit une implémentation de test.

## 3. Stratégie de remise

Le protocole `PolitiqueRemise` définit la méthode `appliquer(montant)`.

Trois stratégies sont disponibles :

- `SansRemise` : aucun rabais.
- `RemiseRamadan` : réduction de 15 %.
- `RemisePro` : réduction de 10 %.

La classe `Commande` utilise une politique de remise sans dépendre directement de son implémentation concrète.

Ce choix applique le pattern Strategy et facilite l'ajout de nouvelles politiques.

## 4. Choix de conception

Les principaux concepts de programmation orientée objet utilisés dans TP3 sont :

- **Abstraction** : définition de contrats communs avec les classes abstraites.
- **Héritage** : spécialisation de la classe `Produit`.
- **Polymorphisme** : utilisation de différents produits et moyens de paiement à travers des types communs.
- **Interfaces et protocoles** : définition de contrats indépendants des implémentations.
- **Strategy** : séparation des règles de remise de la logique de commande.

Ces choix rendent le code plus modulaire, extensible et facile à tester.