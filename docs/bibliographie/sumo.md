# SUMO : le simulateur de trafic

## Référence

- Titre : *Microscopic Traffic Simulation using SUMO*
- Auteurs : Pablo Alvarez Lopez, Michael Behrisch, Laura Bieker-Walz, Jakob Erdmann, Yun-Pang Flötteröd, Robert Hilbrich, Leonhard Lücken, Johannes Rummel, Peter Wagner, Evamarie Wießner
- Année : 2018 (IEEE ITSC 2018, p. 2575-2582)
- Lien : [doi:10.1109/ITSC.2018.8569938](https://doi.org/10.1109/ITSC.2018.8569938), [texte](https://elib.dlr.de/127994/)
- Complément : documentation de SUMO, [import d'OpenStreetMap](https://sumo.dlr.de/docs/Networks/Import/OpenStreetMap.html), consultée le 31 décembre 2026
- Type : article de conférence, écrit par l'équipe qui développe le simulateur
- Responsable : Jad

## Résumé en quelques lignes

SUMO simule le trafic véhicule par véhicule. Il est libre (licence Eclipse) et se compose de plusieurs programmes en ligne de commande : l'un importe le réseau, d'autres créent les déplacements, un autre lance la simulation.

| Besoin de Maire de Lille | Ce que propose SUMO |
|---|---|
| Un vrai quartier | Import du réseau depuis OpenStreetMap (section IV) |
| Des déplacements | À fournir, ou à créer avec un outil de tirage aléatoire (section V) |
| Des résultats à vérifier | Données par trajet, par rue et pour toute la simulation (section II) |

## Ce que j'en retiens pour le sujet

- Tout se pilote par commandes, donc un agent peut l'utiliser par l'intermédiaire d'un outil.
- La durée de chaque trajet est enregistrée, ce qui permet de contrôler les nombres cités par l'agent.

## Limites, points critiques

- Les auteurs présentent leur propre logiciel.
- Le réseau s'importe, mais pas les déplacements des habitants : notre trafic sera artificiel.
- Des trajets tirés au hasard peuvent être écartés si le réseau n'est pas entièrement relié (section V-A). Il faudra donc compter les trajets écartés.

## Lien avec les questions de recherche

Question 1 (exposer un logiciel) : décrit le logiciel à encapsuler.
