# Petits modèles : ce que coûte le passage à l'agent

## Référence

- Titre : *Rethinking Scale: Deployment Trade-offs of Small Language Models under Agent Paradigms*
- Auteurs : Xinlin Wang (Proximus Luxembourg), Mats Brorsson (Université du Luxembourg) ; seul le premier nom figure sur la version de conférence
- Année : 2026 (ACL 2026, volet industriel)
- Lien : [ACL Anthology](https://aclanthology.org/2026.acl-industry.123.pdf) ; [arXiv:2604.19299](https://arxiv.org/abs/2604.19299), version 1
- Type : article de conférence, évalué par les pairs ; auteure employée par un opérateur télécom
- Lu par : Jad (lecture en cours)

## Résumé en quelques lignes

Vingt-sept petits modèles ouverts (moins de 10 milliards de paramètres) sont testés sur 20 jeux de données financières, de trois façons : seuls, en agent avec des outils (boucle ReAct), et en équipe de plusieurs agents.

Moyennes (tableau 2) :

| Organisation | Réponses exploitables | Gain relatif de qualité | Temps moyen | Tokens par exemple |
|---|---|---|---|---|
| Modèle seul | 99,67 % | 0 (référence) | 12,39 s | 2 356 |
| Un agent avec outils | 79,92 % | 4,85 | 23,27 s | 8 040 |
| Plusieurs agents | 72,01 % | 0,36 | 22,76 s | 14 618 |

Une réponse est « exploitable » si elle arrive sans erreur, sans dépassement de temps et dans le bon format. Un token est un morceau de mot.

## Ce que j'en retiens pour le sujet

- Un seul agent avec outils donne le meilleur compromis dans cette étude ; plusieurs agents apportent peu.
- Une boucle ajoute des occasions d'échouer, surtout pour un petit modèle.

## Limites, points critiques

- Le gain de qualité est un score relatif construit par les auteurs : il ne se lit pas comme un taux de réussite.
- L'effet des outils n'est pas séparé de celui de la boucle ReAct (reconnu par les auteurs).
- Boucle limitée à cinq tours ; tâches de finance seulement.
- Certains tests simples (classer, repérer des noms) restent mieux réussis par le modèle seul (section 4.3).
- Lecture par extraits : sections 3, 4 et 5, tableau 2.

## Lien avec les questions de recherche

Question 3 (spécialiser) : prix d'une boucle d'agent avec un petit modèle.
