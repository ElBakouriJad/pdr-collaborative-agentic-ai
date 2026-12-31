# RAG : ajouter une mémoire externe au modèle

## Référence

- Titre : *Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*
- Auteurs : Patrick Lewis, Ethan Perez, Aleksandra Piktus, Fabio Petroni, Vladimir Karpukhin, Naman Goyal, Heinrich Küttler, Mike Lewis, Wen-tau Yih, Tim Rocktäschel, Sebastian Riedel, Douwe Kiela
- Année : 2020 (NeurIPS 2020)
- Lien : [arXiv:2005.11401](https://arxiv.org/abs/2005.11401), version 4
- Type : article de conférence, évalué par les pairs
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Article d'origine du RAG. Le système combine deux mémoires : les poids du modèle, et une base de textes (Wikipédia) interrogée par un moteur de recherche. Les passages trouvés aident le modèle à rédiger sa réponse.

Les auteurs échangent ensuite la base de 2016 et celle de 2018, sans réentraîner, et posent des questions sur 82 dirigeants (section 4.5) :

| Base utilisée | Dirigeants de 2016 | Dirigeants de 2018 |
|---|---|---|
| Wikipédia 2016 | 70 % | 4 % |
| Wikipédia 2018 | 12 % | 68 % |

## Ce que j'en retiens pour le sujet

- Mettre à jour les connaissances revient à changer les textes, pas le modèle.
- On peut montrer à l'utilisateur les passages qui ont servi à répondre.

## Limites, points critiques

- Dans cet article, le générateur et une partie du moteur de recherche sont entraînés ensemble. Aujourd'hui, on appelle aussi RAG un simple ajout de textes à la question, sans entraînement.
- Modèle de 2020, bien plus petit que les LLM actuels.
- Le test d'échange porte sur 82 dirigeants et une seule forme de question.
- Lecture par extraits : résumé, sections 2, 4.5 et 6, et une partie des annexes.

## Lien avec les questions de recherche

Question 3 (spécialiser) : voie par les connaissances.
