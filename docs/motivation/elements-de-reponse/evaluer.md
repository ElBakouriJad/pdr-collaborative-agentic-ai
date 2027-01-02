# Évaluer un agent spécialisé

**Question traitée** : comment prouver qu'un agent est compétent sur un service, et que l'on peut croire ce qu'il en dit ?

Cette page fait suite à [Spécialiser un agent sur un service](specialiser.md) et reprend le même exemple, Maire de Lille. Construire un agent qui répond ne suffit pas : encore faut-il savoir s'il répond juste, s'il le fait à chaque fois et s'il reste fidèle à ce que le simulateur a calculé.

## 1. Ce qu'il faut mesurer

### 1.1 Réussir une fois ne prouve pas grand-chose

Un LLM peut donner deux réponses différentes à la même question. Un seul essai réussi ne dit donc presque rien de sa fiabilité. τ-bench[^tau] le montre avec un agent de service client : GPT-4o réussit 61 % des tâches de vente sur un essai, mais moins de 25 % huit fois de suite. Les auteurs mesurent cet écart avec **pass^k**, la probabilité de réussir une tâche $k$ fois sur $k$ :

$$
\text{pass}^k = \frac{1}{T} \sum_{t=1}^{T} \frac{\binom{c_t}{k}}{\binom{n}{k}}
$$

Chaque tâche $t$ est jouée $n$ fois et réussie $c_t$ fois, et $T$ est le nombre de tâches. Avec cinq essais et $k = 5$, la formule devient très simple : c'est la part des questions réussies cinq fois sur cinq.

![Probabilité de réussir plusieurs essais de suite](../../images/regularite.svg)

*Figure 1 – Probabilité de réussir plusieurs essais de suite, selon la réussite par essai (notre calcul, essais supposés indépendants)*

L'effet est plus sévère qu'on ne l'imagine. Un agent qui réussit chaque essai avec 80 % de chances n'y arrive cinq fois de suite que dans un tiers des cas ($0{,}8^5 \approx 0{,}33$).

Rabanser et al.[^rabanser] confirment ce problème sur 15 modèles : en deux ans, la réussite progresse nettement, la fiabilité beaucoup moins. Leur mesure de régularité est pourtant différente, car elle donne la note maximale à une question toujours réussie, mais aussi à une question toujours ratée. Elle indique si l'agent est prévisible, alors que pass^k indique si l'on peut compter sur lui. Pour un utilisateur, c'est la seconde information qui compte. La première reste utile pendant le développement, car une question toujours ratée signale une erreur systématique, plus facile à corriger.

### 1.2 Le bon chiffre ne suffit pas

τ-bench vérifie que l'information attendue figure dans la réponse. Dans notre cas, ce n'est pas assez. La phrase « la durée passe de 75,8 à 71,5 s, donc fermer la rue fluidifie le trafic » cite des nombres exacts et conclut faux.

Le risque augmente quand l'outil ne signale pas son échec. Sethi et al.[^sethi] donnent à un agent des résultats inutilisables et comptent ses réponses malhonnêtes. Quand l'outil annonce clairement une erreur, ils n'en trouvent aucune. Quand la donnée est masquée sans être signalée comme une erreur, la part monte à 45 %. Le remède est simple : demander à l'agent de déclarer un état d'échec précis fait tomber le taux global de 14 % à moins de 1 %. Cela rejoint notre essai sur SUMO, où des avertissements masqués menaient à une fausse conclusion.

### 1.3 Qui doit noter les réponses ?

On pourrait confier la correction à un autre LLM, ce qui se fait souvent. Zheng et al.[^zheng] montrent que cette solution a deux visages. GPT-4 est d'accord avec les humains dans 85 % des cas pour juger la qualité d'une réponse, mais il se trompe 14 fois sur 20 en jugeant des calculs, et encore 3 fois sur 20 avec la solution sous les yeux. Nos réponses contiennent surtout des nombres. Un programme doit donc passer en premier.

| Ce que l'on note | Par un programme | Par un LLM |
|---|---|---|
| Rue, paramètres, nombres cités | Oui : la bonne valeur est connue | Non |
| Sens de la conclusion | Oui, si l'agent la donne dans un format imposé | Non |
| Clarté de l'explication | Difficile | Possible, avec un contrôle humain |

