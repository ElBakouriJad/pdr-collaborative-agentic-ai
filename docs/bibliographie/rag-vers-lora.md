# Des conseils fournis au modèle ajusté

## Référence

- Titre : *Fine-tuning with RAG for Improving LLM Learning of New Skills*
- Auteurs : Humaid Ibrahim, Nikolai Rozanov, Marek Rei (Imperial College London)
- Année : 2025
- Lien : [arXiv:2510.01375](https://arxiv.org/abs/2510.01375), version 1
- Type : prépublication, soumise à ICLR 2026 ; acceptation non vérifiée
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Un agent échoue à des tâches. GPT-4o tire de ces échecs des conseils courts (par exemple : ouvrir le récipient avant d'y poser l'objet). On fournit ces conseils à l'agent, on garde ses réussites, puis on ajuste le modèle avec LoRA sur ces réussites, sans les conseils.

Tâches réussies (tableau 4), dans une maison simulée en texte (ALFWorld) et sur un site d'achats fictif (WebShop) :

| Méthode | ALFWorld, Qwen 14B | ALFWorld, Qwen 7B | WebShop, Qwen 14B |
|---|---|---|---|
| Sans aide | 79,85 % | 26,49 % | 38,5 % |
| Conseils fournis (RAG) | 82,09 % | 71,27 % | 43,5 % |
| Ajustement simple | 85,45 % | 62,69 % | 43,0 % |
| Ajustement à partir des conseils | 91,04 % | 73,88 % | 43,5 % |

## Ce que j'en retiens pour le sujet

- Pour un savoir-faire en plusieurs étapes, l'entraînement peut dépasser les textes fournis, mais pas partout : sur WebShop, les trois méthodes se valent avec le modèle 14B.
- Des conseils courts peuvent suffire à un petit modèle (ALFWorld) ou lui nuire : sur WebShop, ses deux agents 7B reculent avec les conseils (de 19 à 9 %, et de 5 à 4 %, tableau 7).
- Ces conseils sont tirés d'erreurs réelles : une idée à reprendre pour écrire notre fiche.

## Limites, points critiques

- **Tableaux incohérents.** Le tableau 4 annonce la moyenne de deux agents. Pour le modèle 7B sur WebShop, il donne 22,5 % de réussite, alors que le détail du tableau 7 (31 % et 39 %) donne 35 %. L'ajustement simple a le même problème (22 % contre 30 %). Nous n'utilisons donc pas ces moyennes.
- Une seule exécution par test (section 6), sur 134 tâches de test pour ALFWorld et 100 pour WebShop.
- Le « RAG » porte ici sur des conseils, pas sur une documentation.
- Entraînement : 1 200 essais par environnement et une carte A100 de 80 Go.
- Lecture : sections 1 à 3.3, 5.1 et 6, tableaux 4 et 7 ; le reste par extraits.

## Lien avec les questions de recherche

Question 3 (spécialiser) : cas où l'entraînement peut l'emporter.
