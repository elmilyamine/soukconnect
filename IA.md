# Journal IA

**Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.**

Une entrée par usage en zone orange (et par usage notable en zone verte).

---

## TP1 — Environnement et Git

### 1. Comprendre pytest et Ruff

- **Date :** 2026-12-14
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Explique-moi comment utiliser pytest et Ruff sous Windows CMD pour vérifier mon projet Python.
- **Gardé :** Les explications et les commandes proposées.
- **Modifié ou rejeté :** Adaptation des commandes à Windows CMD.
- **Vérifié par :** Tests pytest : 4 passed ; vérification du formatage avec Ruff.

### 2. Rédaction de la documentation

- **Date :** 2026-12-14
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Aide-moi à rédiger le README et le journal IA de mon projet SoukConnect en respectant les consignes de l'enseignant et le travail individuel.
- **Gardé :** La structure et les propositions de rédaction.
- **Modifié ou rejeté :** Adaptation au travail individuel.
- **Vérifié par :** Vérification personnelle du contenu.

---

## TP2 — Modèle objet

### 1. Traduction du diagramme UML en Python

- **Date :** 2026-12-17
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Aide-moi à traduire le diagramme de classes UML de SoukConnect en classes Python. Explique les responsabilités, les attributs, les méthodes et les relations entre les classes.
- **Gardé :** Les explications et la structure des classes métier.
- **Modifié ou rejeté :** Adaptation du code aux exigences du sujet et aux règles métier.
- **Vérifié par :** Tests unitaires des classes Produit, Client et Cooperative.

### 2. Implémentation du panier

- **Date :** 2026-12-17
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Aide-moi à implémenter Panier et LignePanier en Python. Respecte le diagramme UML, vérifie les quantités et la disponibilité du stock, et explique le fonctionnement du code étape par étape.
- **Gardé :** La structure de Panier et LignePanier, la gestion des quantités et le calcul du sous-total.
- **Modifié ou rejeté :** Vérification et adaptation selon les tests fournis par l'enseignant.
- **Vérifié par :** Tests pytest : 10 passed.

### 3. Implémentation des commandes

- **Date :** 2026-12-17
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Aide-moi à implémenter la classe Commande en Python avec Enum pour les statuts, une table de transitions pour gérer son cycle de vie, la réservation du stock et le calcul des montants avec Decimal.
- **Gardé :** Enum des statuts, table des transitions, réservation du stock et calcul du total avec Decimal.
- **Modifié ou rejeté :** Adaptation aux règles métier et aux tests de l'enseignant.
- **Vérifié par :** Tests pytest : 12 passed.

### 4. Audit d'une conception générée par IA

- **Date :** 2026-12-17
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Modélise les produits et les paiements de SoukConnect en Python orienté objet. Propose une architecture avec les classes nécessaires, leurs responsabilités, leurs attributs et leurs relations.
- **Gardé :** L'analyse de l'encapsulation, de la validation, des transitions et des relations entre Commande et Paiement.
- **Défauts identifiés :**
  - Encapsulation incomplète des attributs montant et statut.
  - Validation insuffisante de la méthode de paiement.
  - Absence d'une table centralisée pour les transitions du paiement.
  - Protection insuffisante de l'association entre Commande et Paiement.
- **Modifié ou rejeté :** Identification des améliorations nécessaires au lieu d'accepter directement la conception générée.
- **Vérifié par :** Comparaison avec les critères d'audit demandés par l'enseignant.

### 5. Scénario de démonstration

- **Date :** 2026-12-17
- **Outil :** ChatGPT
- **Prompt utilisé :**
  > Aide-moi à créer un scénario de démonstration pour SoukConnect qui présente la publication des produits par une coopérative, l'ajout des produits au panier par un client, la création d'une commande et le paiement.
- **Gardé :** La structure proposée pour démontrer le fonctionnement des classes métier.
- **Modifié ou rejeté :** À compléter après vérification de l'exécution.
- **Vérifié par :** À compléter après l'exécution de la démonstration et des tests.

---

## Bilan personnel

L'utilisation de l'intelligence artificielle m'a aidé à comprendre et à mettre en œuvre les concepts de programmation orientée objet.

Cependant, les propositions générées ne sont pas acceptées automatiquement. Je dois les comprendre, vérifier les règles métier et exécuter les tests avant de les intégrer au projet.

Mon objectif est de produire un code fonctionnel, lisible et cohérent avec le diagramme UML et les exigences de l'enseignant.
