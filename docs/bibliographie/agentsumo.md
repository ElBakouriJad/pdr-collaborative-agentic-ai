# AgentSUMO : un agent qui demande avant de simuler

## Référence

- Titre : *AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models*
- Auteurs : Minwoo Jeong, Jeeyun Chang, Yoonjin Yoon (KAIST)
- Année : 2025
- Lien : [arXiv:2511.06804](https://arxiv.org/abs/2511.06804), version 1
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : à compléter

## Résumé en quelques lignes

Un agent fondé sur Claude Sonnet 4.5 transforme une demande en simulation SUMO. Il suit trois règles inscrites dans sa consigne (section 3.2.1) : estimer la complexité de la demande, vérifier qu'aucun paramètre ne manque, puis résumer son plan et attendre l'accord de l'utilisateur. Une demande simple et complète peut partir directement, avec ses hypothèses écrites.

Un des scénarios est proche du nôtre : une voie fermée sur 500 m à Séoul, à Gangnam (tableau 2).

| Indicateur | Avant | Après |
|---|---|---|
| Durée des trajets | 441,66 s | 485,00 s |
| Temps perdu | 325,79 s | 368,76 s |
| Densité | 7,48 véhicules/km | 7,68 véhicules/km |

## Ce que j'en retiens pour le sujet

- Demander une précision évite de simuler la mauvaise rue : une idée à reprendre.
- Leurs indicateurs (durée, temps perdu, densité) peuvent guider le choix des nôtres.

## Limites, points critiques

- Aucun taux de réussite de l'agent, aucune répétition indiquée, aucun tirage aléatoire précisé.
- L'effet des questions et de la confirmation n'est pas mesuré.
- Les explications de l'agent ne sont pas comparées aux chiffres du simulateur.
- La voie est fermée, pas la rue entière : les écarts ne sont pas comparables à notre cas.
- Lecture par extraits : sections 3.2.1, 4.1 à 4.4 et 5, tableau 2.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour la conduite du dialogue avant l'action ; question 4 (évaluer) pour ce qui n'est pas mesuré.
