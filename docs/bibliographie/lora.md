# LoRA : ajuster un modèle à moindre coût

## Référence

- Titre : *LoRA: Low-Rank Adaptation of Large Language Models*
- Auteurs : Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen
- Année : 2021, présenté à ICLR 2022
- Lien : [arXiv:2106.09685](https://arxiv.org/abs/2106.09685), version 2
- Type : article de conférence, évalué par les pairs ; auteurs de Microsoft
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Réentraîner tous les poids d'un grand modèle coûte très cher. LoRA gèle les poids d'origine \(W\) et apprend une correction formée de deux petites matrices (équation 3) :

$$
h = Wx + BAx
$$

où \(x\) est l'entrée d'une couche, \(h\) sa sortie, \(B\) une matrice \(d \times r\) et \(A\) une matrice \(r \times k\), avec \(r\) très petit.

Résultats sur GPT-3 (tableau 4) :

| Méthode | Paramètres appris | Précision sur WikiSQL |
|---|---|---|
| Ajustement complet | 175 255,8 millions | 73,8 % |
| LoRA | 4,7 millions | 73,4 % |
| LoRA, correction plus grande | 37,7 millions | 74,0 % |

La mémoire nécessaire à l'entraînement de GPT-3 passe de 1,2 To à 350 Go (section 4.2).

## Ce que j'en retiens pour le sujet

- L'ajustement devient bien moins coûteux, sans perte nette de qualité sur ces tests.
- La correction peut être fusionnée avec les poids : la réponse n'est pas ralentie.

## Limites, points critiques

- LoRA réduit le calcul, pas le besoin d'exemples d'entraînement. C'est ce second point qui nous bloque.
- Il faut accéder aux poids du modèle.
- Le choix des couches à corriger repose surtout sur des règles empiriques (section 8).
- Les tests portent sur du texte (résumé, requêtes SQL), pas sur des agents.
- Lecture par extraits : sections 1, 4, 5 et 8.

## Lien avec les questions de recherche

Question 3 (spécialiser) : voie par l'entraînement.
