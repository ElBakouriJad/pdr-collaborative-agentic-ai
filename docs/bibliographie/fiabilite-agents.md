# Vers une science de la fiabilité des agents

## Référence

- Titre : *Towards a Science of AI Agent Reliability*
- Auteurs : Stephan Rabanser, Sayash Kapoor, Peter Kirgis, Kangheng Liu, Saiteja Utpala, Arvind Narayanan (Princeton)
- Année : 2026 (ICML 2026)
- Lien : [arXiv:2602.16666](https://arxiv.org/abs/2602.16666), [actes de la conférence](https://proceedings.mlr.press/v306/rabanser26a.html)
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs séparent la réussite moyenne de la fiabilité, qu'ils découpent en quatre dimensions : régularité, robustesse, prévisibilité et sécurité. Ils testent 15 modèles sur deux benchmarks, avec cinq essais par tâche.

En environ deux ans, la réussite progresse nettement, la fiabilité beaucoup moins. La régularité du résultat reste faible chez beaucoup de modèles. Elle se calcule ainsi (tableau 2) :

$$
C = \frac{1}{T} \sum_{t=1}^{T} (2\hat{p}_t - 1)^2
$$

où \(T\) est le nombre de tâches et \(\hat{p}_t\) la part d'essais réussis pour la tâche \(t\).

## Ce que j'en retiens pour le sujet

- Un agent qui échoue toujours aux mêmes questions se corrige ; un agent qui échoue au hasard, non.
- Cinq essais par question : le même choix que nous.

## Limites, points critiques

- Cette mesure vaut 1 pour une tâche toujours réussie **comme pour une tâche toujours ratée**. Elle ne doit jamais être lue seule.
- Deux benchmarks seulement, et une seule façon de construire l'agent pour chacun.
- La sécurité est jugée par un LLM.
- Les modèles sont réglés pour varier le moins possible (température zéro) : la fiabilité réelle peut être plus basse.
- Lecture par extraits : sections 3, 4 et 6, tableau 2.

## Lien avec les questions de recherche

Question 4 (évaluer) : ce que la moyenne ne montre pas.
