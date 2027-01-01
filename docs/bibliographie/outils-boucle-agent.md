# Outils logiciels pour la boucle d'un agent

## Référence

- LangGraph et LangChain : [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents), [Agents](https://docs.langchain.com/oss/python/langchain/agents), [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api)
- smolagents (Hugging Face) : [What are agents?](https://huggingface.co/docs/smolagents/conceptual_guides/intro_agents), [Guided tour](https://huggingface.co/docs/smolagents/guided_tour)
- OpenAI Agents SDK : [Running agents](https://openai.github.io/openai-agents-python/running_agents/), [Models](https://openai.github.io/openai-agents-python/models/)
- Consultées le 30 décembre 2026
- Type : documentation officielle, écrite par les éditeurs des outils
- Responsable : Jad

## Résumé en quelques lignes

Les trois outils fournissent la même boucle : appeler le modèle, exécuter les outils demandés, renvoyer le résultat, recommencer. Ils diffèrent par leur esprit.

| Outil | Esprit | Modèles possibles |
|---|---|---|
| LangGraph | On dessine soi-même les étapes ; LangChain fournit un agent prêt à l'emploi par-dessus | Selon le connecteur installé |
| smolagents | Petite bibliothèque ; l'agent écrit du code (`CodeAgent`) ou de simples appels (`ToolCallingAgent`) | Locaux ou distants |
| OpenAI Agents SDK | Peu de notions, réglé d'abord pour les modèles d'OpenAI | Autres fournisseurs par des adaptateurs |

LangGraph distingue le *workflow*, dont le chemin est fixé dans le code, de l'agent, qui choisit son chemin. smolagents conseille de tout programmer si un chemin fixe suffit.

## Notre essai

Un outil échoue toujours. Un faux modèle, écrit à la main, répète le même appel. La limite est fixée à trois étapes. Aucun LLM n'est utilisé.

- **smolagents 1.26.2** (script `src/essai_boucle.py`) : le message d'erreur est transmis au modèle. À la limite, la bibliothèque lui demande quand même de répondre. Le programme affiche « La fermeture fluidifie le trafic. | max_steps_error », alors qu'aucune simulation n'a eu lieu.
- **OpenAI Agents SDK 0.30.0** (script `src/essai_boucle_openai.py`) : le modèle reçoit seulement « An error occurred while running the tool. ». À la limite, l'erreur `MaxTurnsExceeded` arrête le programme.
- **LangChain 1.7.1** : la limite de 9 999 étapes est lue dans la documentation et dans le code. Son arrêt n'a pas été testé.

## Ce que j'en retiens pour le sujet

- La limite d'étapes et la gestion des erreurs doivent être réglées à la main.
- Avec smolagents, il faut lire l'état final (`state`) avant d'afficher une réponse.

## Limites, points critiques

- Les éditeurs décrivent leur propre produit. Aucune comparaison indépendante n'a été trouvée.
- Ces outils changent vite : il faudra noter la version utilisée.
- L'essai porte sur un seul cas d'échec, avec les réglages par défaut.

## Lien avec les questions de recherche

Question 3 (spécialiser) : mise en œuvre de la boucle. Le branchement par MCP relève de la partie « Connecter ».
