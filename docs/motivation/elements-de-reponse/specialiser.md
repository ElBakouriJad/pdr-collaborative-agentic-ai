# Spécialiser un agent sur un service

**Question traitée** : comment rendre un LLM compétent sur un service précis, et comment le prouver ?

Cette page traite la première moitié de la question ; l'évaluation aura sa propre page. La connexion technique (API, MCP) et le dialogue avec les utilisateurs ou d'autres agents relèvent des deux autres parties du groupe.

!!! info "Exemple fil rouge : Maire de Lille"
    Notre projet est un agent à qui l'on demande, par exemple, « et si on fermait cette rue aux voitures ? ». Il lance une simulation avec **SUMO**, un simulateur de trafic libre, compare la situation avant et après, puis explique le résultat. Les outils cités sur cette page sont ceux que nous imaginons : ils ne sont pas encore développés. Les définitions de travail et les choix pour le prototype sont des propositions, à valider en groupe.

La réponse avance en quatre temps : pourquoi spécialiser (section 1), spécialiser sans réentraîner (section 2), puis par les connaissances ou l'entraînement (section 3), et enfin choisir la boucle de l'agent et le modèle. Une comparaison finale servira à recommander une voie pour le semestre 2.

## 1. Cadre : pourquoi un LLM généraliste ne suffit pas

### Réponse courte

Un LLM généraliste se débrouille avec les services qu'il a souvent rencontrés pendant son entraînement, beaucoup moins avec les autres. Or le service que l'on veut « agentifier » est souvent récent, interne ou peu documenté en ligne. **Spécialiser, c'est donc apporter la connaissance qui manque, et seulement celle-là**, puis mesurer le gain.

### De quoi parle-t-on ?

| Terme | Sens retenu ici | Dans Maire de Lille |
|---|---|---|
| **LLM** | Modèle de langage entraîné sur de très grands volumes de texte, qui produit du texte à partir d'un texte d'entrée | Le modèle qui lit la question de l'utilisateur |
| **Outil** | Moyen externe qui étend ce que peut faire le LLM ; chaque API compte comme un outil[^qu] | L'action qui compare le trafic avec et sans une rue |
| **Agent** | Système placé dans un environnement, qui le perçoit et agit sur lui (Franklin et Graesser, cités par Wang et al.[^wang]) ; ici, un LLM qui choisit et appelle des outils | Le LLM, ses outils et la boucle qui les relie |
| **Spécialisation** | Définition de travail : tout apport qui améliore les résultats de l'agent sur un service donné, avec ou sans modification du modèle | Expliquer à l'agent que les trajets comparés doivent être les mêmes avant et après |

### Un désaccord apparent entre les sources

Pour Wang et al.[^wang], les connaissances acquises à l'entraînement permettent à un agent d'agir de façon informée sans entraînement propre au domaine. Deux mesures montrent que cela dépend du service.

- **Selon la popularité de l'API.** CloudAPIBench[^jain] teste des appels à des API de cloud (AWS et Azure). GPT-4o produit 94 % d'appels valides sur les API fréquentes dans le code public, mais 39 % sur les API rares (dix occurrences au plus).
- **Selon la date de l'API.** Agent-Diff[^pysklo] compare des agents avec et sans documentation. Sur Box, une partie des fonctions (« Hub ») est sortie en juillet 2025, après l'entraînement de la plupart des modèles testés. La documentation y fait gagner 19,0 points de score, contre 3,4 sur les autres fonctions de Box.

Les tâches et les mesures diffèrent, mais le constat converge : l'aide sert surtout là où le modèle n'a pas pu apprendre.

### Donner plus d'informations n'est pas toujours mieux

Sur ce point, les résultats divergent. Les valeurs sont arrondies ici ; les chiffres exacts sont dans les fiches.

| Apport testé | Effet mesuré | Source |
|---|---|---|
| Documentation ajoutée à chaque appel | GPT-4o : API rares de 39 % à 48 %, mais API fréquentes de 94 % à 55 % | CloudAPIBench[^jain] |
| Documentation ajoutée seulement en cas de doute | GPT-4o : 55 % sur les rares, 94 % sur les fréquentes | CloudAPIBench[^jain] |
| Documentation utile à la tâche | +7,0 points de tâches réussies, en moyenne | Agent-Diff[^pysklo] |
| Toute la documentation | +6,8 points de tâches réussies, en moyenne | Agent-Diff[^pysklo] |

