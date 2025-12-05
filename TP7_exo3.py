import sys
import os

def recherche(dossier):
    listeFichiers = []
    listeDossiers = []

    liste = os.listdir(dossier)
    for elt in liste:
        chemin = dossier + "/" + elt
        if os.path.isfile(chemin):
            listeFichiers.append(chemin)
        elif os.path.isdir(chemin):
            listeDossiers.append(chemin)

    i = 0
    while i < len(listeDossiers):
        sous = listeDossiers[i]
        liste2 = os.listdir(sous)
        for e in liste2:
            c = sous + "/" + e
            if os.path.isfile(c):
                listeFichiers.append(c)
            elif os.path.isdir(c):
                listeDossiers.append(c)
        i = i + 1

    return listeFichiers, listeDossiers


args = sys.argv

if len(args) != 2:
    print("Erreur")
    sys.exit()

d = args[1]

if not os.path.exists(d):
    print("Erreur")
    sys.exit()

fich, dos = recherche(d)

print("Fichiers :")
for f in fich:
    print(f)

print("Dossiers :")
for x in dos:
    print(x)
