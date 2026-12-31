# CloudAPIBench : hallucinations d'API et documentation

## Référence

- Titre : *On Mitigating Code LLM Hallucinations with API Documentation*
- Auteurs : Nihal Jain, Robert Kwiatkowski, Baishakhi Ray, Murali Krishna Ramanathan, Varun Kumar
- Année : 2024 (prépublication), présenté à ICSE 2025, volet *Software Engineering in Practice*
- Lien : [arXiv:2407.09726](https://arxiv.org/abs/2407.09726)
- Type : article de conférence ; auteurs en partie liés à Amazon Web Services
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs mesurent les « hallucinations d'API » : le modèle appelle une fonction qui n'existe pas, choisit la mauvaise, ou l'appelle mal. Le test compte 622 tâches en Python sur des API d'AWS et d'Azure, classées selon leur fréquence dans du code public : rares (0 à 10 occurrences), moyennes (11 à 100), fréquentes (101 et plus).

Pourcentage d'appels valides de GPT-4o (tableau des résultats, section 4.3 de la version arXiv) :

| Méthode | Fréquentes | Moyennes | Rares | Moyenne |
|---|---|---|---|---|
| Sans documentation | 93,66 | 78,67 | 38,58 | 66,40 |
| Documentation à chaque appel | 54,63 | 53,33 | 47,94 | 51,45 |
| Documentation seulement en cas de doute | 94,15 | 82,00 | 55,43 | 74,60 |

« En cas de doute » signifie : l'API proposée est absente de l'index, ou la confiance du modèle est trop basse.

## Ce que j'en retiens pour le sujet

- La compétence d'un LLM sur une API dépend de la présence de cette API dans les données publiques.
- La documentation aide sur les API rares, mais une documentation mal choisie dégrade ce que le modèle savait faire.
- La spécification (nom et paramètres) suffit presque : 86,82 % contre 88,75 % avec la documentation complète, pour environ 53 unités de texte (*tokens*) contre 685 (section 3.2). Ce résultat vaut pour un seul petit modèle, StarCoder2-3B, et suppose que la bonne page est toujours trouvée.

## Limites, points critiques

- Un appel est « valide » s'il respecte la signature de la fonction. Le service réel n'est pas appelé : il peut être valide et faux.
- Python seulement, énoncés courts et synthétiques. La mesure de fréquence est approximative, ce que les auteurs reconnaissent.
- Un seul appel est jugé : le modèle ne peut pas lire une erreur et se corriger, contrairement à un agent.
- Modèles de 2024. Les niveaux absolus ont sans doute changé.

## Lien avec les questions de recherche

Question 3 (spécialiser un agent sur un service) : justifie le besoin de spécialisation et montre qu'elle doit être ciblée.