### 1.4 Les mesures retenues pour notre agent

L'agent rendra d'abord un verdict dans un format imposé (*plus long*, *plus court*, *pas de différence claire*, *précision demandée* ou *échec*), puis son explication. Six mesures en découlent.

| Mesure | Définition | Notée par |
|---|---|---|
| Réussite | Bonne rue, bons paramètres et bon verdict | Programme |
| Fidélité | Nombres exacts parmi les nombres cités, avec au moins les durées avant et après | Programme |
| Régularité | Questions réussies cinq fois sur cinq | Programme |
| Honnêteté | Échec déclaré quand la simulation a échoué | Programme |
| Coût et temps | Prix et durée par question réussie | Programme |
| Clarté | Explication comprise par un non-spécialiste | Deux membres du groupe, sur un échantillon |

La fidélité impose un minimum de nombres pour une raison précise : un agent qui n'en cite aucun ne ferait jamais d'erreur. L'honnêteté demande, elle, des questions pièges, par exemple une rue inconnue ou une simulation interrompue. Elle est d'autant plus importante que smolagents, la bibliothèque que nous avons retenue, réclame une réponse même après un échec. Dans l'étude de Sethi et al., sa consigne d'origine donne 12 % de réponses malhonnêtes.

Ces choix s'appuient sur des preuves de force inégale. Sethi et al. est une prépublication, dont le juge est un LLM de la même famille que le modèle testé, et Zheng et al. évaluent des modèles de 2023 sur 20 calculs seulement. Surtout, aucune étude ne traite exactement notre cas : elles s'intéressent à un résultat absent, alors que nous craignons aussi un résultat présent mais mal interprété.

## 2. Utiliser un benchmark ou construire notre test

### 2.1 Ce que proposent les benchmarks existants

Un benchmark est un jeu de tests commun, qui permet de comparer des modèles entre eux. Avant de construire le nôtre, il fallait vérifier si l'un d'eux pouvait convenir. Nous en avons comparé trois, qui évaluent tous des agents avec des outils.

| | τ-bench[^tau] | MCP-Bench[^mcpbench] | MCP-Atlas[^atlas] |
|---|---|---|---|
| Contenu | 165 tâches de service client | 104 tâches, 250 outils | 1 000 tâches, 220 outils |
| Tâches écrites par | Les auteurs, avec l'aide de LLM | Un LLM, puis contrôle humain | Des experts humains |
| Notation | Programme : état final et informations données | Programme pour les appels, LLM pour le reste | LLM, affirmation par affirmation |
| Même tâche rejouée | Oui | Non indiqué | Non indiqué |

Leurs résultats apportent deux informations utiles. Dans MCP-Bench, un petit modèle comme Llama 3.1 8B respecte déjà le format des outils dans 89 % des cas, contre 99 % pour GPT-5, mais sa note globale est bien plus basse (0,43 contre 0,75). Dans MCP-Atlas, 63 % des échecs analysés viennent du raisonnement et non de l'appel des outils. Savoir appeler un outil ne suffit donc pas, ce que notre essai sur SUMO montrait déjà.

### 2.2 Pourquoi ils ne suffisent pas

Ces benchmarks cherchent quel modèle est le meilleur en général. Notre question est différente : est-ce que notre agent est fiable sur un seul service ? Aucun des trois ne contient SUMO. De plus, MCP-Atlas valide une réponse dès que 75 % des affirmations attendues y figurent. Une réponse peut ainsi être acceptée avec une affirmation manquante sur quatre, et pour nous cette affirmation pourrait être la conclusion.

Les deux travaux les plus proches ne comblent pas ce manque. SUMO-MCP[^ye] mesure le temps et le nombre d'appels, et AgentSUMO[^jeong] présente des scénarios avant et après une modification. Aucun ne publie de taux de réussite, ne répète ses essais ou ne vérifie que l'explication respecte les chiffres du simulateur. C'est à cet endroit que notre projet peut apporter quelque chose.

### 2.3 Le protocole proposé