Dans CloudAPIBench, une documentation parfois hors sujet détourne le modèle de ce qu'il savait déjà. Dans Agent-Diff, tout donner ne pénalise presque pas la réussite. Nous y voyons une raison possible : le premier test juge un appel unique, alors que l'agent du second peut lire l'erreur et recommencer. Pouvoir se corriger compterait donc autant que la documentation, ce que la section 2 examine.

### Limites

- **« Valide » ne veut pas dire « juste ».** CloudAPIBench vérifie le nom et les paramètres de l'appel, sans contacter le service. Dans notre projet, fermer la mauvaise rue serait un appel valide.
- **Un généraliste n'est pas nul.** Sans documentation, le meilleur modèle d'Agent-Diff réussit 76 % des tâches en explorant l'API. Le problème est la fiabilité : une tâche sur quatre échoue encore.
- **Notre cas est mixte.** SUMO est un logiciel public et documenté : un LLM en connaît peut-être déjà une partie. En revanche, il ne peut pas connaître les outils que nous écrirons. C'est une hypothèse, que le test sans spécialisation permettra de vérifier.
- **La portée est incertaine.** Agent-Diff est une prépublication. Ses fonctions « Hub » peuvent être plus difficiles, et pas seulement plus récentes. Aucune des deux études ne porte sur un simulateur : les appliquer à notre cas est une extrapolation.

### Conséquence pour le prototype

Il faut d'abord mesurer le modèle **sans** spécialisation, avec seulement le nom des outils, puis ajouter un apport à la fois et calculer son gain :

$$
\Delta = R_{\text{avec l'apport}} - R_{\text{sans l'apport}}
$$

où \(R\) est le pourcentage de tâches réussies sur la même liste de tâches. Si \(\Delta\) est trop faible pour être distingué du hasard, on retire l'apport.

Le premier apport à tester est la spécification des fonctions (noms et paramètres), parce qu'elle coûte peu. Dans CloudAPIBench, elle fait presque aussi bien que la documentation complète (87 % contre 89 % d'appels valides) avec treize fois moins de texte. Ce résultat porte sur un petit modèle, StarCoder2-3B, et suppose que la bonne page est toujours trouvée. La section 2 montre qu'il ne suffit pas dès que l'on juge la tâche entière.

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

SUMO-MCP[^ye] va dans le même sens sur notre simulateur. Avec des outils dédiés, l'agent fait en moyenne 5 appels, contre 13 environ en ligne de commande. Quand tous les outils sont chargés d'avance, les auteurs observent qu'il en oublie parfois. Mais cet essai est mince : cinq zones urbaines, sans taux de réussite publié.

### Faut-il tout décrire ?

Hasan et al.[^hasan] font réécrire par un LLM les descriptions d'outils d'un benchmark. Sur 24 couples modèle-domaine, 13 progressent et 4 reculent. Le nombre d'étapes augmente de 67 % (médiane).

- **Accord avec SWE-agent : les exemples sont secondaires.** Les retirer des descriptions ne dégrade pas les résultats de façon statistiquement établie. Dans SWE-agent, la démonstration rapporte 3,7 points avec un simple terminal, mais 1,7 avec la bonne interface. L'exemple semble donc compenser en partie une interface difficile.
- **Nuance avec la section 1 : les paramètres ne suffisent pas.** Dans CloudAPIBench[^jain], la spécification suffisait presque pour un appel *valide*. Pour réussir une *tâche* de finance (GPT-4.1), but et paramètres donnent 40,0 %, comme les descriptions d'origine ; but et consignes d'usage donnent 67,5 %. Ce n'est pas une règle : en navigation, la description complète gagne (31,0 % contre 20,0 %).

### Un essai sur SUMO : l'erreur que l'agent n'aurait pas vue

Nous avons fermé une rue dans une petite ville fictive en grille, avec 1 200 trajets (script `src/essai_sumo.py`).

| Méthode | Durée moyenne avant | Après | Ce qu'on en conclurait |
|---|---|---|---|
| Rue supprimée du réseau | 75,8 s | 71,5 s | Fermer la rue fluidifie le trafic |
| Mêmes trajets, rue évitée (5 tirages) | 73,9 à 77,0 s | 75,3 à 77,8 s | Les trajets s'allongent de 0,7 à 1,5 s |

