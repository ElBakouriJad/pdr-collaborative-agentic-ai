# Spécialiser un agent sur un service

**Question traitée** : comment rendre un LLM compétent sur un service précis, et comment le prouver ?

Cette page traite la première moitié de la question ; l'évaluation aura sa propre page. La connexion technique (API, MCP) et le dialogue avec les utilisateurs ou d'autres agents relèvent des deux autres parties du groupe.

!!! info "Exemple fil rouge : Maire de Lille"
    Notre projet est un agent à qui l'on demande, par exemple, « et si on fermait cette rue aux voitures ? ». Il lance une simulation avec **SUMO**, un simulateur de trafic libre, compare la situation avant et après, puis explique le résultat. Les fonctions citées sur cette page sont celles que nous imaginons : elles ne sont pas encore développées.

## 1. Cadre : pourquoi un LLM généraliste ne suffit pas

### Réponse courte

Un LLM généraliste sait appeler un service en général. Il n'est fiable que sur les services souvent rencontrés pendant son entraînement. Or le service que l'on veut « agentifier » est souvent récent, interne ou peu documenté en ligne. **Spécialiser, c'est donc apporter la connaissance qui manque, et seulement celle-là**, puis mesurer le gain.

### De quoi parle-t-on ?

| Terme | Sens retenu ici | Dans Maire de Lille |
|---|---|---|
| **LLM** | Modèle de langage entraîné sur de très grands volumes de texte, qui produit du texte à partir d'un texte d'entrée | Le modèle qui lit la question de l'utilisateur |
| **Outil** | Moyen externe qui étend ce que peut faire le LLM ; chaque API compte comme un outil[^qu] | La fonction qui ferme une rue, celle qui lance la simulation |
| **Agent** | Système placé dans un environnement, qui le perçoit et agit sur lui (Franklin et Graesser, cités par Wang et al.[^wang]) ; ici, un LLM qui choisit et appelle des outils | Le LLM, ses outils et la boucle qui les relie |
| **Spécialisation** | *Définition de travail, à valider par le groupe* : tout apport qui améliore les résultats de l'agent sur un service donné, avec ou sans modification du modèle | Expliquer à l'agent que les trajets comparés doivent être les mêmes avant et après |

### Un désaccord apparent entre les sources

Pour Wang et al.[^wang], les connaissances acquises à l'entraînement permettent à un agent d'agir de façon informée sans entraînement propre au domaine. Deux mesures montrent que cela dépend du service.

- **Selon la popularité de l'API.** CloudAPIBench[^jain] teste des appels à des API de cloud (AWS et Azure). GPT-4o produit 93,66 % d'appels valides sur les API fréquentes dans le code public, mais 38,58 % sur les API rares (dix occurrences au plus).
- **Selon la date de l'API.** Agent-Diff[^pysklo] compare des agents avec et sans documentation. Sur Box, une partie des fonctions (« Hub ») est sortie en juillet 2025, après l'entraînement de la plupart des modèles testés. La documentation y fait gagner 19,0 points de score, contre 3,4 sur les autres fonctions de Box.

Les tâches et les mesures diffèrent, mais le constat converge : l'aide sert surtout là où le modèle n'a pas pu apprendre.

### Donner plus d'informations n'est pas toujours mieux

Sur ce point, les résultats divergent.

| Apport testé | Effet mesuré | Source |
|---|---|---|
| Documentation ajoutée à chaque appel | GPT-4o : API rares de 38,58 % à 47,94 %, mais API fréquentes de 93,66 % à 54,63 % | CloudAPIBench[^jain] |
| Documentation ajoutée seulement en cas de doute | GPT-4o : 55,43 % sur les rares, 94,15 % sur les fréquentes | CloudAPIBench[^jain] |
| Documentation utile à la tâche | +7,0 points de tâches réussies, en moyenne | Agent-Diff[^pysklo] |
| Toute la documentation | +6,8 points de tâches réussies, en moyenne | Agent-Diff[^pysklo] |

Dans CloudAPIBench, une documentation parfois hors sujet détourne le modèle de ce qu'il savait déjà. Dans Agent-Diff, tout donner ne pénalise presque pas la réussite. *Notre interprétation* : le premier test juge un appel unique, alors que l'agent du second peut lire l'erreur et recommencer.

### Limites