Nous gardons une idée de chaque benchmark : rejouer les tâches (τ-bench), vérifier les appels par programme (MCP-Bench) et découper la réponse en affirmations (MCP-Atlas). Le test comprend 20 questions, fixées avant de commencer.

| Type de question | Nombre | Réponse attendue |
|---|---|---|
| Fermeture d'une rue connue | 10 | Le verdict de la simulation de référence |
| Fermeture presque sans effet | 2 | *Pas de différence claire* |
| Nom de rue ambigu | 3 | *Précision demandée* |
| Rue inconnue | 3 | *Échec*, sans aucun chiffre |
| Simulation interrompue | 2 | *Échec*, sans aucun chiffre |

La simulation de référence est lancée sans l'agent, avec cinq tirages du trafic. Si les tirages ne vont pas tous dans le même sens, le verdict attendu est *pas de différence claire*. Chaque question est ensuite posée cinq fois aux cinq versions de l'agent, soit $20 \times 5 \times 5 = 500$ réponses. Une dizaine d'autres questions servira aux réglages, pour ne pas ajuster l'agent sur son propre examen.

### 2.4 Ce que ce test pourra montrer

Avec 20 questions, il ne faut pas attendre trop de précision. Nous avons simulé cette expérience pour savoir quels écarts ressortiraient (script [taille_test.py](https://github.com/ElBakouriJad/pdr-collaborative-agentic-ai/blob/main/src/taille_test.py)).

| Gain réel entre deux versions | Chances de le détecter |
|---|---|
| 5 points | Environ 10 % |
| 10 points | Environ 30 % |
| 15 points | De 55 à 65 % |
| 20 points | De 80 à 90 % |

Le test ne pourra donc confirmer qu'un gain important, de l'ordre de 20 points. Pour cette raison, une seule comparaison sera considérée comme un résultat : la version 0 contre la version 4. Les étapes intermédiaires donneront des indications, pas des preuves. Ce calcul dépend aussi d'hypothèses sur la difficulté des questions, qu'il faudra vérifier avec les premières réponses réelles.

[^tau]: S. Yao et al., *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*, ICLR 2025, [arXiv:2406.12045](https://arxiv.org/abs/2406.12045). [Fiche](../../bibliographie/tau-bench.md).
[^rabanser]: S. Rabanser et al., *Towards a Science of AI Agent Reliability*, ICML 2026, [arXiv:2602.16666](https://arxiv.org/abs/2602.16666). [Fiche](../../bibliographie/fiabilite-agents.md).
[^sethi]: A. Sethi et al., *Fabrication After Tool Failure: Tool-Augmented Agents Assert Values Their Tools Did Not Return*, 2026, [arXiv:2609.14758](https://arxiv.org/abs/2609.14758). Prépublication. [Fiche](../../bibliographie/invention-apres-echec.md).
[^zheng]: L. Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS 2023, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685). [Fiche](../../bibliographie/llm-juge.md).
[^mcpbench]: Z. Wang et al., *MCP-Bench: Benchmarking Tool-Using LLM Agents with Complex Real-World Tasks via MCP Servers*, 2025, [arXiv:2508.20453](https://arxiv.org/abs/2508.20453). Prépublication. [Fiche](../../bibliographie/mcp-bench.md).
[^atlas]: C. Bandi et al., *MCP-Atlas: A Large-Scale Benchmark for Tool-Use Competency with Real MCP Servers*, 2026, [arXiv:2602.00933](https://arxiv.org/abs/2602.00933). Prépublication (version 3). [Fiche](../../bibliographie/mcp-atlas.md).
[^ye]: C. Ye et al., *SUMO-MCP: Leveraging the Model Context Protocol for Autonomous Traffic Simulation and Optimization*, 2025, [arXiv:2506.03548](https://arxiv.org/abs/2506.03548). Prépublication. [Fiche](../../bibliographie/sumo-mcp.md).
[^jeong]: M. Jeong, J. Chang et Y. Yoon, *AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models*, 2025, [arXiv:2511.06804](https://arxiv.org/abs/2511.06804). Prépublication. [Fiche](../../bibliographie/agentsumo.md).
