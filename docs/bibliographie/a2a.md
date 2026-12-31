# A2A : documentation officielle

## Référence

- Titre : documentation du protocole *Agent2Agent* (A2A), version 1.0
- Auteurs : communauté A2A ; le comité technique réunit AWS, Cisco, Google, IBM Research, Microsoft, Salesforce, SAP et ServiceNow
- Année : 2026 (version 1.0 annoncée le 12 mars 2026)
- Lien : [What is A2A?](https://github.com/a2aproject/A2A/blob/main/docs/topics/what-is-a2a.md), [Core Concepts](https://github.com/a2aproject/A2A/blob/main/docs/topics/key-concepts.md), [A2A and MCP](https://github.com/a2aproject/A2A/blob/main/docs/topics/a2a-and-mcp.md), [Agent Discovery](https://github.com/a2aproject/A2A/blob/main/docs/topics/agent-discovery.md), [Life of a Task](https://github.com/a2aproject/A2A/blob/main/docs/topics/life-of-a-task.md), [Enterprise-Ready](https://github.com/a2aproject/A2A/blob/main/docs/topics/enterprise-ready.md), [annonce de la version 1.0](https://github.com/a2aproject/A2A/blob/main/docs/blog/posts/announcing-1.0.md)
- Type : documentation
- Responsable : Lamia

## Résumé en quelques lignes

A2A est un standard ouvert qui permet à des agents IA de communiquer, même s'ils viennent d'équipes ou d'outils différents. Un agent « client » envoie une demande à un agent « serveur ». Il ne voit pas comment l'autre fonctionne : il connaît seulement ce que l'autre déclare savoir faire.

| Notion | Rôle |
|---|---|
| *Agent Card* | Carte de visite de l'agent, en JSON : identité, adresse, compétences, authentification |
| *Message* | Un tour de parole entre le client et l'agent |
| *Task* | Un travail suivi, avec un identifiant et un état (terminé, échoué, en attente d'une précision...) |
| *Artifact* | Le résultat produit : document, image ou données |

## Un échange étape par étape

Les étapes et les états viennent de la source (pages *What is A2A?* et *Life of a Task*). **L'exemple est imaginé** : un agent « urbanisme » s'adresse à notre agent « trafic ».

| Étape | Dans A2A | Exemple imaginé |
|---|---|---|
| 1. Découvrir | Le client lit l'*Agent Card* | « Cet agent sait simuler la fermeture d'une rue » |
| 2. S'identifier | Le client obtient un accès si la carte en demande un | L'agent « urbanisme » présente sa clé |
| 3. Demander | Il envoie un *Message* | « Que se passe-t-il si on ferme la rue Nationale ? » |
| 4. Préciser | La tâche passe à l'état `input-required` | « À quelle heure, et sur quel tronçon ? » |
| 5. Travailler | Le client répond, la tâche reprend et il peut suivre son état | « De 8 h à 9 h, toute la rue » : la simulation tourne |
| 6. Rendre | La tâche est `completed`, avec un *Artifact* | Un tableau avant/après |

Une tâche terminée ne redémarre pas. Pour tester un autre horaire, le client en ouvre une nouvelle, dans la même conversation (`contextId`).

## Sécurité en deux points

- **Identité** : l'*Agent Card* annonce comment s'identifier (clé d'API ou OAuth, par exemple). L'agent serveur doit vérifier chaque demande, et les échanges passent par HTTPS en production.
- **Droits** : A2A ne décide pas qui a le droit de faire quoi. C'est à chaque agent de le contrôler et de donner le minimum de droits.

## Ce que j'en retiens pour le sujet

- MCP relie un agent à ses outils ; A2A relie des agents entre eux. La documentation les présente comme complémentaires.
- L'état `input-required` est l'idée la plus utile pour nous : l'agent peut demander une précision au lieu de deviner.

Notre prototype n'a qu'un seul agent : A2A n'y serait utile que si un autre agent devait un jour l'appeler. On peut quand même reprendre certaines de ses idées. 

Propositions :

| Élément | Choix proposé | Pourquoi |
|---|---|---|
| *Agent Card* | Garder l'idée | Elle oblige à dire clairement ce que l'agent sait faire, même à un utilisateur |
| Demande de précision avant d'agir | Garder l'idée | Une simulation prend du temps, et les demandes sont souvent incomplètes |
| Annuaire d'agents | Laisser de côté | Il sert à trouver d'autres agents, ce dont nous n'avons pas besoin |
| Notifications automatiques | Laisser de côté | Elles servent à prévenir un autre agent, et nous n'en avons pas |

## Limites, points critiques

- La source est écrite par ceux qui portent le protocole, dont plusieurs vendeurs. Elle présente surtout des avantages, sans mesure chiffrée dans les pages lues. Il faut la comparer à une source indépendante.
- Il n'existe pas d'interface standard pour interroger un annuaire d'agents (page *Agent Discovery*).
- La version 1.0 n'est pas entièrement compatible avec les précédentes : un tutoriel plus ancien peut être dépassé.
- Les pages ne sont pas toujours d'accord : *Core Concepts* ne cite que le format JSON-RPC, alors que l'annonce de la version 1.0 cite aussi gRPC et JSON+HTTP.
- A2A n'est utile que s'il y a au moins deux agents. Avec un seul agent et un utilisateur, une interface de chat peut suffire.

## Lien avec les questions de recherche

Question 2 (quels protocoles, et que couvre chacun) : A2A couvre les échanges entre agents, pas l'accès aux outils. Question 1 (exposer un logiciel à un LLM) : A2A n'y répond pas seul, il faut d'abord un agent qui sait utiliser le logiciel.