La première conclusion est fausse. Sur les 1 200 trajets, 84 partaient de la rue supprimée ou y arrivaient : SUMO les a tronqués, et leur durée moyenne est passée de 73 à 11 s. Celle des 1 116 autres n'a pas bougé. SUMO le signale par des avertissements, mais notre premier script les masquait.

Un agent qui ne reçoit que la moyenne annoncerait donc l'inverse de la réalité, sans avoir commis d'erreur d'appel. Cela rejoint SWE-agent sur un point : **la qualité du retour compte autant que celle de l'outil**. L'essai reste modeste : une ville inventée, une seule rue, aucun LLM.

### Limites

- **Un chiffre à prendre avec prudence.** Hasan et al. annoncent un gain médian de 5,85 points. En reprenant leur tableau 7, nous trouvons 2,57 points sur les 23 couples mesurés, sans retrouver leur mode de calcul. De plus, pour trois modèles sur quatre, le score de départ vient d'une autre étude.
- **L'effet du prompt système reste inconnu.** Aucune de ces trois études ne mesure son effet seul.
- **Le transfert reste à prouver.** SWE-agent porte sur du code et des modèles de 2024. Les deux autres sources sont des prépublications.
- **Une bonne interface n'empêche pas une mauvaise explication.** Aucune de ces études ne vérifie si le texte final est fidèle aux chiffres du simulateur.

### Conséquence pour le prototype

Nous proposons une seule action, `tester_fermeture(rue)`. Elle simule avant et après avec les mêmes trajets, puis renvoie quelques indicateurs et les avertissements de SUMO. L'agent n'a plus à penser lui-même à la règle des trajets identiques : l'outil l'impose.

```text
Description : compare le trafic avant et après la fermeture d'une rue.
Quand l'utiliser : pour une question « et si on fermait... ».
Consigne : une seule rue par appel.
Limite : trafic synthétique ; donne une tendance, pas une prévision.
Résultat : durée moyenne avant et après, trajets comparés, trajets écartés, avertissements.
Erreur renvoyée : « Rue inconnue. Noms proches : ... Demander à l'utilisateur. »
```

Ce choix a un prix : l'agent ne saura répondre qu'à cette famille de questions. Nous préférons commencer par une action fiable, puis en ajouter.

Pour mesurer chaque apport, quatre versions seraient comparées :

| Version | Ce que reçoit l'agent |
|---|---|
| 0 | Le nom de l'outil |
| 1 | + les paramètres |
| 2 | + le but et les consignes d'usage |
| 3 | + le garde-fou et les avertissements |

Attention à la taille du test : avec 20 tâches, une seule réussite de plus vaut 5 points. Un effet de 3 points, comme celui du garde-fou de SWE-agent, y serait invisible.

## 3. Spécialiser par les connaissances ou par l'entraînement

### Réponse courte

Quand l'interface est soignée, il reste deux leviers : donner de la documentation au moment de la question, ou modifier le modèle. Nous défendons un ordre : **la documentation d'abord, entière si elle est courte, cherchée si elle est longue ; l'entraînement en dernier**. Une page se corrige tout de suite, alors qu'un entraînement demande des centaines d'exemples que nous n'avons pas.

### Deux leviers

**Le RAG** (*retrieval-augmented generation*, génération augmentée par la recherche)[^lewis] cherche les passages utiles dans une base de textes, puis les ajoute à la question. Changer la base suffit à mettre à jour les réponses, sans toucher au modèle.

**L'ajustement** (*fine-tuning*) poursuit l'entraînement du modèle sur des exemples du service. **LoRA**[^hu] en réduit le coût : les poids d'origine \(W\) sont gelés et l'on apprend seulement une petite correction.

$$
W' = W + BA
$$

\(W\) a \(d\) lignes et \(k\) colonnes, \(B\) est de taille \(d \times r\) et \(A\) de taille \(r \times k\). On apprend donc \(r(d+k)\) nombres au lieu de \(d \times k\). Par exemple, avec \(d = k = 4096\) et \(r = 8\), cela fait 256 fois moins de nombres (notre calcul).

