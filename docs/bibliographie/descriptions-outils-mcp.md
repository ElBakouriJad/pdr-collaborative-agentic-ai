# Descriptions d'outils MCP : qualité et effet sur l'agent

## Référence

- Titre : *Model Context Protocol (MCP) Tool Descriptions Are Smelly! Towards Improving AI Agent Efficiency with Augmented MCP Tool Descriptions*
- Auteurs : Mohammed Mehedi Hasan, Hao Li, Gopi Krishnan Rajbahadur, Bram Adams, Ahmed E. Hassan (Queen's University)
- Année : 2026
- Lien : [arXiv:2602.14878](https://arxiv.org/abs/2602.14878), version 3 du 31 mai 2026
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Une description d'outil est le texte que lit le LLM pour choisir et appeler cet outil. Les auteurs la découpent en six composantes : but, consignes d'usage, limites, explication des paramètres, exemples, longueur et complétude. Sur 856 outils de 103 serveurs, 97,1 % ont au moins un défaut et 56 % n'expliquent pas clairement leur but.

Ils font ensuite compléter les descriptions par un LLM et mesurent l'effet sur le benchmark MCP-Universe (quatre modèles, six domaines, tableau 7) : 13 cas sur 24 progressent, 4 reculent, les autres sont inchangés ou n'ont pas pu être exécutés. Le nombre d'étapes augmente de 67,46 % (médiane).

Extrait du tableau 10, taux de réussite selon les composantes gardées :

| Composantes | Finance (GPT-4.1) | Navigation (GPT-4.1) | Dépôts de code (Qwen3-Coder) |
|---|---|---|---|
| Toutes | 57,5 % | 31,0 % | 18,2 % |
| Toutes sauf exemples | 55,0 % | 26,7 % | 21,21 % |
| But et consignes | 67,5 % | 20,0 % | 18,2 % |
| But et paramètres | 40,0 % | 20,0 % | 6,06 % |

## Ce que j'en retiens pour le sujet

- Il n'y a pas de recette unique : la meilleure description dépend du modèle et du domaine.
- Des consignes d'usage précises aident ; une phrase vague ou contradictoire peut nuire (section 5.3).
- Une description plus riche coûte plus d'étapes.

## Limites, points critiques

- **Le gain médian annoncé (5,85 points) n'est pas retrouvé.** À partir du tableau 7, nous calculons une médiane de 2,57 points et une moyenne de 6,56 points sur les 23 couples mesurés. Les auteurs ont peut-être agrégé autrement ; nous n'avons pas trouvé l'explication dans les passages lus.
- Les plus forts gains viennent surtout de la finance : 15 à 32,5 points selon le modèle.
- Pour trois modèles sur quatre, les scores de départ sont repris d'une autre étude, sans être rejoués (section 8.3).
- Peu de tâches par domaine : en conception 3D, un écart de 5 points correspond à environ une tâche sur 19 (notre déduction d'après les pourcentages).
- Le schéma des paramètres est déjà transmis au modèle par MCP, ce qui peut expliquer le faible apport de leur explication.
- Sections lues : introduction, 2, 5.3 et 8 ; 3 et 5.2 en partie. La construction de la grille de notation n'a pas été étudiée en détail.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour la rédaction des outils. Le protocole MCP lui-même relève de la partie « Connecter ».
