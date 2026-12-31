# Un LLM peut-il noter un autre LLM ?

## Référence

- Titre : *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*
- Auteurs : Lianmin Zheng, Wei-Lin Chiang, Ying Sheng et al.
- Année : 2023 (NeurIPS 2023, volet *Datasets and Benchmarks*)
- Lien : [arXiv:2306.05685](https://arxiv.org/abs/2306.05685), version 4
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs demandent à un LLM de comparer deux réponses, puis confrontent son avis à celui d'humains. Sur le premier tour et hors égalités, GPT-4 est d'accord avec les humains dans 85 % des cas, contre 81 % entre humains (tableau 5).

Mais le juge se trompe quand il faut calculer. Sur 20 comparaisons de réponses mathématiques (tableau 4) :

| Consigne donnée au juge | Erreurs |
|---|---|
| Consigne simple | 14 sur 20 |
| Raisonner d'abord | 6 sur 20 |
| Avec une solution de référence | 3 sur 20 |

L'ordre des réponses l'influence aussi : GPT-4 garde le même avis après inversion dans 65 % des cas seulement (tableau 2).

## Ce que j'en retiens pour le sujet

- Un LLM juge bien la clarté, mal les nombres.
- Une réponse de référence réduit beaucoup ses erreurs.

## Limites, points critiques

- Modèles de 2023 : les juges récents sont sans doute meilleurs.
- Le test de calcul ne porte que sur 20 cas.
- Être d'accord avec des humains sur une préférence ne prouve pas qu'une réponse est exacte.
- Lecture par extraits : sections 2.2, 3.3, 3.4 et 4, tableaux 2 à 5.

## Lien avec les questions de recherche

Question 4 (évaluer) : quand utiliser un LLM comme juge.
