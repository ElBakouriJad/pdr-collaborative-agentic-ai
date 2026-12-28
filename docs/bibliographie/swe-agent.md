# SWE-agent : une interface pensée pour l'agent

## Référence

- Titre : *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*
- Auteurs : John Yang, Carlos E. Jimenez, Alexander Wettig, Kilian Lieret, Shunyu Yao, Karthik Narasimhan, Ofir Press (Princeton)
- Année : 2024 (NeurIPS 2024)
- Lien : [arXiv:2405.15793](https://arxiv.org/abs/2405.15793), version 3
- Type : article de conférence, évalué par les pairs
- Lu par : à compléter

## Résumé en quelques lignes

Les auteurs traitent le LLM comme un nouveau type d'utilisateur, qui a besoin de sa propre interface. Leur agent corrige des bogues dans des projets Python réels. Le modèle reste fixe ; seule l'interface change. Ils en tirent quatre principes (section 2) : des actions simples, des actions regroupées, des réponses informatives mais courtes, des garde-fous contre les erreurs.

Résultats sur 300 tâches avec GPT-4 Turbo (tableaux 1 et 3) :

| Configuration | Tâches résolues |
|---|---|
| Interface complète | 18,0 % |
| Terminal Linux seul, avec démonstration | 11,0 % |
| Terminal Linux seul, sans démonstration | 7,33 % |
| Sans commande d'édition dédiée | 10,3 % |
| Sans vérification de la syntaxe | 15,0 % |
| Recherche résultat par résultat | 12,0 % |
| Sans outil de recherche | 15,7 % |
| Affichage de 30 lignes / du fichier entier | 14,3 % / 12,7 % |
| Sans démonstration | 16,3 % |

Après un seul échec d'édition, la chance de finir par réussir une édition passe de 90,5 % à 57,2 % (section 5.2).

## Ce que j'en retiens pour le sujet

- Changer l'interface suffit à changer nettement les résultats, sans réentraîner.
- Un outil mal conçu peut être pire que pas d'outil.
- Bloquer l'erreur dès qu'elle arrive évite qu'elle s'accumule.

## Limites, points critiques

- L'interface a été réglée à la main sur des exemples du même benchmark (partie développement, distincte du test) : une partie du gain peut être propre à cette tâche.
- Les écarts les plus faibles portent sur peu de tâches : 3 points sur 300 représentent 9 tâches.
- Modèles de 2024. Rien ne garantit les mêmes écarts avec un modèle récent.
- L'effet du prompt système seul n'est pas mesuré.
- Domaine : la programmation, pas la simulation.

## Lien avec les questions de recherche

Question 3 (spécialiser) : voie sans réentraînement, par l'interface.
