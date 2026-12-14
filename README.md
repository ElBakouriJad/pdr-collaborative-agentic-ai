# PDR 2026-2027 : Collaborative Agentic AI, sous-projet 2

Projet de Découverte de la Recherche (PDR), IMT Nord Europe, parcours RAISE.

## Sujet

Sujet « Collaborative Agentic AI », **sous-projet n°2 : créer un agent IA autour d'une solution spécifique**.
Comment encapsuler un logiciel, une librairie, une commande ou une web-app pour qu'elle puisse être interfacée avec des LLM, ou interagir en texte directement avec des utilisateurs ou avec d'autres agents via des protocoles dédiés ?

Le projet se déroule en deux phases :

1. **Étude bibliographique (semestre 1)** : état de l'art théorique, outils et implémentations existants, proposition d'action et planning.
2. **Expérimentation (semestre 2)** : preuve de concept sur une des solutions identifiées comme intéressantes, rapport et soutenance.

## Équipe

- Lamia Mahmoudi
- Antonin Ferreaux
- Jad El Bakouri

## Encadrement

- Guillaume Lozenguez (IMT Nord Europe)

## Organisation du dépôt

```text
.
├── README.md          # ce fichier
├── mkdocs.yml         # configuration du site
├── requirements.txt   # dépendances pour construire le site
├── docs/              # contenu du site (synthèse bibliographique), en Markdown
├── src/               # code développé (semestre 2)
├── notebooks/         # expérimentations (semestre 2)
└── data/              # données (semestre 2)
```

Contenu de `docs/` :

| Fichier / dossier | Rôle |
|---|---|
| `index.md` | accueil : sujet, groupe, problématique |
| `motivation/` | questions de recherche et éléments de réponse |
| `bibliographie/` | une fiche de lecture par source |
| `proposition-action.md` | proposition d'action pour le semestre 2 |
| `planning.md` | planning prévisionnel |

## Construire le site

Python 3 est nécessaire.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows : .venv\Scripts\activate
pip install -r requirements.txt

mkdocs serve    # prévisualisation sur http://localhost:8000
mkdocs build    # génère le site statique dans site/
```

## Travailler à plusieurs

- Commits réguliers, avec un message clair (ex. : `docs: fiche de lecture MCP`).
- Chacun travaille sur sa propre branche (ex. : `jad/protocoles`) et la fusionne dans `main` par pull request.
- Chacun commite avec son propre compte GitHub, pour que la contribution de chacun soit visible.
- Pas de fichiers binaires inutiles dans l'historique ; `site/` est ignoré par git.

## Échéances

- **Vendredi 8 janvier 2027** : rendu de la synthèse bibliographique, de la proposition d'action et du planning.
- 18 janvier 2027 : retour des évaluations.

## Utilisation d'outils d'IA

Le squelette de ce dépôt a été initialisé avec l'aide de Claude (assistant IA d'Anthropic). Les textes laissés en `À compléter` ou marqués « proposition de départ » doivent être remplacés ou validés par l'équipe. Toute utilisation d'IA pour la rédaction du contenu sera précisée ici.
