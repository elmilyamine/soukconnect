# Rapport de mesures · TP5

**Projet individuel :** Mohamed Amine  
**Date :** 20/12/2026  
**Machine :** Intel Core i3-1005G1 @ 1.20 GHz, mémoire 7.79 Go, Python 3.13.14

## 1. Prédictions

*À compléter avec les prédictions personnelles réalisées avant les mesures, conformément à la consigne « IA éteinte ».*

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | À compléter | À compléter |
| Recherche dans l'arbre binaire (prix aléatoires) | À compléter | À compléter |
| Liste triée + bisect | À compléter | À compléter |
| Construction de l'arbre avec des prix déjà triés | À compléter | À compléter |

## 2. Mesures

Les mesures sont les médianes de cinq séries. Chaque série réalise 20 recherches dans des fourchettes de prix.

| n | Hauteur de l'arbre | Linéaire (ms) | Arbre (ms) | Bisect (ms) |
|---:|---:|---:|---:|---:|
| 1 000 | 21 | 0.222170 | 0.007510 | 0.001915 |
| 10 000 | 31 | 2.380985 | 0.082580 | 0.003450 |
| 100 000 | 41 | 28.441440 | 0.789670 | 0.026955 |

### Courbe des temps de recherche

![Courbe temps = f(n)](courbe_tp5.png)

### Construction d'un arbre avec des prix déjà triés

| Nombre de produits (n) | Temps de construction (secondes) |
|---:|---:|
| 1 000 | 0.168825 |
| 2 000 | 0.684958 |
| 4 000 | 3.448618 |
| 8 000 | 28.265430 |

## 3. Interprétation

**1. Prédiction et mesure concordent-elles pour chaque structure ?**

Les mesures montrent que le filtre linéaire devient plus coûteux lorsque le nombre de produits augmente : son temps passe de 0.222170 ms pour 1 000 produits à 28.441440 ms pour 100 000 produits. La recherche dans l'arbre binaire passe de 0.007510 ms à 0.789670 ms, tandis que la méthode utilisant une liste triée et `bisect` passe de 0.001915 ms à 0.026955 ms. Ces résultats permettent de comparer les performances observées aux complexités théoriques.

**2. Quels écarts constatez-vous et comment les expliquez-vous ?**

Les temps mesurés ne suivent pas toujours exactement les proportions théoriques. Cela peut s'expliquer par les constantes d'exécution, le cache du processeur, la gestion de la mémoire et le coût des comparaisons entre objets `Decimal`. Les résultats dépendent également de la distribution des prix et de la forme de l'arbre. Pour les prix aléatoires, la hauteur reste relativement limitée, alors que l'insertion de prix déjà triés produit un arbre fortement déséquilibré.

**3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition ?**

Dans cette expérience, la liste triée associée à `bisect` donne les meilleurs temps de recherche. Elle constitue donc un bon choix lorsque les recherches sont fréquentes et que les modifications du catalogue sont relativement peu nombreuses, car il faut maintenir la liste triée. Un arbre binaire de recherche peut également être adapté, à condition d'être équilibré afin de conserver une hauteur proche de O(log n) et d'éviter une dégradation vers O(n). Pour un catalogue dynamique, un arbre équilibré est une solution intéressante.

## 4. Conclusion

Cette expérience montre que le choix d'une structure de données influence fortement les performances de recherche dans un catalogue. Le filtre linéaire est simple, mais devient coûteux lorsque le nombre de produits augmente. La liste triée avec `bisect` est la plus rapide dans les mesures réalisées, tandis qu'un arbre binaire nécessite un équilibrage pour conserver de bonnes performances lorsque les données sont insérées dans un ordre défavorable.