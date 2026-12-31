# Gorilla : entraîner un modèle à appeler des API

## Référence

- Titre : *Gorilla: Large Language Model Connected with Massive APIs*
- Auteurs : Shishir G. Patil, Tianjun Zhang, Xin Wang, Joseph E. Gonzalez (UC Berkeley et Microsoft Research)
- Année : 2023 (prépublication), NeurIPS 2024
- Lien : [arXiv:2305.15334](https://arxiv.org/abs/2305.15334)
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Les auteurs ajustent un petit modèle (LLaMA-7B) pour écrire des appels à 1 645 API de modèles d'apprentissage. Ils utilisent 16 450 paires question-API, soit dix questions par API, écrites par GPT-4. Ils comparent plusieurs façons de fournir la documentation : aucune, un moteur simple (BM25), un moteur plus avancé (GPT-Index), ou la bonne page garantie (« oracle »).

Appels corrects sur TensorFlow Hub (tableau 1) :

| Modèle | Sans page | BM25 | GPT-Index | Bonne page |
|---|---|---|---|---|
| GPT-3.5 | 41,75 % | 54,16 % | 65,59 % | 95,03 % |
| GPT-4 | 18,20 % | 34,01 % | 43,94 % | 55,91 % |
| Gorilla | 83,79 % | 41,89 % | 64,96 % | 94,16 % |

La ligne Gorilla réunit deux modèles : l'un entraîné sans page (première colonne), l'autre avec la bonne page (les trois autres).

## Ce que j'en retiens pour le sujet

- Une mauvaise page peut faire pire que pas de page. Sur Torch Hub, GPT-3.5 passe de 48,38 % à 38,17 % avec BM25.
- Avec la bonne page, l'ajustement n'apporte presque rien par rapport à GPT-3.5.
- Entraîné avec les pages, le modèle suit une documentation modifiée après coup (section 4.2). Les auteurs le montrent par des exemples, sans taux de réussite.

## Limites, points critiques

- Le test sépare les questions, et rien n'indique que les API testées sont nouvelles. Avec dix questions par API, le modèle les a sans doute vues à l'entraînement (notre déduction).
- Sur HuggingFace, les autres modèles sont notés plus souplement que Gorilla (seul le domaine est vérifié). C'est pourquoi nous citons TensorFlow Hub.
- L'appel est comparé à une référence, il n'est pas exécuté dans le test principal.
- Un seul appel par question : ce n'est pas un agent qui corrige ses erreurs.
- Modèles de 2023. Matériel : huit cartes A100 de 40 Go (annexe A.2 de la version NeurIPS).
- Lecture : version arXiv 1 pour le texte et les tableaux ; annexes de la version NeurIPS par extraits.

## Lien avec les questions de recherche

Question 3 (spécialiser) : compare directement documentation et entraînement pour l'appel d'API.
