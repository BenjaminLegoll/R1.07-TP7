import sys

args = sys.argv
script = args[0]
n = len(args)

if n == 1:
    print("Pas assez d'arguments pour le script '" + script + "'")
else:
    for i in range(1, n):
        print(args[i])
