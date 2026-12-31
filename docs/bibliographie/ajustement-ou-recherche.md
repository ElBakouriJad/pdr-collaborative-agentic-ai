# Ajustement ou recherche : comment ajouter des connaissances ?

## Référence

- Titre : *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*
- Auteurs : Oded Ovadia, Menachem Brief, Moshik Mishaeli, Oren Elisha
- Année : 2024 (EMNLP 2024)
- Lien : [arXiv:2312.05934](https://arxiv.org/abs/2312.05934), version 3 ; [ACL Anthology](https://aclanthology.org/2024.emnlp-main.15)
- Type : article de conférence, évalué par les pairs ; auteurs de Microsoft
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs comparent deux façons d'apporter des connaissances à trois modèles de 7 milliards de paramètres : le RAG, et un ajustement qui fait relire les textes au modèle.

Questions à choix multiples sur des faits postérieurs à l'entraînement (tableau 2), en proportion de bonnes réponses :

| Modèle | Sans aide | RAG | Ajustement | Ajustement avec dix reformulations | Les deux (reformulations et RAG) |
|---|---|---|---|---|---|
| Mistral 7B | 0,481 | 0,875 | 0,504 | 0,588 | 0,830 |
| Llama2 7B | 0,353 | 0,585 | 0,219 | 0,392 | 0,520 |
| Orca2 7B | 0,456 | 0,876 | 0,511 | 0,566 | 0,826 |

## Ce que j'en retiens pour le sujet

- Pour des faits nouveaux, fournir le texte l'emporte nettement.
- Un entraînement mal réglé peut faire baisser un modèle (Llama2 : 0,353 à 0,219).
- Combiner les deux ne fait pas mieux que le RAG seul sur ce test.

## Limites, points critiques

- L'ajustement se fait sur du texte brut, sans exemples de questions et réponses. La conclusion ne vaut pas pour tous les ajustements.
- Pour les faits récents, GPT-4 a écrit les 910 questions à partir des textes Wikipédia qui servent aussi de documentation. Chaque question a donc son passage : les auteurs reconnaissent que cela favorise le RAG (section 5).
- Le bon nombre de passages à fournir varie sans règle claire (section 5).
- Questions à choix multiples : aucune action, aucun outil.
- Sources limitées à Wikipédia. Lecture par extraits : sections 3 à 6 et 8, tableaux 1 et 2.

## Lien avec les questions de recherche

Question 3 (spécialiser) : comparaison directe des deux voies, pour des faits.
