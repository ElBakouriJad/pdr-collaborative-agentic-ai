# MCP-Atlas : noter une réponse affirmation par affirmation

## Référence

- Titre : *MCP-Atlas: A Large-Scale Benchmark for Tool-Use Competency with Real MCP Servers*
- Auteurs : Chaithanya Bandi, Razvan-Gabriel Dumitru, Ben Hertzberg et 20 autres auteurs (Scale AI)
- Année : 2026
- Lien : [arXiv:2602.00933](https://arxiv.org/abs/2602.00933), version 3
- Type : prépublication ; auteurs d'une entreprise qui vend des services d'évaluation et de données
- Responsable : Jad

## Résumé en quelques lignes

Des experts humains ont écrit et vérifié 1 000 tâches, sur 36 serveurs MCP réels et 220 outils. Chaque réponse attendue est découpée en affirmations, 4,7 en moyenne. Un LLM juge donne 1, 0,5 ou 0 à chacune, et la tâche est réussie si la moyenne atteint 0,75 (section 3.2).

Le meilleur modèle réussit 82,2 % des tâches. Sur environ 6 900 échecs analysés, 63,3 % viennent du raisonnement et 36,7 % de l'usage des outils (section 4.2).

## Ce que j'en retiens pour le sujet

- Découper la réponse en affirmations permet de savoir ce qui est faux, et pas seulement si c'est faux.
- Bien appeler les outils ne garantit pas une bonne réponse.

## Limites, points critiques

- Avec un seuil à 0,75, une réponse est acceptée même si une affirmation sur quatre manque.
- La note change de 2 à 5 points selon le juge (annexe A).
- Les services utilisés évoluent avec le temps, ce qui gêne la reproduction des résultats (annexe A).
- Lecture par extraits : sections 3 et 4, annexes A, C et D.

## Lien avec les questions de recherche

Question 4 (évaluer) : une méthode de notation à adapter.
