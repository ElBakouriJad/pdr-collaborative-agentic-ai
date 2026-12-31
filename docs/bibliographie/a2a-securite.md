# A2A vu sous l'angle de la sécurité

## Référence

- Titre : *Building A Secure Agentic AI Application Leveraging Google's A2A Protocol*
- Auteurs : Idan Habler, Ken Huang, Vineeth Sai Narajala, Prashant Kulkarni
- Année : 2025
- Lien : [arXiv:2504.16902](https://arxiv.org/abs/2504.16902), version 2
- Type : prépublication ; un auteur travaille chez Google et un autre chez Amazon
- Responsable : Lamia

## Résumé en quelques lignes

Les auteurs cherchent ce qui peut mal se passer quand des agents se parlent avec A2A. Ils appliquent une méthode d'analyse des menaces appelée MAESTRO et listent dix menaces, avec des protections pour chacune (sections IV et VI).

| Menace | Ce qui se passe | Protection proposée |
|---|---|---|
| Fausse *Agent Card* | Un attaquant se fait passer pour un agent connu et reçoit les tâches à sa place | Signature, HTTPS, annuaire de confiance |
| *Agent Card* piégée | La carte contient des instructions cachées que l'agent lecteur risque de suivre | Nettoyer et contrôler le texte de la carte |
| Abus de droits entre agents | Un agent obtient des accès qu'il ne devrait pas avoir | Vérifier l'identité à chaque tâche, donner le minimum de droits |

## Ce que j'en retiens pour le sujet

- Un protocole commun permet de se comprendre, mais pas de se faire confiance.
- Une faille d'un côté peut toucher l'autre : un problème d'authentification dans A2A pourrait ouvrir l'accès aux outils reliés par MCP (section X).
- Pour Maire de Lille, une première version pourrait se limiter à des agents que nous connaissons, avec une adresse fixée à l'avance.

## Limites, points critiques

- Aucune expérience : les risques sont jugés « élevés » ou « moyens » sans mesure.
- Les deux études de cas sont inventées pour illustrer la méthode.
- L'article date de mai 2025, avant la version 1.0 d'A2A. Il utilise l'ancienne adresse `agent.json`, devenue `agent-card.json`.
- Plusieurs conseils sont généraux et valent pour n'importe quel service web.

## Lien avec les questions de recherche

Question 2 (quels protocoles, et que couvre chacun) : cette source montre ce qu'A2A ne garantit pas à lui seul. Elle complète la [documentation officielle](a2a.md), qui insiste surtout sur les avantages.
