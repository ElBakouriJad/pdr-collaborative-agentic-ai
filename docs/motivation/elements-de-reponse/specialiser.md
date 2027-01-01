# Spécialiser un agent sur un service

**Question traitée** : comment rendre un LLM compétent sur un service précis ?

Un LLM, c'est-à-dire un grand modèle de langage, sait répondre à des questions très variées, mais cela ne suffit pas pour utiliser correctement un logiciel qu'il connaît mal. Cette page cherche donc ce qu'il faut lui apporter pour qu'il devienne fiable sur un service donné. La façon de mesurer cette fiabilité est traitée dans la page [Évaluer un agent spécialisé](evaluer.md), tandis que la connexion technique et le dialogue avec d'autres agents relèvent des deux autres parties du groupe.

Pour garder un exemple concret, nous nous appuyons tout au long de la page sur notre projet, Maire de Lille : un agent à qui l'on demande « et si on fermait cette rue aux voitures ? », qui lance une simulation de trafic, compare la situation avant et après, puis explique le résultat. Cet agent sera développé au semestre 2.

![De la question de l'utilisateur à la réponse vérifiée](../../images/chaine-maire-de-lille.svg)

*Figure 1 – De la question de l'utilisateur à la réponse vérifiée*

La page est organisée en cinq parties. La première explique le choix du simulateur. La deuxième montre pourquoi un LLM généraliste ne suffit pas. Les trois suivantes passent en revue ce que l'on peut améliorer : l'interface de l'agent, ses connaissances, puis sa boucle de travail et le modèle lui-même.

## 1. Le service choisi : le simulateur SUMO

Le sujet demande de construire un agent autour d'une solution existante. Il fallait donc un logiciel utile, assez difficile à prendre en main pour qu'un agent apporte quelque chose, et dont les résultats puissent être vérifiés. SUMO (*Simulation of Urban MObility*) répond à ces trois attentes. C'est un simulateur de trafic libre, développé principalement par le centre aérospatial allemand (DLR), qui représente chaque véhicule individuellement[^lopez].

Ce choix s'appuie sur une comparaison menée en partie à IMT Nord Europe, dont l'un des auteurs, Guillaume Lozenguez, encadre notre projet. Diallo et al.[^diallo] y notent cinq simulateurs selon cinq catégories de critères, pondérées selon les besoins du modélisateur.

| Simulateur | Note pondérée |
|---|---|
| **SUMO** | **8,48** |
| MATSim | 8,05 |
| Aimsun Next | 7,48 |
| PTV Vissim | 7,48 |
| GAMA | 6,90 |

SUMO arrive en tête, mais il ne faut pas lire ce classement trop vite. Les auteurs retiennent finalement MATSim pour leur propre étude, qui porte sur des déplacements combinant plusieurs moyens de transport à grande échelle. Notre besoin est différent : fermer une rue et observer l'effet sur les voitures d'un quartier. Or MATSim travaille à un niveau trop abstrait pour simuler les interactions fines entre usagers, alors que SUMO est conçu pour cette échelle. Les notes dépendent aussi des poids choisis par les auteurs et datent de 2021.

Trois raisons pratiques complètent ce choix :

- SUMO s'utilise en ligne de commande, ce qui permet à un programme, donc à un agent, de le piloter
- il importe directement un réseau routier depuis OpenStreetMap[^osm], ce qui rendra possible le travail sur un vrai quartier de Lille
- il enregistre la durée de chaque trajet[^lopez], ce qui permet de contrôler les nombres cités par l'agent

Ce choix a une limite importante. OpenStreetMap fournit les rues, mais pas les déplacements des habitants, que SUMO demande de décrire séparément. Notre trafic sera donc artificiel, et l'agent devra parler de tendances, jamais de prévisions pour Lille.

## 2. Pourquoi un LLM généraliste ne suffit pas

### 2.1 Quelques définitions

| Terme | Sens retenu ici | Dans Maire de Lille |
|---|---|---|
| **LLM** | Modèle entraîné sur de très grands volumes de texte, qui produit du texte à partir d'un texte d'entrée | Le modèle qui lit la question |
| **Outil** | Moyen externe qui étend ce que peut faire le LLM ; chaque API compte comme un outil[^qu] | L'action qui compare le trafic avec et sans une rue |
| **Agent** | Système placé dans un environnement, qui le perçoit et agit sur lui[^wang] ; ici, un LLM qui choisit et appelle des outils | Le LLM, ses outils et la boucle qui les relie |
| **Spécialisation** | Tout apport qui améliore les résultats de l'agent sur un service, avec ou sans modification du modèle | Lui apprendre que les trajets comparés doivent être identiques |

### 2.2 Tout dépend de ce que le modèle a déjà rencontré

Pour Wang et al.[^wang], les connaissances acquises pendant l'entraînement permettent déjà à un agent d'agir de façon informée, sans formation propre au domaine. Deux études montrent que cette idée n'est vraie que pour les services connus.

CloudAPIBench[^jain] demande à des modèles d'écrire des appels à des services de cloud. GPT-4o produit 94 % d'appels valides sur les fonctions fréquentes dans le code public, mais seulement 39 % sur les fonctions rares. Agent-Diff[^pysklo] observe le même phénomène avec la date : sur le service Box, la documentation fait gagner 19,0 points de score sur des fonctions sorties en juillet 2025, après l'entraînement de la plupart des modèles testés, contre 3,4 points sur les autres.

Les deux études ne mesurent pas la même chose, mais elles vont dans le même sens : l'aide sert surtout là où le modèle n'a pas pu apprendre.

### 2.3 Donner plus d'informations n'aide pas toujours

On pourrait alors penser qu'il suffit de fournir toute la documentation. En pratique, c'est plus compliqué.

| Ce que l'on ajoute | Effet mesuré | Source |
|---|---|---|
| Documentation à chaque appel | Fonctions rares : de 39 à 48 % ; fonctions fréquentes : de 94 à 55 % | CloudAPIBench[^jain] |
| Documentation seulement en cas de doute | 55 % sur les rares, 94 % sur les fréquentes | CloudAPIBench[^jain] |
| Documentation utile à la tâche | +7,0 points de tâches réussies | Agent-Diff[^pysklo] |
| Toute la documentation | +6,8 points de tâches réussies | Agent-Diff[^pysklo] |

Dans CloudAPIBench, une documentation parfois hors sujet fait oublier au modèle ce qu'il savait déjà. Dans Agent-Diff, tout donner ne gêne presque pas. Cette différence peut venir du type de test : le premier juge un appel unique, alors que l'agent du second peut lire son erreur et recommencer. Pouvoir se corriger semble donc compter autant que la documentation elle-même.

### 2.4 Ce que cela change pour notre agent

SUMO est un cas intermédiaire. C'est un logiciel public et documenté, donc un LLM en connaît sans doute une partie, mais il ne peut pas connaître les outils que nous allons écrire. Il faut commencer par mesurer le modèle sans aucune aide, puis ajouter un apport à la fois et calculer son gain :

$$
\Delta = R_{\text{avec l'apport}} - R_{\text{sans l'apport}}
$$

où $R$ est le pourcentage de tâches réussies sur la même liste de tâches. Un apport dont le gain $\Delta$ ne se distingue pas du hasard sera retiré.

Ces résultats ont aussi leurs limites. CloudAPIBench vérifie le nom et les paramètres d'un appel sans contacter le service : pour nous, fermer la mauvaise rue serait un appel parfaitement valide. Agent-Diff est une prépublication, et ses fonctions récentes sont peut-être aussi plus difficiles. Enfin, un modèle sans aide n'est pas nul, puisque le meilleur d'Agent-Diff réussit 76 % des tâches en explorant seul. Le vrai problème est la fiabilité : une tâche sur quatre échoue encore.

## 3. Soigner l'interface de l'agent

### 3.1 Une interface simple change les résultats

La première façon de spécialiser un agent ne touche pas au modèle. Elle consiste à travailler ce qu'il lit et ce qu'il peut faire, ce que Yang et al.[^yang] appellent l'**interface agent-ordinateur**. Leur agent, SWE-agent, corrige des programmes. En gardant le même modèle et en modifiant un seul élément à la fois, ils montrent que chaque détail compte. La version complète résout 18,0 % des 300 tâches.

| Modification | Tâches résolues |
|---|---|
| Sans la commande d'édition dédiée | 10,3 % |
| Fichier affiché en entier, au lieu de 100 lignes | 12,7 % |
| Sans le garde-fou qui refuse une modification fautive | 15,0 % |
| Sans l'exemple d'une tâche réussie | 16,3 % |

Un mauvais outil peut même être pire que rien : une recherche qui montre les résultats un par un donne 12,0 %, contre 15,7 % sans aucun outil de recherche.

SUMO-MCP[^ye] confirme cette idée sur notre simulateur. Avec des outils dédiés, l'agent fait en moyenne 5 appels, contre environ 13 en ligne de commande. L'essai reste mince, avec cinq zones urbaines et aucun taux de réussite publié.

### 3.2 Bien décrire les outils

Le LLM choisit un outil en lisant sa description. Hasan et al.[^hasan] ont donc fait compléter les descriptions d'outils d'un benchmark, c'est-à-dire d'un jeu de tests de référence. Sur 24 combinaisons de modèle et de domaine, 13 progressent et 4 reculent, au prix d'un nombre d'étapes en hausse de 67 % (médiane).

Deux enseignements ressortent. D'abord, les exemples sont secondaires : les retirer ne dégrade pas les résultats de façon établie, ce qui rejoint SWE-agent, où l'exemple rapporte 3,7 points avec un simple terminal, mais seulement 1,7 avec une bonne interface. Ensuite, décrire les paramètres ne suffit pas. Sur des tâches de finance avec GPT-4.1, le but et les paramètres donnent 40,0 % de réussite, contre 67,5 % avec le but et les consignes d'usage. Ce n'est pas une règle générale, car en navigation c'est la description complète qui l'emporte (31,0 % contre 20,0 %).

Un chiffre de cette étude demande de la prudence. Les auteurs annoncent un gain médian de 5,85 points, alors que nous trouvons 2,57 points en reprenant leur tableau 7, sans avoir pu expliquer l'écart.

### 3.3 Un essai sur SUMO

Pour voir ce que cela donne sur notre simulateur, nous avons fermé une rue dans une petite ville fictive en grille, avec 1 200 trajets (script [essai_sumo.py](https://github.com/ElBakouriJad/pdr-collaborative-agentic-ai/blob/main/src/essai_sumo.py)).

![Deux façons de comparer la fermeture d'une rue](../../images/essai-sumo.svg)

*Figure 2 – Deux façons de comparer la fermeture d'une rue*

La première méthode, la plus naturelle, consiste à supprimer la rue puis à relancer la simulation. La durée moyenne passe alors de 75,8 à 71,5 s, comme si fermer une rue améliorait le trafic. Cette conclusion est fausse. Concrètement, 84 trajets partaient de la rue supprimée ou y arrivaient, et SUMO les a raccourcis : leur durée moyenne est passée de 73 à 11 s, tandis que celle des 1 116 autres n'a pas bougé. SUMO le signalait par des avertissements, mais notre premier script les masquait.

En comparant exactement les mêmes trajets, avec cinq tirages différents, les trajets s'allongent de 0,7 à 1,5 s. Un agent qui ne reçoit que la moyenne aurait donc annoncé l'inverse de la réalité, sans avoir commis la moindre erreur d'appel. C'est l'enseignement principal de cet essai : la qualité de ce que renvoie l'outil compte autant que l'outil lui-même. L'essai reste modeste, avec une ville inventée, une seule rue et aucun LLM.

### 3.4 L'outil que nous proposons

Nous retenons une seule action, `tester_fermeture(rue)`. Elle simule la situation avant et après avec les mêmes trajets, puis renvoie quelques indicateurs et les avertissements de SUMO. L'agent n'a plus besoin de penser à la règle des trajets identiques, puisque l'outil l'applique à sa place.

```text
Description : compare le trafic avant et après la fermeture d'une rue.
Quand l'utiliser : pour une question « et si on fermait... ».
Consigne : une seule rue par appel.
Limite : trafic synthétique ; donne une tendance, pas une prévision.
Résultat : durée moyenne avant et après, trajets comparés, trajets écartés, avertissements.
Erreur renvoyée : « Rue inconnue. Noms proches : ... Demander à l'utilisateur. »
```

Ce choix a un prix : l'agent ne saura répondre qu'à cette famille de questions. Il vaut mieux, selon nous, commencer par une action fiable et en ajouter ensuite. Pour mesurer ce que chaque élément apporte, plusieurs versions seront comparées, de la plus simple à la plus complète. La version 4 est expliquée dans la partie suivante.

![Les cinq versions de l'agent à comparer](../../images/versions-agent.svg)

*Figure 3 – Les cinq versions de l'agent à comparer*

Il faudra rester attentif à la taille du test. Avec 20 tâches, une seule réussite de plus vaut 5 points, donc un effet de 3 points comme celui du garde-fou de SWE-agent passerait inaperçu.

Deux questions restent ouvertes à ce stade. Aucune de ces études ne mesure l'effet de la consigne générale donnée au modèle (le *prompt système*), et aucune ne vérifie si le texte final est fidèle aux chiffres du simulateur.

## 4. Apporter des connaissances ou entraîner le modèle

### 4.1 Deux solutions différentes

Une fois l'interface soignée, il reste deux moyens d'améliorer l'agent. Le premier est de lui fournir de la documentation au moment de la question. Quand elle est trop longue, on utilise le **RAG** (*retrieval-augmented generation*)[^lewis] : un moteur cherche les passages utiles dans une base de textes et les ajoute à la question. Pour mettre l'agent à jour, il suffit alors de modifier la base.

Le second est l'**ajustement** (*fine-tuning*), qui poursuit l'entraînement du modèle sur des exemples du service. Cette opération est coûteuse, mais **LoRA**[^hu] la rend plus accessible. Les poids d'origine $W$ sont gelés et l'on apprend seulement une petite correction :

$$
W' = W + BA
$$

$W$ a $d$ lignes et $k$ colonnes, $B$ est de taille $d \times r$ et $A$ de taille $r \times k$. On apprend donc $r(d+k)$ nombres au lieu de $d \times k$. Avec $d = k = 4096$ et $r = 8$, cela représente 256 fois moins de nombres (notre calcul).

### 4.2 Ce que montrent trois études

| Étude | Ce qui est testé | Sans aide | Avec des textes fournis | Avec entraînement |
|---|---|---|---|---|
| Ovadia et al.[^ovadia], Mistral 7B | Connaître des faits récents | 48 % | **88 %** | 59 % |
| Gorilla[^patil], TensorFlow Hub | Écrire le bon appel d'API | 42 % (GPT-3.5) | 54 % avec un moteur simple, **95 %** avec la bonne page garantie (GPT-3.5) | 84 % (LLaMA-7B ajusté) |
| Ibrahim et al.[^ibrahim], Qwen 14B | Enchaîner des actions dans une maison simulée | 80 % | 82 % (conseils tirés d'échecs) | **91 %** (LoRA, à partir des conseils) |
| Ibrahim et al.[^ibrahim], Qwen 14B | Acheter le bon produit sur un site fictif | 39 % | 44 % | 44 % |

À première vue, ces résultats se contredisent. En réalité, les études ne testent pas la même chose. Les deux premières portent sur une **information** qui manque au modèle, un fait récent ou le bon appel d'une fonction : la fournir au bon moment est alors la solution la plus efficace. La troisième porte sur un **savoir-faire**, c'est-à-dire enchaîner correctement des actions. L'entraînement y gagne dans la maison simulée, mais pas sur le site d'achats, donc son intérêt n'est pas garanti.

Gorilla montre aussi le point faible du RAG. Avec un moteur de recherche simple, GPT-3.5 n'atteint que 54 %, alors qu'il monte à 95 % quand la bonne page est garantie. La difficulté est donc surtout de trouver la bonne page. Même dans ce cas, rien n'est acquis : GPT-4 plafonne à 56 % dans les mêmes conditions.

### 4.3 Que mettre dans la documentation ?

Chen et al.[^chen] fournissent à des LLM la documentation de bibliothèques Python peu connues, et le taux de réussite augmente de 83 à 220 % en valeur relative. Ce résultat impressionnant s'explique en partie par le test : le document fourni contient la solution de l'exercice. Les auteurs le signalent et refont l'expérience avec un exemple différent, sur une seule bibliothèque. En moyenne sur leurs quatre modèles principaux (notre calcul), on obtient :

| Sans documentation | Documentation complète | Documentation sans les exemples |
|---|---|---|
| 46 % | 74 % | **81 %** |

Les modèles ont tendance à recopier l'exemple au lieu de l'adapter. Un exemple mal choisi peut donc nuire, ce qui rejoint ce que nous avons vu sur les descriptions d'outils. Seul le modèle de raisonnement testé fait exception (85 % avec exemples, 83 % sans).

### 4.4 Notre choix

![Choisir entre la documentation et l'entraînement](../../images/documentation-ou-entrainement.svg)

*Figure 4 – Choisir entre la documentation et l'entraînement*

Avec un seul outil, Maire de Lille est dans le cas le plus simple : la documentation tient en une page et peut être donnée entière, sans risque de se tromper de passage. C'est la version 4 de la figure 3. Cette fiche expliquera chaque indicateur, ce que signifie un trajet écarté et ce que l'on ne peut pas conclure. Le RAG ne deviendrait utile que si l'agent devait répondre sur l'ensemble de SUMO.

L'entraînement est écarté pour le semestre 2. Gorilla utilise 16 450 exemples, et Ibrahim et al. 1 200 essais par environnement avec une carte graphique de 80 Go, ce qui est hors de portée en 40 h. L'étude de Chen et al. nous donne enfin une règle pour nos tests : aucune question ne devra reprendre un exemple de la fiche, sinon on mesurerait la copie et non la compétence.

Ces conclusions reposent sur des modèles qui datent de 2023 pour Ovadia et al. et Gorilla, et le classement pourrait changer avec des modèles récents. Les questions d'Ovadia et al. sont tirées des textes fournis, ce qui avantage le RAG. Quant à Ibrahim et al., ils ne font qu'une exécution par test, et une de leurs moyennes ne correspond pas au détail publié (22,5 % annoncés, 35 % recalculés), raison pour laquelle nous ne l'utilisons pas.

## 5. Organiser la boucle et choisir le modèle

### 5.1 Quand la boucle aide vraiment

Un agent ne répond pas en une seule fois : il agit, observe le résultat, puis recommence si besoin. **ReAct**[^yao] formalise cette boucle en trois temps : raisonner par écrit, agir avec un outil, observer. Huang et al.[^huang] testent une autre idée, demander au modèle de relire sa propre réponse sans information nouvelle.

| Test | Comparaison | Résultat |
|---|---|---|
| ReAct, maison simulée | Agir seulement → raisonner et agir | 45 → **71 %** (meilleur de six essais) |
| ReAct, achats en ligne | Agir seulement → raisonner et agir | 30 → **40 %** |
| ReAct, questions sur Wikipédia | Raisonner seulement → raisonner et agir | **29** → 27 % |
| Huang et al., calcul, GPT-4 | Réponse directe → deux relectures | **95,5** → 89,0 % |
| Huang et al., calcul, GPT-4 | Réponse directe → correction arrêtée dès que la réponse est juste | 95,5 → **97,5 %** |

La boucle n'est donc pas bonne en soi : elle aide quand l'environnement apprend quelque chose au modèle. Se relire sans information nouvelle peut même faire baisser les résultats. Notre essai sur SUMO montre où cela s'arrête. La fausse conclusion ne produisait aucune erreur, seulement des avertissements masqués, et si l'outil se tait, aucune boucle ne peut corriger l'agent.

### 5.2 Petit ou grand modèle ?

AgentFloor[^karmakar] compare 16 modèles ouverts et GPT-5 sur des tâches de plus en plus difficiles. Voici un extrait, en pourcentage de réussite :

| Tâche | Ministral 8B | Mistral Small 24B | Gemma 4 26B | GPT-5 |
|---|---|---|---|---|
| Un seul outil | 84 | 93 | 96 | 98 |
| Deux outils enchaînés | 84 | 16 | 72 | 82 |
| Suite à choisir selon le résultat | 56 | 8 | 59 | 51 |
| Plusieurs sources à recouper | 16 | 12 | 32 | 42 |

Avec un seul outil, l'écart entre les modèles est faible, et c'est justement notre cas. Avoir simplifié l'outil permet donc d'envisager un modèle plus modeste. La taille ne suffit pas pour choisir : Mistral Small, trois fois plus gros que Ministral, s'effondre dès qu'il faut enchaîner deux outils. Wang et Brorsson[^brorsson] apportent une nuance utile sur 27 petits modèles et des tâches de finance : avec des outils, la qualité monte, mais la part de réponses exploitables tombe de 99,7 à 79,9 %.

Pour comparer les coûts, AgentFloor rapporte le prix d'un essai à la proportion $p$ de tâches réussies :

$$
C_{\text{réussite}} = \frac{C_{\text{essai}}}{p}
$$

Gemma 4 revient à 0,0022 dollar par réussite sur une machine locale, contre 0,033 dollar pour GPT-5. À notre échelle, le prix pèsera peu, puisque 500 essais avec GPT-5 coûteraient environ 10 dollars (notre estimation). La mémoire de nos ordinateurs sera une contrainte plus forte.

### 5.3 Quel outil logiciel utiliser ?

Plusieurs bibliothèques proposent une boucle d'agent prête à l'emploi. Les documentations de LangGraph[^langgraph] et de smolagents[^smolagents] donnent d'ailleurs le même conseil : si le chemin est connu d'avance, un programme classique suffit. Faute d'étude qui les compare, nous avons testé un cas critique, celui d'un outil qui échoue toujours. Un faux modèle, qui répète le même appel, remplace ici le LLM (scripts [essai_boucle.py](https://github.com/ElBakouriJad/pdr-collaborative-agentic-ai/blob/main/src/essai_boucle.py) et [essai_boucle_openai.py](https://github.com/ElBakouriJad/pdr-collaborative-agentic-ai/blob/main/src/essai_boucle_openai.py)).

| Bibliothèque | Limite par défaut | Une fois la limite atteinte | Message d'erreur transmis au modèle |
|---|---|---|---|
| smolagents 1.26.2 | 20 étapes | **Demande quand même une réponse** | Oui, en entier |
| OpenAI Agents SDK[^openai] 0.30.0 | 10 tours | S'arrête avec une erreur | Non, message vague |
| LangChain[^langgraph] 1.7.1 | 9 999 étapes | S'arrête avec une erreur (documentation) | Non testé |

Le premier cas est dangereux pour nous : sans aucune simulation réussie, l'agent peut raconter un résultat inventé.

### 5.4 La boucle que nous proposons

![La boucle de l'agent et ses garde-fous](../../images/boucle-agent.svg)

*Figure 5 – La boucle de l'agent et ses garde-fous*

Le LLM garde les tâches où il est bon, comprendre la question et expliquer le résultat. Le reste est confié à un programme. Si le nom de la rue est ambigu, l'agent demande une précision, une idée déjà présente dans AgentSUMO[^jeong], qui fait confirmer son plan à l'utilisateur sans toutefois mesurer l'effet de cette étape. Si la simulation échoue, deux nouveaux essais sont permis, puis l'échec est déclaré. Enfin, chaque nombre du texte, écarts compris, doit figurer dans le résultat de l'outil.

Ce dernier contrôle remplace la relecture par le modèle, dont on a vu les limites. Il ne règle pas tout, car un texte peut citer les bons nombres et en tirer une mauvaise conclusion. C'est l'objet de la page [Évaluer un agent spécialisé](evaluer.md).

Pour la bibliothèque, nous retenons **smolagents**, avec son agent qui appelle les outils sans exécuter de code (`ToolCallingAgent`). Elle transmet les erreurs en entier et accepte des modèles locaux ou distants. Son défaut se corrige simplement, en fixant `max_steps` et en refusant toute réponse dont l'état est `max_steps_error`. C'est un choix pratique, et non un résultat démontré.

Pour ne changer qu'une chose à la fois, nous réglerons d'abord l'interface avec un seul modèle, de la version 0 à la version 4, avant de comparer un modèle ouvert et un grand modèle distant sur la meilleure version. Il faudra garder en tête que ReAct et Huang et al. utilisent des modèles de 2022 et 2023, et qu'AgentFloor est une prépublication avec cinq tâches par niveau et des outils fictifs.

[^lopez]: P. Alvarez Lopez et al., *Microscopic Traffic Simulation using SUMO*, IEEE ITSC 2018, p. 2575-2582, [doi:10.1109/ITSC.2018.8569938](https://doi.org/10.1109/ITSC.2018.8569938). Auteurs du simulateur. [Fiche](../../bibliographie/sumo.md).
[^diallo]: A. O. Diallo, G. Lozenguez, A. Doniec et R. Mandiau, *Comparative Evaluation of Road Traffic Simulators based on Modeler's Specifications: An Application to Intermodal Mobility Behaviors*, ICAART 2021, vol. 1, p. 265-272, [doi:10.5220/0010238302650272](https://doi.org/10.5220/0010238302650272). [Fiche](../../bibliographie/choix-simulateur.md).
[^osm]: Documentation de SUMO, *Networks/Import/OpenStreetMap*, consultée le 31 décembre 2026, [sumo.dlr.de](https://sumo.dlr.de/docs/Networks/Import/OpenStreetMap.html). [Fiche](../../bibliographie/sumo.md).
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
[^yao]: S. Yao et al., *ReAct: Synergizing Reasoning and Acting in Language Models*, ICLR 2023, [arXiv:2210.03629](https://arxiv.org/abs/2210.03629). [Fiche](../../bibliographie/react.md).
[^huang]: J. Huang et al., *Large Language Models Cannot Self-Correct Reasoning Yet*, ICLR 2024, [arXiv:2310.01798](https://arxiv.org/abs/2310.01798). Auteurs en partie de Google DeepMind. [Fiche](../../bibliographie/auto-correction.md).
[^karmakar]: R. Karmakar et J. Chatterjee, *AgentFloor: How Far Up the tool use Ladder Can Small Open-Weight Models Go?*, 2026, [arXiv:2605.00334](https://arxiv.org/abs/2605.00334). Prépublication. [Fiche](../../bibliographie/agentfloor.md).
[^brorsson]: X. Wang et M. Brorsson, *Rethinking Scale: Deployment Trade-offs of Small Language Models under Agent Paradigms*, ACL 2026 (volet industriel), [arXiv:2604.19299](https://arxiv.org/abs/2604.19299). [Fiche](../../bibliographie/petits-modeles-agents.md).
[^jeong]: M. Jeong, J. Chang et Y. Yoon, *AgentSUMO: An Agentic Framework for Interactive Simulation Scenario Generation in SUMO via Large Language Models*, 2025, [arXiv:2511.06804](https://arxiv.org/abs/2511.06804). Prépublication. [Fiche](../../bibliographie/agentsumo.md).
[^langgraph]: LangChain, *Workflows and agents*, documentation de LangGraph, consultée le 30 décembre 2026, [docs.langchain.com](https://docs.langchain.com/oss/python/langgraph/workflows-agents). Éditeur de l'outil. [Fiche](../../bibliographie/outils-boucle-agent.md).
[^smolagents]: Hugging Face, *What are agents?*, documentation de smolagents, consultée le 30 décembre 2026, [huggingface.co](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents). Éditeur de l'outil. [Fiche](../../bibliographie/outils-boucle-agent.md).
[^openai]: OpenAI, *Running agents*, documentation de l'Agents SDK, consultée le 30 décembre 2026, [openai.github.io](https://openai.github.io/openai-agents-python/running_agents/). Éditeur de l'outil. [Fiche](../../bibliographie/outils-boucle-agent.md).