### Trois études, pas de gagnant unique

| Étude | Ce qui est testé | Sans aide | Avec des textes fournis | Avec entraînement |
|---|---|---|---|---|
| Ovadia et al.[^ovadia], Mistral 7B | Connaître des faits récents | 48 % | **88 %** | 59 % |
| Gorilla[^patil], TensorFlow Hub | Écrire le bon appel d'API | 42 % (GPT-3.5) | 54 % avec un moteur de recherche simple, **95 %** si la bonne page est garantie (GPT-3.5) | 84 % (LLaMA-7B ajusté) |
| Ibrahim et al.[^ibrahim], Qwen 14B | Enchaîner des actions dans une maison simulée | 80 % | 82 % (conseils tirés d'échecs) | **91 %** (LoRA, à partir des conseils) |
| Ibrahim et al.[^ibrahim], Qwen 14B | Acheter le bon produit sur un site fictif | 39 % | 44 % | 44 % |

Ces résultats se contredisent moins qu'il n'y paraît.

- **S'il manque une information, il faut la fournir.** C'est le résultat le plus net des trois études.
- **S'il manque un savoir-faire, l'entraînement peut aider, sans garantie.** Il gagne dans la maison simulée, mais n'apporte rien de plus que les conseils sur le site d'achats.
- **Le point faible du RAG est la recherche.** Avec la bonne page, GPT-3.5 sans ajustement (95 %) égale Gorilla (94 %) : l'avance de l'entraînement semble venir surtout des erreurs du moteur. La bonne page ne garantit pourtant rien, car GPT-4 n'atteint que 56 % dans les mêmes conditions.

### Que mettre dans la documentation ?

Chen et al.[^chen] fournissent à des LLM la documentation de bibliothèques Python peu connues. Le taux de réussite augmente de 83 à 220 % en valeur relative. Mais **le document fourni contient la solution de l'exercice**, un choix assumé pour mesurer un maximum. Les auteurs refont donc le test avec un exemple différent de l'exercice (une seule bibliothèque, notre moyenne sur leurs quatre modèles principaux) :

| Sans documentation | Documentation complète | Documentation sans les exemples |
|---|---|---|
| 46 % | 74 % | **81 %** |

Les modèles recopient souvent l'exemple au lieu de l'adapter. Cela rejoint la section 2 : les exemples sont secondaires, et un exemple mal choisi nuit. Le seul modèle de raisonnement testé fait exception (85 % avec exemples, 83 % sans).

### Limites

- **Modèles anciens.** GPT-3.5, LLaMA et Mistral 7B datent de 2023 au plus tard. Le classement peut changer avec un modèle récent.
- **Tests favorables à une méthode.** Ovadia et al. tirent leurs questions des textes fournis, ce qui avantage le RAG. Gorilla ne dit pas que les API testées sont nouvelles : le modèle ajusté les a sans doute déjà vues.
- **Une source fragile.** Ibrahim et al. ne font qu'une exécution par test. Pour leur petit modèle sur le site d'achats, une moyenne ne correspond pas au détail publié (22,5 % annoncés, 35 % recalculés) ; nous ne l'utilisons pas.
- **Rien sur notre question centrale.** Aucune étude ne porte sur un simulateur, ni ne vérifie que l'explication finale est fidèle aux chiffres.

### Conséquence pour le prototype

| Situation | Choix |
|---|---|
| La documentation tient dans la consigne | La donner entière : aucun risque de mauvaise page, et tout donner ne pénalisait presque pas Agent-Diff[^pysklo] |
| Elle est trop longue ou change souvent | RAG, en mesurant d'abord si la bonne page est trouvée |
| L'agent a l'information, mais répète la même erreur de comportement | LoRA, avec un modèle ouvert et des centaines d'essais réussis |

Avec un seul outil, Maire de Lille est dans le premier cas. Nous proposons une **version 4**, à la suite de celles de la section 2 : une fiche d'une page, donnée entière, qui explique chaque indicateur, ce que signifie un trajet écarté et ce que l'on ne peut pas conclure. Le RAG deviendrait utile si l'agent devait répondre sur tout SUMO.

Nous écartons l'entraînement au semestre 2 : Gorilla utilise 16 450 exemples, Ibrahim et al. 1 200 essais par environnement et une carte graphique de 80 Go. C'est hors de portée en 40 h.

L'étude de Chen et al. donne enfin une règle pour nos tests : **aucune question ne doit reprendre un exemple de la fiche**, sinon on mesure la copie et non la compétence.

[^qu]: C. Qu et al., *Tool Learning with Large Language Models: A Survey*, Frontiers of Computer Science, 2025, [arXiv:2405.17935](https://arxiv.org/abs/2405.17935). Article de revue. [Fiche](../../bibliographie/revue-apprentissage-outils.md).
[^wang]: L. Wang et al., *A Survey on Large Language Model based Autonomous Agents*, Frontiers of Computer Science, 2024, [arXiv:2308.11432](https://arxiv.org/abs/2308.11432). Article de revue. [Fiche](../../bibliographie/revue-agents-llm.md).
[^jain]: N. Jain et al., *On Mitigating Code LLM Hallucinations with API Documentation*, ICSE 2025 (volet *Software Engineering in Practice*), [arXiv:2407.09726](https://arxiv.org/abs/2407.09726). Auteurs en partie liés à Amazon, dont les API font partie du test. [Fiche](../../bibliographie/cloudapibench.md).
[^pysklo]: H. M. Pysklo, A. Zhuravel et P. D. Watson, *Agent-Diff: Benchmarking LLM Agents on Enterprise API Tasks via Code Execution with State-Diff-Based Evaluation*, 2026, [arXiv:2602.11224](https://arxiv.org/abs/2602.11224). Prépublication (version 3). [Fiche](../../bibliographie/agent-diff.md).
[^yang]: J. Yang et al., *SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering*, NeurIPS 2024, [arXiv:2405.15793](https://arxiv.org/abs/2405.15793). [Fiche](../../bibliographie/swe-agent.md).
[^ye]: C. Ye et al., *SUMO-MCP: Leveraging the Model Context Protocol for Autonomous Traffic Simulation and Optimization*, 2025, [arXiv:2506.03548](https://arxiv.org/abs/2506.03548). Prépublication. [Fiche](../../bibliographie/sumo-mcp.md).
[^hasan]: M. M. Hasan et al., *Model Context Protocol (MCP) Tool Descriptions Are Smelly! Towards Improving AI Agent Efficiency with Augmented MCP Tool Descriptions*, 2026, [arXiv:2602.14878](https://arxiv.org/abs/2602.14878). Prépublication (version 3). [Fiche](../../bibliographie/descriptions-outils-mcp.md).
[^lewis]: P. Lewis et al., *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*, NeurIPS 2020, [arXiv:2005.11401](https://arxiv.org/abs/2005.11401). [Fiche](../../bibliographie/rag.md).
[^hu]: E. J. Hu et al., *LoRA: Low-Rank Adaptation of Large Language Models*, ICLR 2022, [arXiv:2106.09685](https://arxiv.org/abs/2106.09685). Auteurs de Microsoft. [Fiche](../../bibliographie/lora.md).
[^ovadia]: O. Ovadia et al., *Fine-Tuning or Retrieval? Comparing Knowledge Injection in LLMs*, EMNLP 2024, [arXiv:2312.05934](https://arxiv.org/abs/2312.05934). Auteurs de Microsoft. [Fiche](../../bibliographie/ajustement-ou-recherche.md).
[^patil]: S. G. Patil et al., *Gorilla: Large Language Model Connected with Massive APIs*, NeurIPS 2024, [arXiv:2305.15334](https://arxiv.org/abs/2305.15334). [Fiche](../../bibliographie/gorilla.md).
[^ibrahim]: H. Ibrahim, N. Rozanov et M. Rei, *Fine-tuning with RAG for Improving LLM Learning of New Skills*, 2025, [arXiv:2510.01375](https://arxiv.org/abs/2510.01375). Prépublication soumise à ICLR 2026. [Fiche](../../bibliographie/rag-vers-lora.md).
[^chen]: J. Chen et al., *When LLMs Meet API Documentation: Can Retrieval Augmentation Aid Code Generation Just as It Helps Developers?*, 2025, [arXiv:2503.15231](https://arxiv.org/abs/2503.15231). Prépublication. [Fiche](../../bibliographie/documentation-api-rag.md).
