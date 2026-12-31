# ReAct : raisonner et agir en alternance

## Référence

- Titre : *ReAct: Synergizing Reasoning and Acting in Language Models*
- Auteurs : Shunyu Yao, Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, Karthik Narasimhan, Yuan Cao (Princeton et Google Research)
- Année : 2022 (prépublication), ICLR 2023
- Lien : [arXiv:2210.03629](https://arxiv.org/abs/2210.03629), version 3
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Le modèle écrit une pensée, choisit une action, lit ce que l'environnement répond, puis recommence. Les auteurs comparent cette boucle à deux versions réduites : agir sans raisonner (*Act*) et raisonner sans agir (*CoT*, chaîne de pensée). Modèle : PaLM-540B, guidé par quelques exemples, sans réentraînement.

| Test | CoT | Act | ReAct |
|---|---|---|---|
| HotpotQA, questions sur Wikipédia (tableau 1) | 29,4 | 25,7 | 27,4 |
| Fever, vérification de faits (tableau 1) | 56,3 | 58,9 | 60,9 |
| ALFWorld, maison simulée (tableau 3), meilleur de six essais | - | 45 | 71 |
| ALFWorld, moyenne des six essais | - | non donnée | 57 |
| WebShop, achats en ligne (tableau 4) | - | 30,1 | 40,0 |

Causes d'échec sur HotpotQA, en part des échecs examinés (tableau 2) :

| Cause | ReAct | CoT |
|---|---|---|
| Fait inventé | 0 % | 56 % |
| Erreur de raisonnement, boucles comprises | 47 % | 16 % |
| Recherche sans résultat utile | 23 % | - |

## Ce que j'en retiens pour le sujet

- Observer le résultat ancre la réponse dans des faits, mais ne garantit pas un bon raisonnement.
- La boucle aide surtout quand il faut plusieurs actions.
- Une limite d'étapes est nécessaire : l'agent peut se répéter.

## Limites, points critiques

- Le chiffre de 71 % est le meilleur de six essais ; la moyenne est de 57 %.
- Modèle de 2022. Les modèles récents sont entraînés à appeler des outils : l'écart peut être différent.
- L'analyse des échecs porte sur un petit échantillon étudié à la main (200 exemples au total, d'après les auteurs).
- Lecture par extraits : sections 3.3, 4 et 6, tableaux 1 à 4.

## Lien avec les questions de recherche

Question 3 (spécialiser) : forme de la boucle de l'agent.
