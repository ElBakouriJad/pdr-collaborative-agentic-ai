# τ-bench : un agent réussit-il à chaque fois ?

## Référence

- Titre : *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*
- Auteurs : Shunyu Yao, Noah Shinn, Pedram Razavi, Karthik Narasimhan (Sierra)
- Année : 2024 (prépublication), ICLR 2025
- Lien : [arXiv:2406.12045](https://arxiv.org/abs/2406.12045)
- Type : article de conférence, évalué par les pairs ; auteurs d'une entreprise qui vend des agents
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Un agent de service client dialogue avec un utilisateur joué par un autre LLM et modifie une base de données (115 tâches de vente, 50 de compagnie aérienne). Une tâche est réussie si deux conditions sont réunies (section 3) : la base finale est celle attendue, et les informations demandées figurent dans les messages de l'agent.

La mesure **pass^k** estime la probabilité de réussir une tâche *k* fois de suite. GPT-4o réussit 61,2 % des tâches de vente sur un essai (tableau 2), mais moins de 25 % huit fois de suite (section 5.1).

Sur 36 échecs de GPT-4o examinés à la main (section 5.2), environ 55 % viennent d'un mauvais paramètre ou d'une mauvaise information donnée, 25 % d'une mauvaise décision, 19 % d'une demande traitée en partie.

## Ce que j'en retiens pour le sujet

- Juger le résultat final, pas le chemin suivi.
- Répéter chaque question : un seul essai flatte l'agent.

## Limites, points critiques

- Les auteurs précisent que leur critère est nécessaire, pas suffisant : un agent peut oublier de demander une confirmation et être compté juste.
- L'information est cherchée comme un simple morceau de texte. Le bon nombre placé dans une phrase fausse passerait (notre remarque).
- L'utilisateur simulé fait aussi des erreurs. Rabanser et al. ([fiche](fiabilite-agents.md)) n'ont gardé que 26 des 50 tâches aériennes, à cause d'erreurs de correction.
- Coût non négligeable : environ 0,38 dollar par tâche pour l'agent et 0,23 dollar pour l'utilisateur simulé.
- Lecture par extraits : sections 3 à 6, tableaux 1 et 2.

## Lien avec les questions de recherche

Question 4 (évaluer) : réussite et régularité.
