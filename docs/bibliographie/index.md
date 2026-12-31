# Bibliographie

Une fiche de lecture par source (article, documentation, dépôt de code). Le modèle est dans [Modèle de fiche de lecture](fiche-modele.md).

## Connecter

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Hou et al., panorama et sécurité de MCP (2025) ; Maloyan et Namiot, failles de MCP (2026) | Articles | Antonin | [Fiche](MCP.md) |

## Communiquer

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Communauté A2A, documentation officielle, version 1.0 (2026) | Documentation | Lamia | [Fiche](a2a.md) |
| Habler et al., sécurité d'A2A (2025) | Prépublication | Lamia | [Fiche](a2a-securite.md) |

## Spécialiser : pourquoi

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Jain et al., *CloudAPIBench* (ICSE 2025) | Article | Jad (en cours) | [Fiche](cloudapibench.md) |
| Pysklo et al., *Agent-Diff* (2026) | Prépublication | Jad (en cours) | [Fiche](agent-diff.md) |
| Wang et al., agents autonomes à base de LLM (2024) | Article de revue | Jad (en cours) | [Fiche](revue-agents-llm.md) |
| Qu et al., apprentissage d'outils (2025) | Article de revue | Jad (en cours) | [Fiche](revue-apprentissage-outils.md) |

## Spécialiser : instructions et outils

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Yang et al., *SWE-agent* (NeurIPS 2024) | Article | Jad | [Fiche](swe-agent.md) |
| Hasan et al., descriptions d'outils MCP (2026) | Prépublication | Jad (en cours) | [Fiche](descriptions-outils-mcp.md) |
| Ye et al., *SUMO-MCP* (2025) | Prépublication | Jad | [Fiche](sumo-mcp.md) |

## Spécialiser : documentation ou entraînement

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Lewis et al., *RAG* (NeurIPS 2020) | Article | Jad (en cours) | [Fiche](rag.md) |
| Hu et al., *LoRA* (ICLR 2022) | Article | Jad (en cours) | [Fiche](lora.md) |
| Patil et al., *Gorilla* (NeurIPS 2024) | Article | Jad (en cours) | [Fiche](gorilla.md) |
| Ovadia et al., ajustement ou recherche (EMNLP 2024) | Article | Jad (en cours) | [Fiche](ajustement-ou-recherche.md) |
| Chen et al., documentation d'API et RAG (2025) | Prépublication | Jad (en cours) | [Fiche](documentation-api-rag.md) |
| Ibrahim et al., du RAG à LoRA (2025) | Prépublication | Jad (en cours) | [Fiche](rag-vers-lora.md) |

## Spécialiser : boucle et modèle

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Yao et al., *ReAct* (ICLR 2023) | Article | Jad (en cours) | [Fiche](react.md) |
| Huang et al., auto-correction (ICLR 2024) | Article | Jad (en cours) | [Fiche](auto-correction.md) |
| Karmakar et Chatterjee, *AgentFloor* (2026) | Prépublication | Jad (en cours) | [Fiche](agentfloor.md) |
| Wang et Brorsson, petits modèles en agents (ACL 2026) | Article | Jad (en cours) | [Fiche](petits-modeles-agents.md) |
| Jeong et al., *AgentSUMO* (2025) | Prépublication | Jad | [Fiche](agentsumo.md) |
| LangGraph, smolagents, OpenAI Agents SDK | Documentation | Jad (en cours) | [Fiche](outils-boucle-agent.md) |

## Évaluer

| Source | Type | Lu par | Fiche |
|---|---|---|---|
| Yao et al., *τ-bench* (ICLR 2025) | Article | Jad (en cours) | [Fiche](tau-bench.md) |
| Rabanser et al., fiabilité des agents (ICML 2026) | Article | Jad (en cours) | [Fiche](fiabilite-agents.md) |
| Zheng et al., LLM juge (NeurIPS 2023) | Article | Jad (en cours) | [Fiche](llm-juge.md) |
| Sethi et al., invention après un échec d'outil (2026) | Prépublication | Jad (en cours) | [Fiche](invention-apres-echec.md) |

## À lire

Sources déjà citées dans la fiche du sujet, à lire en priorité : MCP (Model Context Protocol), A2A (Agent2Agent), DDS (Data Distribution Service).

## Méthode de recherche (parties « Spécialiser » et « Évaluer »)

- **Recherche** : premier passage le 27 décembre 2026 avec un moteur de recherche web, puis lecture sur arXiv. Google Scholar, ACM et IEEE restent à interroger. Autre passage le 29 décembre pour la section 3 (*RAG versus fine-tuning*, *API documentation retrieval*, *LoRA agent*), puis le 30 décembre pour la section 4 (*small language models agents tool use*, *self-correction*, documentations officielles) et le 31 décembre pour l'évaluation (*agent reliability*, *LLM as a judge*, *faithfulness to tool output*).
- **Mots-clés** : *tool learning survey*, *API hallucination documentation*, *function calling benchmark*, *LLM agents enterprise API*, *LLM-based autonomous agents survey*.
- **Critères** : article évalué par les pairs, documentation officielle ou dépôt reconnu ; au moins une source de 2025-2026 ; chiffres vérifiables dans le texte. Prépublications et liens avec un vendeur sont signalés.
