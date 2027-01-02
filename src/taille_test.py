"""Quel écart entre deux versions de l'agent peut-on détecter avec 20 questions jouées 5 fois ?

Données simulées : aucune réponse réelle d'agent. Installation : pip install numpy
Lancement : python src/taille_test.py
"""
import numpy as np

QUESTIONS, ESSAIS, TIRAGES = 20, 5, 2000
hasard = np.random.default_rng(1)
signes = hasard.choice([-1, 1], size=(2000, QUESTIONS))


def reussites(moyenne, dispersion):
    """Chance de réussite de chaque question : certaines sont faciles, d'autres difficiles."""
    return hasard.beta(moyenne * dispersion, (1 - moyenne) * dispersion, QUESTIONS)


def part_detectee(depart, gain, dispersion=2.0):
    """Part des expériences simulées où l'écart ressort (test par échange de signes, seuil 5 %)."""
    trouves = 0
    for _ in range(TIRAGES):
        avant = reussites(depart, dispersion)
        # le gain profite surtout aux questions qui ne sont pas déjà réussies
        apres = avant + (1 - avant) * gain / (1 - depart)
        ecart = (hasard.binomial(ESSAIS, apres) - hasard.binomial(ESSAIS, avant)) / ESSAIS
        au_hasard = np.abs(signes @ ecart)
        trouves += (au_hasard >= abs(ecart.sum()) - 1e-9).mean() <= 0.05
    return trouves / TIRAGES


for depart in (0.5, 0.7):
    for gain in (0.0, 0.05, 0.10, 0.15, 0.20, 0.25):
        print(f"départ {depart:.0%}, gain réel {gain:.0%} : détecté {part_detectee(depart, gain):.0%} du temps")
