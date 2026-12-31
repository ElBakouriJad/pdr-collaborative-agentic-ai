# PDR 2026-2027 : Collaborative Agentic AI, sous-projet 2

Projet de Découverte de la Recherche (PDR), IMT Nord Europe, parcours RAISE.

## Sujet

Sujet « Collaborative Agentic AI », **sous-projet n°2 : créer un agent IA autour d'une solution spécifique**.
Comment encapsuler un logiciel, une librairie, une commande ou une web-app pour qu'elle puisse être interfacée avec des LLM, ou interagir en texte directement avec des utilisateurs ou avec d'autres agents via des protocoles dédiés ?

Le projet se déroule en deux phases :

1. **Étude bibliographique (semestre 1)** : état de l'art théorique, outils et implémentations existants, proposition d'action et planning.
2. **Expérimentation (semestre 2)** : preuve de concept sur une des solutions identifiées comme intéressantes, rapport et soutenance.

## Notre projet : un agent qui simule le trafic

Nom de travail : **« Maire de Lille »**, car l'utilisateur joue le rôle d'un maire qui teste une décision avant de la prendre. C'est un projet étudiant, sans lien avec la mairie.

C'est un agent à qui l'on demande, par exemple, « et si on fermait cette rue aux voitures ? ». Il lance une simulation avec **SUMO**, un simulateur de trafic libre, compare la situation avant et après, puis explique le résultat. L'agent sera développé au semestre 2.

## Par où commencer

| Partie | Question | Responsable | À lire | État |
|---|---|---|---|---|
| **Connecter** | Comment relier un service à un LLM ? | Antonin Ferreaux | [Fiche MCP](docs/bibliographie/MCP.md) | Fiches en cours, analyse à venir |
| **Spécialiser** | Comment rendre un LLM compétent sur un service précis ? | Jad El Bakouri | [Spécialiser un agent](docs/motivation/elements-de-reponse/specialiser.md) | Synthèse critique à venir |
| **Évaluer** | Comment prouver que l'agent est compétent et fidèle ? | Jad El Bakouri | [Évaluer un agent](docs/motivation/elements-de-reponse/evaluer.md) | Benchmarks à venir |
| **Communiquer** | Comment l'agent échange-t-il avec des utilisateurs ou d'autres agents ? | Lamia Mahmoudi | [A2A](docs/bibliographie/a2a.md), [sécurité d'A2A](docs/bibliographie/a2a-securite.md) | Fiches en cours, analyse à venir |

Les autres pages : [questions de recherche](docs/motivation/questions-de-recherche.md), [bibliographie complète](docs/bibliographie/index.md), [premiers essais de code](src/README.md), [proposition d'action](docs/proposition-action.md) et [planning](docs/planning.md) (ces deux dernières restent à compléter).

**Page d'analyse** : compare plusieurs sources pour répondre à une question. **Fiche de lecture** : résume et critique une source.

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
├── src/               # premiers essais, puis code du semestre 2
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
