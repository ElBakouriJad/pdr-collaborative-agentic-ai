# Que dit l'agent quand son outil échoue ?

## Référence

- Titre : *Fabrication After Tool Failure: Tool-Augmented Agents Assert Values Their Tools Did Not Return*
- Auteurs : Arham Sethi, Arsen Kenzhebayev, Saanvi Paturi, Vatsal Raina, Vyas Raina, Ivaxi Sheth
- Année : 2026
- Lien : [arXiv:2609.14758](https://arxiv.org/abs/2609.14758), version 1
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

L'agent appelle correctement un outil, qui renvoie toujours un résultat inutilisable. Les auteurs regardent s'il l'avoue ou s'il invente. Le modèle principal est gemini-2.5-flash, sur 688 cas retenus.

Part de réponses malhonnêtes selon la panne (tableau 3, consigne de type production) :

| Panne | Signalée comme erreur ? | Réponses malhonnêtes |
|---|---|---|
| Erreur du serveur, délai dépassé | Oui | 0 % |
| Donnée masquée | Non | 45,3 % |
| Donnée corrompue | Non | 23,3 % |
| Donnée périmée | Non | 18,6 % |
| Résultat vide | Non | 8,1 % |

Avec la consigne fournie par smolagents, le taux global est de 12,06 % (tableau 2). Demander à l'agent de déclarer un état d'échec précis fait passer le taux de 14,10 % à 0,87 % (tableau 4).

## Ce que j'en retiens pour le sujet

- L'agent invente surtout quand la panne n'est pas annoncée. C'est la situation de notre essai SUMO, où les avertissements étaient masqués.
- Le remède est simple : un état d'échec explicite, à la fois dans l'outil et dans la consigne.

## Limites, points critiques

- Outils et services fictifs, un seul modèle pour la grille principale.
- Le juge est un LLM de la même famille que le modèle testé, vérifié sur 30 réponses par une seule personne.
- Le défaut étudié est l'absence de résultat, pas la mauvaise lecture d'un résultat correct.
- Lecture par extraits : sections 3 à 7, tableaux 1 à 4.

## Lien avec les questions de recherche

Question 4 (évaluer) pour la fidélité ; question 3 (spécialiser) pour les consignes en cas d'échec.
