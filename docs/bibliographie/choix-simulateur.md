# Choisir un simulateur de trafic

## Référence

- Titre : *Comparative Evaluation of Road Traffic Simulators based on Modeler's Specifications: An Application to Intermodal Mobility Behaviors*
- Auteurs : Azise Oumar Diallo, Guillaume Lozenguez, Arnaud Doniec, René Mandiau
- Année : 2021 (ICAART 2021, volume 1, p. 265-272)
- Lien : [doi:10.5220/0010238302650272](https://doi.org/10.5220/0010238302650272), [texte](https://www.scitepress.org/Papers/2021/102383/102383.pdf)
- Type : article de conférence ; un des auteurs encadre notre projet
- Responsable : Jad

## Résumé en quelques lignes

Les auteurs comparent cinq simulateurs de trafic avec des notes par catégorie, pondérées selon les besoins du modélisateur (tableau 1) : nature du logiciel (4), création du réseau et de la demande (5), visualisation (3), documentation et interface (4), besoins propres à l'étude (5).

| Simulateur | Note pondérée (tableau 7) |
|---|---|
| SUMO | 8,48 |
| MATSim | 8,05 |
| Aimsun Next | 7,48 |
| PTV Vissim | 7,48 |
| GAMA | 6,90 |

SUMO et MATSim sont ensuite étudiés de plus près sur des déplacements qui combinent plusieurs moyens de transport. MATSim est finalement retenu pour cet usage, à grande échelle.

## Ce que j'en retiens pour le sujet

- SUMO arrive premier du classement général, ce qui appuie notre choix.
- MATSim ne simule pas les interactions fines entre usagers (section 4.4). Or fermer une rue se joue à cette échelle.
- La méthode est réutilisable : fixer ses critères et leurs poids avant de choisir un outil.

## Limites, points critiques

- Le classement dépend des poids, choisis pour une étude sur l'intermodalité et non pour la nôtre.
- SUMO est moins bien noté que MATSim sur la documentation (7 contre 10, tableau 5).
- L'étude date de 2021, et les logiciels ont évolué depuis.

## Lien avec les questions de recherche

Question 1 (exposer un logiciel) : justifie le choix du logiciel à encapsuler.
