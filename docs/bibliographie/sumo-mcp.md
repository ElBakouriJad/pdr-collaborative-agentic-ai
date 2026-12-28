# SUMO-MCP : piloter SUMO par le langage

## Référence

- Titre : *SUMO-MCP: Leveraging the Model Context Protocol for Autonomous Traffic Simulation and Optimization*
- Auteurs : Chenglong Ye, Gang Xiong, Junyou Shang, Xingyuan Dai, Xiaoyan Gong, Yisheng Lv (Académie chinoise des sciences)
- Année : 2025
- Lien : [arXiv:2506.03548](https://arxiv.org/abs/2506.03548), version 1
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : à compléter

## Résumé en quelques lignes

Les auteurs transforment les commandes du simulateur de trafic SUMO en outils appelables par un LLM. L'utilisateur écrit une demande ; l'agent télécharge le réseau routier, crée le trafic, lance les simulations et compare quatre réglages de feux. Les outils sont rangés par modules, chargés seulement si besoin.

Moyennes sur cinq zones urbaines chinoises, pour la tâche « convertir le réseau et générer la simulation » (tableau IV) :

| Accès à SUMO | Temps | Appels |
|---|---|---|
| Outils dédiés | 74 s | 5,0 |
| Ligne de commande | 106 s | 12,6 |

Charger tous les outils d'avance allonge aussi le temps dans les cinq cas (tableau III). L'agent oublie alors parfois des outils et revient à la ligne de commande (section IV-C).

## Ce que j'en retiens pour le sujet

- C'est le travail le plus proche de Maire de Lille : même simulateur, même principe.
- Notre projet s'en distingue par la question : non pas « l'agent sait-il lancer SUMO ? », mais « peut-on croire ce qu'il en raconte ? ».
- Peu d'outils visibles à la fois : une règle simple à reprendre.

## Limites, points critiques

- Aucun taux de réussite n'est publié. Moins d'appels et moins de temps ne prouvent pas que le résultat est juste.
- Le LLM utilisé n'est pas nommé dans l'article, et aucune répétition ni variance n'est indiquée : l'essai est difficile à reproduire.
- L'effet du protocole MCP n'est pas séparé de celui du regroupement des commandes.
- La fidélité du rapport final aux chiffres de la simulation n'est pas évaluée.
- Le code était annoncé pour plus tard. Le dépôt n'était pas accessible publiquement à l'adresse indiquée le 28 décembre 2026.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour la conception des outils ; question 4 (évaluer) pour ce qui manque dans l'évaluation.
