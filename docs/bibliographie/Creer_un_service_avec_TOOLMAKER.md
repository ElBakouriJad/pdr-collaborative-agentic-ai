## Référence

- Titre : LLM Agents Making Agent Tools
- Auteurs : Georg Wölflein, Dyke Ferber, Daniel Truhn, Ognjen Arandjelovic et Jakob N. Kather
- Année : 2025
- Lien : https://aclanthology.org/2025.acl-long.1266.pdf
- Type : article
- Lu par : Antonin F

## Résumé en quelques lignes

Présentation de TOOLMAKER, un outil qui permet de créer automatiquement un outil exécutable à partir d'une documentation/dépot github pour qu'un LLM puisse l'appler et l'utiliser. On peut ainsi utiliser TOOLMAKER pour utiliser des théories/algorithmes qui n'ont pas d'implémentation directement dans un LLM sans avoir à l'implémenter "à la main". TOOLMAKER génère un conteneur Docker puis utilise une boucle de correction pour implémenter l'algorithme dans une image qui pourra par la suite être utilisée par un LLM. TOOLMAKER est donc capable de réaliser des interactions OS directement pour créer l'image.

## Ce que j'en retiens pour le sujet

Une difficulté que nous allons rencontrer est l'ingénérie humaine pour exposer un logiciel existant. En encapsulant un dépôt logiciel dans un environnement isolé comme Docker, un agent peut automatiser la création de ses propres interfaces logicielles.

## Limites, points critiques

Utiliser TOOLMAKER, implique de laisser beaucoup de liberté à l'agent. IL génère et exécute du code de lui même. L'agent peut supprimer du code intéressant et injecter du code non désirable. L'agent peut être victime d'attaques de supply chain (injection de code malvéillant).
Les benchmarks pour évaluer la qualité du TOOLMAKER sont souvent déterministes. Il faut conserver des logs, cependant ces logs peuvent saturer le contexte du LLM.
La maintenance est difficile car l'agent créer ses propres outils.

## Lien avec les questions de recherche

On se demande si un LLM est capable d'appeler une fonction.
TOOLMAKER permet l'automatisation de la création de l'interface. L'outil créer du code brut pour créer des API typées (lien avec ToolACE). Ces APIs pourront être utilisées par le LLM.
