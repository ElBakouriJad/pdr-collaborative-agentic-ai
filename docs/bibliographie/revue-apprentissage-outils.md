# Revue sur l'apprentissage d'outils

## Référence

- Titre : *Tool Learning with Large Language Models: A Survey*
- Auteurs : Changle Qu, Sunhao Dai, Xiaochi Wei, Hengyi Cai, Shuaiqiang Wang, Dawei Yin, Jun Xu, Ji-Rong Wen
- Année : 2025 (Frontiers of Computer Science), prépublication en 2024
- Lien : [arXiv:2405.17935](https://arxiv.org/abs/2405.17935), [DOI](https://doi.org/10.1007/s11704-024-40678-2)
- Type : article de revue ; une partie des auteurs travaille chez Baidu
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

La revue explique pourquoi donner des outils à un LLM, puis découpe leur usage en quatre étapes : planifier la tâche, choisir l'outil, l'appeler, rédiger la réponse. Un outil y est défini largement : tout moyen externe qui améliore le LLM.

Elle distingue deux familles de méthodes (remarques des sections 4.3 et 4.4) :

| Famille | Avantage | Limite |
|---|---|---|
| Sans modifier le modèle (instructions, exemples) | Fonctionne avec tous les LLM | Trouver la bonne instruction reste difficile |
| En modifiant le modèle (entraînement) | Intègre beaucoup de connaissances sur les outils | Modèle ouvert et calcul nécessaires ; faible sur les outils nouveaux |

## Ce que j'en retiens pour le sujet

- Les quatre étapes donnent une grille pour situer une erreur de l'agent : mauvais plan, mauvais outil, mauvais paramètre ou mauvaise réponse.
- L'opposition entre les deux familles structure le plan de notre partie.

## Limites, points critiques

- La version lue date du 4 novembre 2024 : elle est antérieure à MCP, annoncé fin novembre 2024, et aux agents récents.
- La définition d'un outil est si large qu'elle distingue mal un outil d'une simple source de connaissances.
- Les auteurs notent que les questions des jeux de test sont souvent écrites par des LLM, et non par de vrais utilisateurs (section 6.6).

## Lien avec les questions de recherche

Question 3 (spécialiser) pour les deux familles de méthodes ; question 4 (évaluer) pour le découpage en étapes.
