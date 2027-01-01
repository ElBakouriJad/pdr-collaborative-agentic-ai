# Quand l'agent doit poser une question

## Référence

- Titre : *Learning to Ask: When LLM Agents Meet Unclear Instruction*
- Auteurs : Wenxuan Wang, Juluan Shi, Zixuan Ling et al.
- Année : 2025 (EMNLP 2025, pages 21773 à 21784)
- Lien : [arXiv:2409.00557](https://arxiv.org/abs/2409.00557)
- Type : article de conférence
- Responsable : Lamia

## Résumé en quelques lignes

Les utilisateurs donnent souvent des demandes floues. Les auteurs ont étudié 1 000 demandes et classé les problèmes (tableau 1) :

| Problème | Part |
|---|---|
| Il manque une information importante | 56,0 % |
| La demande contient une erreur | 17,3 % |
| L'outil ne sait pas faire ce qui est demandé | 15,3 % |
| La demande peut désigner plusieurs choses | 11,3 % |

Face à une information manquante, un LLM a tendance à l'inventer. Les auteurs ajoutent donc une consigne, *Ask-when-Needed* : avant d'appeler un outil, vérifier si la demande est claire, et sinon poser une question. Ils la testent sur 200 demandes.

Résultats de GPT-4o quand une information manque (méthode CoT, tableau 2) :

| Mesure | Sans la consigne | Avec la consigne |
|---|---|---|
| Pose la bonne question | 0,52 | 0,90 |
| Appelle les bons outils | 0,48 | 0,58 |
| Répond vraiment à la demande | 0,34 | 0,36 |

## Ce que j'en retiens pour le sujet

- « Ferme la rue » est une demande incomplète : quelle rue, quel tronçon, à quelle heure ? L'agent doit demander au lieu de deviner.
- Une simple consigne suffit à faire poser beaucoup plus de bonnes questions. C'est facile à essayer au semestre 2.

## Limites, points critiques

- **Bien demander ne veut pas dire réussir.** Dans le tableau ci-dessus, les bonnes questions passent de 0,52 à 0,90, mais les réponses finales réussies seulement de 0,34 à 0,36.
- L'utilisateur est simulé par un programme. Une vraie personne peut répondre à côté ou s'agacer.
- Les réponses sont notées par un autre LLM. Les auteurs reconnaissent que cette notation fait des erreurs.
- Les outils testés sont des API générales, pas un simulateur de trafic.

## Lien avec les questions de recherche

Question 3 (spécialiser un agent) pour la façon de mener le dialogue, et question 4 (évaluer) pour la différence entre poser une bonne question et réussir la tâche.
