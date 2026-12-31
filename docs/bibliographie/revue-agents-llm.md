# Revue sur les agents autonomes à base de LLM

## Référence

- Titre : *A Survey on Large Language Model based Autonomous Agents*
- Auteurs : Lei Wang, Chen Ma, Xueyang Feng et al.
- Année : 2024 (Frontiers of Computer Science, vol. 18, article 186345), prépublication en 2023
- Lien : [arXiv:2308.11432](https://arxiv.org/abs/2308.11432), [DOI](https://doi.org/10.1007/s11704-024-40231-1)
- Type : article de revue
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

La revue décrit la construction, les usages et l'évaluation des agents à base de LLM. Elle part de la définition de Franklin et Graesser (1997) : un agent est placé dans un environnement, le perçoit et agit sur lui. Elle organise un agent en quatre modules : profil, mémoire, planification, action.

La section 2.2 sépare deux façons d'acquérir une compétence : avec ajustement du modèle, ou sans, par les instructions et les mécanismes autour du modèle.

## Ce que j'en retiens pour le sujet

- Une définition de l'agent plus ancienne que les LLM, donc indépendante des modes et des vendeurs.
- Une thèse à discuter : les connaissances internes du LLM lui permettraient d'agir sans entraînement propre au domaine. Les mesures de [CloudAPIBench](cloudapibench.md) la nuancent.

## Limites, points critiques

- L'affirmation sur les connaissances internes figure dans l'introduction, dans une comparaison avec l'apprentissage par renforcement. Ce n'est pas un résultat mesuré.
- Article publié en mars 2024, avant MCP (annoncé fin novembre 2024).
- Sections utilisées ici : introduction et section 2.2. Le reste n'a pas été exploité.

## Lien avec les questions de recherche

Question 3 (spécialiser) : définition de l'agent et des deux voies pour acquérir une compétence.
