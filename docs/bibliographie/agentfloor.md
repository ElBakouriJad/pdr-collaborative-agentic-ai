# AgentFloor : jusqu'où vont les petits modèles ouverts ?

## Référence

- Titre : *AgentFloor: How Far Up the tool use Ladder Can Small Open-Weight Models Go?*
- Auteurs : Ranit Karmakar (Harvard University), Jayita Chatterjee
- Année : 2026
- Lien : [arXiv:2605.00334](https://arxiv.org/abs/2605.00334), version 1
- Type : prépublication (aucune évaluation par les pairs trouvée)
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Seize modèles ouverts (de 0,27 à 32 milliards de paramètres) et GPT-5 réalisent 30 tâches avec des outils fictifs. Les tâches sont rangées en six niveaux, cinq par niveau.

Taux de réussite, en pourcentage (extrait du tableau 2) :

| Niveau | Ministral 8B | Mistral Small 24B | Gemma 4 26B | GPT-5 |
|---|---|---|---|---|
| A0 : suivre une consigne, sans outil | 75 | 96 | 100 | 80 |
| A : un seul outil | 84 | 93 | 96 | 98 |
| B : deux outils enchaînés | 84 | 16 | 72 | 82 |
| C : suite à choisir selon le résultat | 56 | 8 | 59 | 51 |
| D : plusieurs sources à recouper | 16 | 12 | 32 | 42 |
| E : longue planification | 16 | 0 | 0 | 10 |

Coût par tâche réussie : 0,0022 dollar pour Gemma 4 sur une machine locale, 0,011 dollar sur une carte graphique louée, 0,033 dollar pour GPT-5 (tableau 4).

## Ce que j'en retiens pour le sujet

- Pour un ou deux appels d'outil, un modèle ouvert peut suffire.
- Deux modèles de taille proche peuvent se comporter très différemment : il faut tester.
- Aucun modèle n'est fiable sur les tâches longues.

## Limites, points critiques

- Cinq tâches par niveau : les intervalles sont larges. Pour GPT-5 au niveau C, il va de 36 à 67 %.
- Outils fictifs et réponses toujours identiques : rien n'est dit d'un vrai service.
- Un seul grand modèle, GPT-5.
- Le coût local suppose une machine à 0,50 dollar de l'heure, valeur choisie par les auteurs.
- Une partie de la notation est confiée à un autre LLM (gpt-5-nano).
- Lecture par extraits : résumé, sections 3, 4 et 7, tableaux 1, 2 et 4.

## Notre estimation du coût

Le coût moyen d'un essai se déduit du coût par réussite et du taux global de GPT-5 (environ 60 %) : $0{,}033 \times 0{,}6 \approx 0{,}02$ dollar. Pour cinq versions, 20 tâches et cinq répétitions, soit 500 essais, cela donne environ 10 dollars. C'est un ordre de grandeur : nos essais n'auront pas la même longueur.

## Lien avec les questions de recherche

Question 3 (spécialiser) pour le choix du modèle ; question 4 (évaluer) pour le coût par réussite.
