# Agent-Diff : agents et API d'entreprise

## Référence

- Titre : *Agent-Diff: Benchmarking LLM Agents on Enterprise API Tasks via Code Execution with State-Diff-Based Evaluation*
- Auteurs : Hubert M. Pysklo, Artem Zhuravel, Patrick D. Watson (Minerva University)
- Année : 2026
- Lien : [arXiv:2602.11224](https://arxiv.org/abs/2602.11224), version 3
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Neuf LLM réalisent 224 tâches sur des copies locales de quatre services : Slack, Box, Linear et Google Calendar. L'agent écrit du code qui appelle l'API. Le succès est jugé sur l'**état final** du service : le changement attendu a eu lieu, sans effet de bord. Chaque tâche est jouée trois fois dans chacune des trois conditions : sans documentation, avec la documentation utile, avec toute la documentation.

- Sans documentation, le taux de tâches réussies va de 29 % à 76 % selon le modèle (tableau 4).
- Documentation utile : +7,0 points de tâches réussies en moyenne ; toute la documentation : +6,8 points (tableau 5).
- Fonctions « Hub » de Box, sorties en juillet 2025 : +19,0 points de score avec la documentation utile, contre +3,4 pour les autres fonctions de Box (section 6.2, tableau 6).

## Ce que j'en retiens pour le sujet

- La documentation aide surtout quand le service est trop récent pour avoir été appris.
- Sans documentation, un bon modèle découvre une partie de l'API en l'essayant.
- Juger l'état final du service est une piste pour notre propre évaluation.

## Limites, points critiques

- **Deux mesures à ne pas confondre.** Le « score » compte les vérifications partielles ; le « taux de réussite » exige que tout soit juste. Avec la documentation utile, le gain moyen de score (+2,4) n'est pas établi avec certitude par les auteurs.
- L'intervalle de crédibilité à 95 % du gain sur « Hub » est large : de 9,8 à 30,8 points. Pour les autres fonctions, il contient zéro (de −0,9 à 7,8).
- L'effet de la nouveauté n'est pas isolé : les fonctions « Hub » peuvent aussi être plus difficiles.
- Tâches écrites avec l'aide de LLM, puis relues par des humains. Services très connus, donc éloignés d'un petit service interne.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour l'effet de la documentation ; question 4 (évaluer) pour le jugement sur l'état final.
