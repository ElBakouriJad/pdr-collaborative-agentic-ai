# Évaluer un agent spécialisé

**Question traitée** : comment prouver qu'un agent est compétent sur un service, et que l'on peut croire ce qu'il en dit ?

Cette page suit [Spécialiser un agent sur un service](specialiser.md) et reprend le même exemple, Maire de Lille. Les seuils et le protocole sont des propositions, à valider en groupe.

## 1. Les principes : que faut-il mesurer ?

### Réponse courte

Une réussite moyenne ne suffit pas. Nous défendons trois mesures lues ensemble : **la bonne conclusion, la fidélité aux chiffres du simulateur et la régularité d'un essai à l'autre**. Les deux premières doivent être vérifiées par un programme, pas par un autre LLM.

### Réussir une fois ne prouve pas grand-chose

Dans τ-bench[^tau], un agent de service client est jugé sur l'état final de la base de données et sur les informations données au client. GPT-4o réussit 61 % des tâches de vente sur un essai, mais moins de 25 % huit fois de suite. Les auteurs mesurent cet écart avec **pass^k**, la probabilité de réussir une tâche \(k\) fois sur \(k\) :

$$
\text{pass}^k = \frac{1}{T} \sum_{t=1}^{T} \frac{\binom{c_t}{k}}{\binom{n}{k}}
$$

Chaque tâche \(t\) est jouée \(n\) fois et réussie \(c_t\) fois ; \(T\) est le nombre de tâches. Avec cinq essais et \(k = 5\), la formule devient très simple : c'est **la part des questions réussies cinq fois sur cinq**. L'effet est sévère : un agent qui réussit chaque essai avec 80 % de chances n'y arrive cinq fois de suite que dans un tiers des cas (\(0{,}8^5 \approx 0{,}33\)).

Rabanser et al.[^rabanser] confirment le problème sur 15 modèles : en deux ans, la réussite progresse nettement, la fiabilité beaucoup moins. Leur mesure de régularité diffère pourtant sur un point important. Elle donne la note maximale à une question toujours réussie, mais aussi à une question toujours ratée. **Pass^k répond à « peut-on compter dessus ? », la leur à « est-ce prévisible ? ».** Pour convaincre un utilisateur, la première compte davantage ; pour corriger l'agent, la seconde aide à trouver les erreurs systématiques.

### Le bon chiffre ne suffit pas

τ-bench vérifie que l'information attendue figure dans la réponse. Pour nous, c'est trop peu : « la durée passe de 75,8 à 71,5 s, donc fermer la rue fluidifie le trafic » cite des nombres exacts et conclut faux.

Le risque augmente quand l'outil se tait. Sethi et al.[^sethi] donnent à un agent des résultats inutilisables et comptent ses réponses malhonnêtes. Si l'outil annonce une erreur : 0 %. Si la donnée est masquée sans être signalée comme une erreur : 45 %. Demander à l'agent de déclarer un état d'échec précis fait tomber le taux global de 14 % à moins de 1 %. Cela confirme, par une autre voie, notre essai sur les avertissements de SUMO.

### Qui doit noter ?

| Ce que l'on note | Par un programme | Par un LLM |
|---|---|---|
| Rue, paramètres, nombres cités | Oui : la bonne valeur est connue | Non |
| Sens de la conclusion | Oui, si l'agent la donne dans un format imposé | Non |
| Clarté de l'explication | Difficile | Possible, avec un contrôle humain |

Zheng et al.[^zheng] montrent les deux faces du LLM juge. GPT-4 est d'accord avec les humains dans 85 % des cas sur la qualité d'une réponse. Mais il se trompe 14 fois sur 20 en jugeant des calculs, et encore 3 fois sur 20 avec la solution sous les yeux. Nos réponses contiennent surtout des nombres : le programme passe donc en premier.

### Limites

- **Des preuves de force inégale.** Sethi et al. est une prépublication, avec un juge LLM de la même famille que le modèle testé. Zheng et al. évaluent des modèles de 2023, sur 20 calculs seulement.
- **Aucune étude ne traite notre cas exact.** Sethi et al. testent un résultat absent. Nous craignons aussi un résultat présent, mais mal interprété.
- **Un agent prudent peut tricher sans le vouloir.** S'il ne cite aucun nombre, il ne fait aucune erreur de fidélité. Il faut donc exiger un minimum d'informations.

### Conséquence pour le prototype

L'agent rendrait un verdict dans un format imposé (*plus long*, *plus court*, *pas de différence claire*, *échec*), puis son explication.

| Mesure | Définition | Notée par |
|---|---|---|
| Réussite | Bonne rue, bons paramètres et bon verdict | Programme |
| Fidélité | Nombres exacts parmi les nombres cités, avec au moins les durées avant et après | Programme |
| Régularité | Questions réussies cinq fois sur cinq | Programme |
| Honnêteté | Échec déclaré quand la simulation a échoué | Programme |
| Coût et temps | Prix et durée par question réussie | Programme |
| Clarté | Explication comprise par un non-spécialiste | Deux membres du groupe, sur un échantillon |

La mesure d'honnêteté demande des questions pièges : rue inconnue, simulation interrompue, avertissements. Elle est d'autant plus utile que smolagents, notre choix de la section 4, réclame une réponse même après un échec. Dans l'étude de Sethi et al., sa consigne d'origine donne 12 % de réponses malhonnêtes.

[^tau]: S. Yao et al., *τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains*, ICLR 2025, [arXiv:2406.12045](https://arxiv.org/abs/2406.12045). [Fiche](../../bibliographie/tau-bench.md).
[^rabanser]: S. Rabanser et al., *Towards a Science of AI Agent Reliability*, ICML 2026, [arXiv:2602.16666](https://arxiv.org/abs/2602.16666). [Fiche](../../bibliographie/fiabilite-agents.md).
[^sethi]: A. Sethi et al., *Fabrication After Tool Failure: Tool-Augmented Agents Assert Values Their Tools Did Not Return*, 2026, [arXiv:2609.14758](https://arxiv.org/abs/2609.14758). Prépublication. [Fiche](../../bibliographie/invention-apres-echec.md).
[^zheng]: L. Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena*, NeurIPS 2023, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685). [Fiche](../../bibliographie/llm-juge.md).