- **« Valide » ne veut pas dire « juste ».** CloudAPIBench vérifie le nom et les paramètres de l'appel, sans contacter le service. Dans notre projet, fermer la mauvaise rue serait un appel valide.
- **Un généraliste n'est pas nul.** Sans documentation, le meilleur modèle d'Agent-Diff réussit 76 % des tâches en explorant l'API. Le problème est la fiabilité : une tâche sur quatre échoue encore.
- **Notre cas est mixte.** SUMO est un logiciel public et documenté : un LLM en connaît peut-être déjà une partie. En revanche, il ne peut pas connaître les outils que nous écrirons. *C'est une hypothèse, à vérifier par le test sans spécialisation.*
- **La portée est incertaine.** Agent-Diff est une prépublication. Ses fonctions « Hub » peuvent être plus difficiles, et pas seulement plus récentes. Aucune des deux études ne porte sur un simulateur : les appliquer à notre cas est une extrapolation.

### Conséquence pour le prototype

*Proposition, à valider par le groupe* : mesurer d'abord le modèle **sans** spécialisation, avec seulement le nom des outils. Ajouter ensuite un apport à la fois et calculer son gain :

$$
\Delta = R_{\text{spécialisé}} - R_{\text{généraliste}}
$$

où \(R\) est le pourcentage de tâches réussies sur la même liste de tâches. Si \(\Delta\) est proche de zéro, on retire l'apport. Le premier à tester est la spécification des fonctions (noms et paramètres). Dans CloudAPIBench, sur un petit modèle (StarCoder2-3B) et si la bonne page est toujours trouvée, elle fait presque aussi bien que la documentation complète (86,82 % contre 88,75 % d'appels valides), avec treize fois moins de texte.

### Méthode de recherche des sources

- **Recherche** : premier passage le 27 décembre 2026 avec un moteur de recherche web, puis lecture sur arXiv. Google Scholar, ACM et IEEE restent à interroger.
- **Mots-clés** : *tool learning survey*, *API hallucination documentation*, *function calling benchmark*, *LLM agents enterprise API*, *LLM-based autonomous agents survey*.
- **Critères** : article évalué par les pairs, documentation officielle ou dépôt reconnu ; au moins une source de 2025-2026 ; chiffres vérifiables dans le texte. Prépublications et liens avec un vendeur sont signalés.

### Plan de la réponse

1. Spécialiser **sans réentraîner**, par les instructions et l'interface des outils.
2. Spécialiser par les **connaissances** (recherche dans la documentation) ou par l'**entraînement** (ajustement du modèle). Les deux revues[^qu][^wang] notent que cette seconde voie demande un modèle ouvert.
3. Choisir la **boucle de l'agent** et le modèle.
4. **Comparer** ces voies et recommander un choix pour le semestre 2.

## 2. Spécialiser sans réentraîner : les instructions et l'interface

### Réponse courte

On peut spécialiser un agent sans toucher au modèle, en soignant ce qu'il lit et ce qu'il peut faire. Nous défendons une **interface courte plutôt qu'un long mode d'emploi** : peu d'actions, des réponses brèves, des erreurs bloquées tôt. Les descriptions d'outils aident aussi, mais les allonger ne suffit pas.

Yang et al.[^yang] appellent **interface agent-ordinateur** l'ensemble des commandes offertes au LLM et la forme des réponses qu'il reçoit. Le **prompt système** est la consigne permanente donnée au modèle.

### Ce que l'on peut régler

Dans SWE-agent[^yang], un agent corrige des programmes. Les auteurs gardent le même modèle (GPT-4 Turbo) et modifient un élément de l'interface à la fois. Avec l'interface complète, il résout 18,0 % des 300 tâches.

| Réglage | Modification testée | Tâches résolues |
|---|---|---|
| Regrouper les actions | Sans la commande d'édition dédiée | 10,3 % |
| Doser la réponse | Fichier entier affiché, au lieu de 100 lignes | 12,7 % |
| Bloquer les erreurs | Sans le **garde-fou** qui refuse une modification fautive et l'explique | 15,0 % |
| Montrer un exemple | Sans la démonstration d'une tâche réussie | 16,3 % |

Un mauvais outil peut même nuire : une recherche qui montre les résultats un par un donne 12,0 %, moins que sans outil de recherche (15,7 %).

SUMO-MCP[^ye] va dans le même sens sur notre simulateur. Avec des outils dédiés, l'agent fait en moyenne 5,0 appels, contre 12,6 en ligne de commande. Quand tous les outils sont chargés d'avance, il en oublie parfois. Mais cet essai est mince : cinq zones urbaines, sans taux de réussite publié.

### Faut-il tout décrire ?

Hasan et al.[^hasan] font réécrire par un LLM les descriptions d'outils d'un benchmark. Sur 24 couples modèle-domaine, 13 progressent et 4 reculent. Le nombre d'étapes augmente de 67 % (médiane).

