# On crée une grille de 1000 x 1000 lumières
# Cette fois, chaque lumière a une "luminosité", c'est un nombre entier.
# Toutes les lumières commencent avec une luminosité de 0.

taille = 1000

# 1) Création de la grille : luminosité = 0 partout
grille = []

for ligne_index in range(taille):
    ligne_lumieres = []
    for colonne_index in range(taille):
        ligne_lumieres.append(0)  # luminosité initiale = 0
    grille.append(ligne_lumieres)

# 2) instructions

# allumer = +1 de luminosité
# éteindre = -1 mais pas en dessous de 0
# basculer = +2 de luminosité

# on 887,9 through 959,629
for ligne_index in range(887, 959 + 1):
    for colonne_index in range(9, 629 + 1):
        grille[ligne_index][colonne_index] += 1

#  on 454,398 through 844,448
for ligne_index in range(454, 844 + 1):
    for colonne_index in range(398, 448 + 1):
        grille[ligne_index][colonne_index] += 1

# off 539,243 through 559,965
for ligne_index in range(539, 559 + 1):
    for colonne_index in range(243, 965 + 1):
        if grille[ligne_index][colonne_index] > 0:
            grille[ligne_index][colonne_index] -= 1

# off 370,819 through 676,868
for ligne_index in range(370, 676 + 1):
    for colonne_index in range(819, 868 + 1):
        if grille[ligne_index][colonne_index] > 0:
            grille[ligne_index][colonne_index] -= 1

# off 145,40 through 370,997
for ligne_index in range(145, 370 + 1):
    for colonne_index in range(40, 997 + 1):
        if grille[ligne_index][colonne_index] > 0:
            grille[ligne_index][colonne_index] -= 1

# off 301,3 through 808,453
for ligne_index in range(301, 808 + 1):
    for colonne_index in range(3, 453 + 1):
        if grille[ligne_index][colonne_index] > 0:
            grille[ligne_index][colonne_index] -= 1

# on 351,678 through 951,908
for ligne_index in range(351, 951 + 1):
    for colonne_index in range(678, 908 + 1):
        grille[ligne_index][colonne_index] += 1

# toggle 720,196 through 897,994
for ligne_index in range(720, 897 + 1):
    for colonne_index in range(196, 994 + 1):
        grille[ligne_index][colonne_index] += 2

# toggle 831,394 through 904,860
for ligne_index in range(831, 904 + 1):
    for colonne_index in range(394, 860 + 1):
        grille[ligne_index][colonne_index] += 2

# 3) Calcul de la luminosité totale
luminosite_totale = 0

for ligne_index in range(taille):
    for colonne_index in range(taille):
        luminosite_totale += grille[ligne_index][colonne_index]

# 4) Affichage du résultat final
print("Luminosité totale de toutes les lumières :", luminosite_totale)