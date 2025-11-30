# On crée une grille de 1000 x 1000 lumières
# Chaque lumière est une valeur True (allumée) ou False (éteinte)

taille = 1000

# 1) Création de la grille : tout est éteint au début
grille = []  # liste qui contiendra toutes les lignes

for ligne_index in range(taille):
    ligne_lumieres = []  # liste pour une seule ligne
    for colonne_index in range(taille):
        ligne_lumieres.append(False)   # chaque lumière commence éteinte
    grille.append(ligne_lumieres)      # on ajoute la ligne à la grille

# 2) instructions 

# on 887,9 through 959,629 (allumer)
for ligne_index in range(887, 959 + 1):
    for colonne_index in range(9, 629 + 1):
        grille[ligne_index][colonne_index] = True

# on 454,398 through 844,448
for ligne_index in range(454, 844 + 1):
    for colonne_index in range(398, 448 + 1):
        grille[ligne_index][colonne_index] = True

# off 539,243 through 559,965 (éteindre)
for ligne_index in range(539, 559 + 1):
    for colonne_index in range(243, 965 + 1):
        grille[ligne_index][colonne_index] = False

# off 370,819 through 676,868
for ligne_index in range(370, 676 + 1):
    for colonne_index in range(819, 868 + 1):
        grille[ligne_index][colonne_index] = False

# off 145,40 through 370,997
for ligne_index in range(145, 370 + 1):
    for colonne_index in range(40, 997 + 1):
        grille[ligne_index][colonne_index] = False

# off 301,3 through 808,453
for ligne_index in range(301, 808 + 1):
    for colonne_index in range(3, 453 + 1):
        grille[ligne_index][colonne_index] = False

# on 351,678 through 951,908
for ligne_index in range(351, 951 + 1):
    for colonne_index in range(678, 908 + 1):
        grille[ligne_index][colonne_index] = True

# toggle 720,196 through 897,994 (basculer)
for ligne_index in range(720, 897 + 1):
    for colonne_index in range(196, 994 + 1):
        grille[ligne_index][colonne_index] = not grille[ligne_index][colonne_index]

# toggle 831,394 through 904,860
for ligne_index in range(831, 904 + 1):
    for colonne_index in range(394, 860 + 1):
        grille[ligne_index][colonne_index] = not grille[ligne_index][colonne_index]

# 3) Compter les lumières allumées
nombre_allumees = 0

for ligne_index in range(taille):
    for colonne_index in range(taille):
        if grille[ligne_index][colonne_index] == True:
            nombre_allumees += 1

print("Nombre de lumières allumées :", nombre_allumees)