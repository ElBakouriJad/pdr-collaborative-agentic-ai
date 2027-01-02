# Bibliographie

Une fiche de lecture par source (article, documentation, dépôt de code). Le modèle est dans [Modèle de fiche de lecture](fiche-modele.md).

## Connecter

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Hou et al., panorama et sécurité de MCP (2025) ; Maloyan et Namiot, failles de MCP (2026) | Articles | Antonin | [Fiche](MCP.md) |

## Communiquer

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Communauté A2A, documentation officielle, version 1.0 (2026) | Documentation | Lamia | [Fiche](a2a.md) |
| Habler et al., sécurité d'A2A (2025) | Prépublication | Lamia | [Fiche](a2a-securite.md) |

## Spécialiser : le simulateur

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Diallo et al., comparaison de simulateurs de trafic (ICAART 2021) | Article | Jad | [Fiche](choix-simulateur.md) |
| Alvarez Lopez et al., *SUMO* (ITSC 2018) | Article | Jad | [Fiche](sumo.md) |

## Spécialiser : pourquoi

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Jain et al., *CloudAPIBench* (ICSE 2025) | Article | Jad | [Fiche](cloudapibench.md) |
| Pysklo et al., *Agent-Diff* (2026) | Prépublication | Jad | [Fiche](agent-diff.md) |
| Wang et al., agents autonomes à base de LLM (2024) | Article de revue | Jad | [Fiche](revue-agents-llm.md) |
| Qu et al., apprentissage d'outils (2025) | Article de revue | Jad | [Fiche](revue-apprentissage-outils.md) |

## Spécialiser : instructions et outils

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Yang et al., *SWE-agent* (NeurIPS 2024) | Article | Jad | [Fiche](swe-agent.md) |
| Hasan et al., descriptions d'outils MCP (2026) | Prépublication | Jad | [Fiche](descriptions-outils-mcp.md) |
| Ye et al., *SUMO-MCP* (2025) | Prépublication | Jad | [Fiche](sumo-mcp.md) |

## Spécialiser : documentation ou entraînement

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Lewis et al., *RAG* (NeurIPS 2020) | Article | Jad | [Fiche](rag.md) |
| Hu et al., *LoRA* (ICLR 2022) | Article | Jad | [Fiche](lora.md) |
| Patil et al., *Gorilla* (NeurIPS 2024) | Article | Jad | [Fiche](gorilla.md) |
| Ovadia et al., ajustement ou recherche (EMNLP 2024) | Article | Jad | [Fiche](ajustement-ou-recherche.md) |
| Chen et al., documentation d'API et RAG (2025) | Prépublication | Jad | [Fiche](documentation-api-rag.md) |
| Ibrahim et al., du RAG à LoRA (2025) | Prépublication | Jad | [Fiche](rag-vers-lora.md) |

## Spécialiser : boucle et modèle

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Yao et al., *ReAct* (ICLR 2023) | Article | Jad | [Fiche](react.md) |
| Huang et al., auto-correction (ICLR 2024) | Article | Jad | [Fiche](auto-correction.md) |
| Karmakar et Chatterjee, *AgentFloor* (2026) | Prépublication | Jad | [Fiche](agentfloor.md) |
| Wang et Brorsson, petits modèles en agents (ACL 2026) | Article | Jad | [Fiche](petits-modeles-agents.md) |
| Jeong et al., *AgentSUMO* (2025) | Prépublication | Jad | [Fiche](agentsumo.md) |
| LangGraph, smolagents, OpenAI Agents SDK | Documentation | Jad | [Fiche](outils-boucle-agent.md) |

## Évaluer

| Source | Type | Responsable | Fiche |
|---|---|---|---|
| Yao et al., *τ-bench* (ICLR 2025) | Article | Jad | [Fiche](tau-bench.md) |
| Rabanser et al., fiabilité des agents (ICML 2026) | Article | Jad | [Fiche](fiabilite-agents.md) |
| Zheng et al., LLM juge (NeurIPS 2023) | Article | Jad | [Fiche](llm-juge.md) |
| Sethi et al., invention après un échec d'outil (2026) | Prépublication | Jad | [Fiche](invention-apres-echec.md) |
| Wang et al., *MCP-Bench* (2025) | Prépublication | Jad | [Fiche](mcp-bench.md) |
| Bandi et al., *MCP-Atlas* (2026) | Prépublication | Jad | [Fiche](mcp-atlas.md) |

## Méthode de recherche (parties « Spécialiser » et « Évaluer »)

La recherche s'est déroulée du 27 décembre 2026 au 1er janvier 2027, avec un moteur de recherche web puis une lecture des articles, le plus souvent sur arXiv. Elle a suivi les parties de la page « Spécialiser » (choix du simulateur, interface, documentation ou entraînement, boucle et modèle), puis l'évaluation.

- **Mots-clés** : *tool learning survey*, *API hallucination documentation*, *LLM agents enterprise API*, *RAG versus fine-tuning*, *small language models agents tool use*, *agent reliability*, *LLM as a judge*, *traffic simulators comparison*
- **Critères** : article évalué par les pairs, documentation officielle ou dépôt reconnu, avec des chiffres vérifiables dans le texte ; les prépublications et les liens avec un vendeur sont signalés dans chaque fiche
- **Limite** : Google Scholar, ACM et IEEE n'ont pas été interrogés de façon systématique, donc des travaux ont pu nous échapper
