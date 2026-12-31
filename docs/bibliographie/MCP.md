# MCP : fonctionnement et sécurité

## Référence 1

- Titre : Model Context Protocol (MCP): Landscape, Security Threats, and Future Research Directions
- Auteurs : XINYI HOU, YANJIE ZHAO, SHENAO WANG et HAOYU WANG
- Année : 2025
- Lien : https://arxiv.org/abs/2503.23278
- Type : article
- Responsable : Antonin Ferreaux

## Référence 2

- Titre : Breaking the Protocol: Security Analysis of the Model Context Protocol Specification and Prompt Injection Vulnerabilities in Tool-Integrated LLM Agents
- Auteurs : Narek Maloyan et Dmitry Namiot
- Année : 2026
- Lien : https://s-rsa.com/index.php/agi/article/download/18910/12473
- Type : article
- Responsable : Antonin Ferreaux

## Résumé en quelques lignes

- Explication du MCP, de ses origines, son fonctionnement, son écosystème et surtout ses failles. Le MCP est un système faisant le lien entre les LLMs et les différents api, il permet une uniformisations des fonctions et permet notamment de ne pas réimplémenter en dur des fonctionnalité à chaque nouvel API ou chaque nouvelle mise à jour. Cet article définie le cycle de vie serveur en 4 grandes phases et 16 activités. Il dresse également les différents profils d'attaquants et proposent des garde-fous correspondant.
- Cet article quantifie aussi les amplifications d'attaques et faiblesses de ce système et propose l'ATTESTMCP pour y remédier. Il y a trois failles architecturales (auto-déclaration des capacités, sampling sans authentification d'origine, propagation implicite de la confiance). L'ATTESTMCP demande confirmation à l'utilisateur à chaque étapes pour y remédier, cela réduit de 52,8% la réussite des attaques à 12,4% pour 8,3 ms de latence en plus en moyenne.

## Fonctionnement MCP
![Schéma MCP](assets/MCP1.png)
![Schéma MCP complet](assets/MCP2.png)

## Ce que j'en retiens pour le sujet

- Le MCP permet de standariser le branchement mais la confiance est diminuée. Les risques d'hallucinations sont plus élevés également. On peut utiliser les Tools MCP à la place d'écrire dans le dure des connecteurs entre API mais il faut renforcer la sécurité.
- Le choix de l'interface a des conséquences sur les attaques possibles. L'encapsulation MCP est a évitée dans ce sens et il vaut mieyx privilégier des appels directs.
- Il faut faire attention aux listes d'actions. Un LLM est manipulable (exemple : si une fonction a une bonne description, un LLM va etre plus susceptible de l'utiliser alors qu'une autre fonction plus pertinente existe peut être). Cela pose aussi des problèmes de sécurité, des influences extérieurs peuvent influencer un MCP.
- Tout le processus du MCP doi être sécurisé, la gouvernance doit être maintenue.
- Un MCP est très pertinent dans le déploiement d'un LLM complexe. Cependant dans un cas concret et simple comme nous allons étudier avec des apis connus et n'évoluant pas ou peux : le MCP n'est peut être pas nécessaire dans un premier temps. 

## Limites, points critiques

- Absence d'attestation cryptographique des capacités et des authentifications. Le Sampling ne possède pas de marquage d'origine, on peut donc injecter des données.
- Absence d'isolation entre serveurs.
- L'écosystème n'est pas au même niveau(ex :des bibliothèques/répertoires peuvent ne pas être à jour ou peuvent être suréavlué et donc surutilisé)
- Les questions de sécurité sont importantes, aucun test réel sur l'ATTESTMCP non plus pour remplacer (on peut s'attendre à une fatigue de l'utilisateur qui va accepter sans regarder et donc on perd tout intéret).

## Lien avec les questions de recherche

Les deux textes donnent des arguments pour comparer un appel de fonction direct à un MCP. Les documents mettent en garde contre l'exécution locale sans sandbox, on risque l'injection de commande, des accès en dehors du répertoire et de voir exposé des secretss en clair dans le JSON. 
La sécurité et la gouvernance du MCP relient la conception logicielle aux réelles menaces que l'on rencontre en pratique. Ces documents exposent des pistes de solutions pour ces problèmes.
