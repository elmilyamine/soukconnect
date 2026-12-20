# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.

Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Auteur

| Nom                   | Compte GitHub | Type de travail    |
| --------------------- | ------------- | ------------------ |
| Mohamed Amine El Mily | @elmilyamine  | Travail individuel |

## Encadrement

Projet réalisé individuellement sous l'encadrement du professeur dans le cadre du module M114.

## Installer le projet

```bash
git clone https://github.com/elmilyamine/soukconnect.git
cd soukconnect
python -m venv .venv
```

Activation de l'environnement :

```cmd
.venv\Scripts\activate.bat
```

Installation des dépendances :

```bash
python -m pip install -r requirements.txt
```

## Lancer les tests

```bash
python -m pytest
```

## Vérifier la qualité du code

```bash
ruff check .
ruff format --check .
```

## Structure du dépôt

```text
soukconnect/
├── soukconnect/   Code de l'application (paquet Python)
├── tests/         Tests automatisés (pytest)
├── web/           Pages web (ateliers A1 à A3, interface du TP8)
├── docs/          Conception et documentation
├── mesures/       Scripts de mesure de performance (TP4, TP5)
├── IA.md          Journal d'utilisation de l'IA
├── README.md      Présentation du projet
├── requirements.txt
└── pyproject.toml
```

## Avancement

- [x] TP1 · Environnement et Git
- [x] TP2 · Modèle objet
- [x] TP3 · Héritage et interfaces
- [x] TP4 · Structures linéaires
- [ ] TP5 · Arbres et complexité
- [ ] TP6 · Tests et qualité
- [ ] TP7 · Gestion des branches et Pull Requests
- [ ] TP8 · API web et volet IA
