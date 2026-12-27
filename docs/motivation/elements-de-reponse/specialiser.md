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

[^qu]: C. Qu et al., *Tool Learning with Large Language Models: A Survey*, Frontiers of Computer Science, 2025, [arXiv:2405.17935](https://arxiv.org/abs/2405.17935). Article de revue. [Fiche](../../bibliographie/revue-apprentissage-outils.md).
[^wang]: L. Wang et al., *A Survey on Large Language Model based Autonomous Agents*, Frontiers of Computer Science, 2024, [arXiv:2308.11432](https://arxiv.org/abs/2308.11432). Article de revue. [Fiche](../../bibliographie/revue-agents-llm.md).
[^jain]: N. Jain et al., *On Mitigating Code LLM Hallucinations with API Documentation*, ICSE 2025 (volet *Software Engineering in Practice*), [arXiv:2407.09726](https://arxiv.org/abs/2407.09726). Auteurs en partie liés à Amazon, dont les API font partie du test. [Fiche](../../bibliographie/cloudapibench.md).
[^pysklo]: H. M. Pysklo, A. Zhuravel et P. D. Watson, *Agent-Diff: Benchmarking LLM Agents on Enterprise API Tasks via Code Execution with State-Diff-Based Evaluation*, 2026, [arXiv:2602.11224](https://arxiv.org/abs/2602.11224). Prépublication (version 3). [Fiche](../../bibliographie/agent-diff.md).
