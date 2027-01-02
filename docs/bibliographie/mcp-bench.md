# MCP-Bench : des tâches avec de vrais outils

## Référence

- Titre : *MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers*
- Auteurs : Zhenting Wang, Qi Chang, Hemani Patel, Shashank Biju, Cheng-En Wu, Quan Liu, Aolin Ding, Alireza Rezazadeh, Ankit Shah, Yujia Bao, Eugene Siow
- Année : 2025
- Lien : [arXiv:2508.20453](https://arxiv.org/abs/2508.20453), version 1
- Type : prépublication ; auteurs en partie chez Accenture
- Responsable : Jad

## Résumé en quelques lignes

Le benchmark relie 20 modèles à 28 serveurs MCP réels, soit 250 outils, pour 104 tâches utilisant un, deux ou trois serveurs. Un programme vérifie le nom des outils, le format des appels et leur exécution (section 5.1). Un LLM note ensuite la réussite, l'usage des outils et la planification (section 5.2).

| Modèle (tableau 3) | Format des appels respecté | Note globale |
|---|---|---|
| GPT-5 | 99,3 % | 0,749 |
| Llama 3.1 8B | 89,4 % | 0,428 |

## Ce que j'en retiens pour le sujet

- Les modèles savent presque tous appeler un outil. La différence se fait sur la planification.
- Séparer ce qu'un programme peut vérifier de ce qui demande un jugement est une bonne méthode.

## Limites, points critiques

- Les tâches sont créées par o4-mini, qui sert aussi de juge par défaut.
- La note du juge est moyennée sur cinq passages, mais l'article ne dit pas que l'agent rejoue la même tâche : la régularité n'est pas mesurée.
- Lecture par extraits : sections 1, 4 à 7, tableaux 3 et 7.

## Lien avec les questions de recherche

Question 4 (évaluer) : ce que mesure un benchmark général.
