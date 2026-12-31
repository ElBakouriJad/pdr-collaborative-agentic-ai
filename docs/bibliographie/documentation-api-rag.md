# Documentation d'API fournie par RAG

## Référence

- Titre : *When LLMs Meet API Documentation: Can Retrieval Augmentation Aid Code Generation Just as It Helps Developers?*
- Auteurs : Jingyi Chen, Songqiang Chen, Jialun Cao, Jiasi Shen, Shing-Chi Cheung (Hong Kong University of Science and Technology)
- Année : 2025
- Lien : [arXiv:2503.15231](https://arxiv.org/abs/2503.15231), version 1
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Des LLM complètent du code qui utilise des bibliothèques Python peu connues (1 017 API). On leur fournit ou non la documentation, puis on exécute le code. Avec les cinq pages trouvées par un moteur simple (BM25), la réussite augmente de 83 à 220 % en valeur relative (section 4.1.2).

Test où l'exemple de la page diffère de l'exercice : 133 API de la bibliothèque Ivy, bonne page fournie (tableau 4).

| Modèle | Sans documentation | Documentation complète | Sans les exemples |
|---|---|---|---|
| Qwen 32B | 0,5564 | 0,8346 | 0,8421 |
| GPT-4o-mini | 0,4361 | 0,7895 | 0,8271 |
| DeepSeek-Coder | 0,4060 | 0,6917 | 0,7970 |
| Qwen 7B | 0,4436 | 0,6617 | 0,7820 |
| *Moyenne des quatre (notre calcul)* | *0,461* | *0,744* | *0,812* |
| R1-Qwen 32B (modèle de raisonnement) | 0,5789 | 0,8496 | 0,8346 |

## Ce que j'en retiens pour le sujet

- La documentation aide beaucoup quand la bibliothèque est peu connue : sans elle, 18 à 41 % de réussite, contre 56 % pour Pandas, très répandue (section 4.4.3).
- Un exemple qui ne correspond pas à la demande est souvent recopié à tort.
- Quand la demande est écrite en langage courant, la bonne page n'est trouvée que dans 31 % des cas (tableau 5, bibliothèque Polars).

## Limites, points critiques

- **La réponse est dans le document.** Pour les quatre premières questions de recherche, l'exercice est tiré de l'exemple présent dans la page fournie (section 3.2.4). Les auteurs l'assument : ils cherchent la limite haute. Leur conclusion « les exemples comptent le plus » vient donc en partie du protocole.
- Le test avec un exemple différent ne porte que sur une bibliothèque.
- Un seul appel est à compléter, sans correction après erreur : ce n'est pas un agent.
- Aucune comparaison avec un ajustement du modèle.
- Lecture : sections 1 à 3.2, 4.4.3 et 4.5.3, tableaux 4 et 5 ; le reste par extraits.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour le contenu de la documentation ; question 4 (évaluer) pour le risque de tester la copie.
