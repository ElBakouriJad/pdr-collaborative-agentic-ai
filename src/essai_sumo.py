"""Essai : effet de la fermeture d'une rue dans une ville fictive en grille.

Installation : pip install eclipse-sumo
Lancement    : python essai_sumo.py
"""
import os, subprocess, sys, tempfile
import statistics as st
import xml.etree.ElementTree as ET
import sumo

BIN = os.path.join(sumo.SUMO_HOME, "bin")
TRAJETS = os.path.join(sumo.SUMO_HOME, "tools", "randomTrips.py")
RUE = {"C2C3", "C3C2", "C3C4", "C4C3"}  # rue fermée, dans les deux sens


def lancer(*cmd):
    return subprocess.run(cmd, check=True, capture_output=True, text=True)


def outil(nom, *args):
    return lancer(os.path.join(BIN, nom), *args)


def simuler(reseau, routes, graine):
    outil("sumo", "-n", reseau, "-r", routes, "--tripinfo-output", "infos.xml",
          "--no-step-log", "--no-warnings", "--seed", str(graine))
    return st.mean(float(t.get("duration")) for t in ET.parse("infos.xml").iter("tripinfo"))


def generer(graine):
    lancer(sys.executable, TRAJETS, "-n", "ville.net.xml", "-o", "trajets.xml",
           "-e", "1800", "-p", "1.5", "--seed", str(graine), "--fringe-factor", "5")


os.chdir(tempfile.mkdtemp())
outil("netgenerate", "--grid", "--grid.number=6", "--grid.length=150", "-L", "1",
      "-o", "ville.net.xml", "--seed", "1")

# Méthode naïve : on supprime la rue du réseau.
generer(1)
outil("netconvert", "-s", "ville.net.xml", "--remove-edges.explicit", ",".join(sorted(RUE)),
      "-o", "fermee.net.xml")
durees = []
for reseau in ("ville.net.xml", "fermee.net.xml"):
    sortie = outil("duarouter", "-n", reseau, "--route-files", "trajets.xml", "-o", "r.xml",
                   "--ignore-errors")
    print(f"{reseau} : {sortie.stderr.count('is not known')} avertissements de SUMO")
    durees.append(simuler(reseau, "r.xml", 1))
touches = sum(t.get("from") in RUE or t.get("to") in RUE
              for t in ET.parse("trajets.xml").iter("trip"))
print(f"Naïve    : {durees[0]:.1f} s -> {durees[1]:.1f} s ({touches} trajets touchent la rue)")

# Méthode corrigée : mêmes trajets des deux côtés, la rue est rendue très coûteuse.
with open("poids.xml", "w") as f:
    f.write('<meandata><interval begin="0" end="9999">'
            + "".join(f'<edge id="{e}" traveltime="99999"/>' for e in sorted(RUE))
            + "</interval></meandata>")
for graine in range(1, 6):
    generer(graine)
    arbre = ET.parse("trajets.xml")
    racine = arbre.getroot()
    for t in racine.findall("trip"):
        if t.get("from") in RUE or t.get("to") in RUE:
            racine.remove(t)
    arbre.write("trajets.xml")
    d = []
    for options in ([], ["--weight-files", "poids.xml"]):
        outil("duarouter", "-n", "ville.net.xml", "-t", "trajets.xml", "-o", "r.xml",
              "--no-warnings", *options)
        d.append(simuler("ville.net.xml", "r.xml", graine))
    print(f"Tirage {graine} : {d[0]:.1f} s -> {d[1]:.1f} s ({d[1] - d[0]:+.1f} s)")
