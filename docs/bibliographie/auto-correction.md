# Un LLM peut-il se corriger tout seul ?

## Référence

- Titre : *Large Language Models Cannot Self-Correct Reasoning Yet*
- Auteurs : Jie Huang, Xinyun Chen, Swaroop Mishra, Huaixiu Steven Zheng, Adams Wei Yu, Xinying Song, Denny Zhou (Google DeepMind et University of Illinois)
- Année : 2023 (prépublication), ICLR 2024
- Lien : [arXiv:2310.01798](https://arxiv.org/abs/2310.01798), version 2
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs demandent à un modèle de relire sa réponse, puis de répondre à nouveau, sans lui donner d'information nouvelle. Ils comparent avec un cas idéal, où la bonne réponse sert à savoir quand arrêter la correction (« oracle »).

Pourcentage de bonnes réponses (tableaux 2 à 4) :

| Modèle et test | Réponse directe | Une relecture | Deux relectures | Avec oracle |
|---|---|---|---|---|
| GPT-4, GSM8K (calcul) | 95,5 | 91,5 | 89,0 | 97,5 |
| GPT-4, HotpotQA | 49,0 | 49,0 | 43,0 | 59,0 |
| GPT-3.5, GSM8K | 75,9 | 75,1 | 74,7 | 84,3 |
| GPT-4-Turbo, GSM8K | 91,5 | 88,0 | 90,0 | - |

## Ce que j'en retiens pour le sujet

- Relire sans information nouvelle n'améliore pas le raisonnement et peut le dégrader.
- Les auteurs conseillent d'utiliser un retour extérieur fiable quand il existe (section 6). Pour nous, c'est le simulateur.

## Limites, points critiques

- Modèles de 2023. Les modèles de raisonnement récents ne sont pas testés.
- Tests de raisonnement seulement : les auteurs précisent que la relecture peut servir pour le style ou la sécurité (section 7).
- 200 questions de calcul pour GPT-4, 100 pour HotpotQA.
- Le cas « oracle » est irréaliste : il faut déjà connaître la réponse.
- Aucun outil n'est utilisé. Appliquer ce résultat à un agent est une extrapolation.
- Lecture par extraits : sections 3, 6 et 7, tableaux 2 à 4.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour la boucle ; question 4 (évaluer) pour l'intérêt d'un contrôle extérieur.
