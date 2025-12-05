import sys
import os

def aide():
    print("Erreur : utilisation incorrecte du script.")
    print("Usage : python find1.py <nom_du_dossier>")

def affiche(dossier):
    for x in os.listdir(dossier):
        print(x)

args = sys.argv

if len(args) != 2:
    aide()
    sys.exit()

d = args[1]

if not os.path.exists(d):
    print("Erreur : le dossier n'existe pas.")
    aide()
    sys.exit()

affiche(d)