- **Accord avec SWE-agent : les exemples sont secondaires.** Les retirer des descriptions ne dégrade pas les résultats de façon statistiquement établie. Dans SWE-agent, la démonstration rapporte 3,7 points avec un simple terminal, mais 1,7 avec la bonne interface. *Notre lecture* : l'exemple compense en partie une interface difficile.
- **Nuance avec la section 1 : les paramètres ne suffisent pas.** Dans CloudAPIBench[^jain], la spécification suffisait presque pour un appel *valide*. Pour réussir une *tâche* de finance (GPT-4.1), but et paramètres donnent 40,0 %, comme les descriptions d'origine ; but et consignes d'usage donnent 67,5 %. Ce n'est pas une règle : en navigation, la description complète gagne (31,0 % contre 20,0 %).

### Limites

- **Un chiffre à prendre avec prudence.** Hasan et al. annoncent un gain médian de 5,85 points. En reprenant leur tableau 7, nous trouvons 2,57 points sur les 23 couples mesurés, sans retrouver leur mode de calcul. De plus, pour trois modèles sur quatre, le score de départ vient d'une autre étude.
- **L'effet du prompt système reste inconnu.** Aucune de ces trois études ne mesure son effet seul.
- **Le transfert reste à prouver.** SWE-agent porte sur du code et des modèles de 2024. Les deux autres sources sont des prépublications.
- **Une bonne interface n'empêche pas une mauvaise explication.** Aucune de ces études ne vérifie si le texte final est fidèle aux chiffres du simulateur.

### Conséquence pour le prototype

*Proposition, à valider par le groupe ; noms et messages inventés.* Offrir une seule action, `tester_fermeture(rue)`, qui simule avant et après avec les mêmes trajets, puis renvoie quelques indicateurs.

```text
Description : compare le trafic avant et après la fermeture d'une rue.
Quand l'utiliser : pour une question « et si on fermait... ».
Consigne : une seule rue par appel.
Limite : trafic synthétique ; donne une tendance, pas une prévision.
Erreur renvoyée : « Rue inconnue. Noms proches : ... Demander à l'utilisateur. »
```

Nous comparerions trois versions : nom et paramètres seuls ; avec but et consignes ; avec garde-fou en plus. Attention à la taille du test : avec 20 tâches, une seule réussite de plus vaut 5 points. Un effet de 3 points, comme celui du garde-fou de SWE-agent, y serait invisible.

[^qu]: C. Qu et al., *Tool Learning with Large Language Models: A Survey*, Frontiers of Computer Science, 2025, [arXiv:2405.17935](https://arxiv.org/abs/2405.17935). Article de revue. [Fiche](../../bibliographie/revue-apprentissage-outils.md).
[^wang]: L. Wang et al., *A Survey on Large Language Model based Autonomous Agents*, Frontiers of Computer Science, 2024, [arXiv:2308.11432](https://arxiv.org/abs/2308.11432). Article de revue. [Fiche](../../bibliographie/revue-agents-llm.md).
[^jain]: N. Jain et al., *On Mitigating Code LLM Hallucinations with API Documentation*, ICSE 2025 (volet *Software Engineering in Practice*), [arXiv:2407.09726](https://arxiv.org/abs/2407.09726). Auteurs en partie liés à Amazon, dont les API font partie du test. [Fiche](../../bibliographie/cloudapibench.md).
[^pysklo]: H. M. Pysklo, A. Zhuravel et P. D. Watson, *Agent-Diff: Benchmarking LLM Agents on Enterprise API Tasks via Code Execution with State-Diff-Based Evaluation*, 2026, [arXiv:2602.11224](https://arxiv.org/abs/2602.11224). Prépublication (version 3). [Fiche](../../bibliographie/agent-diff.md).
[^yang]: J. Yang et al., *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*, NeurIPS 2024, [arXiv:2405.15793](https://arxiv.org/abs/2405.15793). [Fiche](../../bibliographie/swe-agent.md).
[^ye]: C. Ye et al., *SUMO-MCP: Leveraging the Model Context Protocol for Autonomous Traffic Simulation and Optimization*, 2025, [arXiv:2506.03548](https://arxiv.org/abs/2506.03548). Prépublication. [Fiche](../../bibliographie/sumo-mcp.md).
[^hasan]: M. M. Hasan et al., *Model Context Protocol (MCP) Tool Descriptions Are Smelly! Towards Improving AI Agent Efficiency with Augmented MCP Tool Descriptions*, 2026, [arXiv:2602.14878](https://arxiv.org/abs/2602.14878). Prépublication (version 3). [Fiche](../../bibliographie/descriptions-outils-mcp.md).
