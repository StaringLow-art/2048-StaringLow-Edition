"""
Auteur              :   StaringLow-art
Projet              :   2048 - StaringLow Edition
Date de création    :   03.12.2026
Version             :   0.2
Description         :   Ce code est une reprise d'un projet que j'avais réalisé au cours de mon apprentissage. Le projet n'étant pas fini, j'ai décidé de le reprendre et de l'améliorer.
                        Le jeu reprend les principes du jeu 2048. Refais à ma façon.
"""

# Import
from tkinter import *
import random
import copy

# Configuration de la fenêtre de jeu
root = Tk()
root.geometry("400x500")                              
root.resizable(False, False)                                # Bloque la possibilité de redimensionner la fenêtre de jeu
root.title('2048 - StaringLow Edition')                   
root.iconbitmap('sources/media/icons/low_size_logo.ico')    # Icone de la fenêtre de jeu
root.config(bg="#AA00FF")

# Variables
score = 0                                                       # Affiche le score actuel
win = False
random_list = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4]           # Liste permettant de faire apparaitre des deux ou des 4 dans le jeu
# img_win = PhotoImage(file="sources/media/images/Win.png")     # Image de victoire
# img_lose = PhotoImage(file="sources/media/images/Lose.png")   # Image de défaite
width = 90                                                      # Espacement horizontal des étiquettes
height = 80 

#  Tableau 2 dimensions avec des chiffres (4x4).
number = [[2, 4, 8, 16], [32, 64, 128, 256], [512, 1024, 2048, 4096], [8192, 0, 0, 0]]

##  Tableau 2 dimensions avec des vides qui deviendront des labels
table = [[None, None, None, None], [None, None, None, None], [None, None, None, None], [None, None, None, None]]                                                  # Espacement vertical des étiquettes

##  Dictionnaire pour les couleurs des tuiles
colors = {0: "#D0CECA",
          2: "#F7FA75",
          4: "#FFF547",
          8: "#E0C34A",
          16: "#F5C052",
          32: "#E0954A",
          64: "#F4A460",
          128: "#DAA520",
          256: "#B8860B",
          512: "#CD853F",
          1024: "#D2691E",
          2048: "#8B4513",
          4096: "#A0522D",
          8192: "#A52A2A"}

#  Cases du tableau de jeu
for line in range(len(number)):
    for col in range(len(number[line])):
        # construction de chaque cases sans le placer
        table[line][col] = Label(width=7, height=3, borderwidth=1, relief="solid", font=("Arial", 15))
        # placement des cases dans la fenêtre par ses coordonnées en pixels
        table[line][col].place(x=25 + width * col, y=165 + height * line)

#  Apparitions des tuiles de jeu (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192)
def display():
    for line in range(len(number)):
        for col in range(len(number[line])):
            var = number[line][col]
            colors2 = colors[var]
            if number[line][col] == 0:
                table[line][col].config(bg=colors2, text="")
            else:
                table[line][col].config(bg=colors2, text=var)


# Label de titre du jeu
label_title = Label(root, text="2048 - StaringLow Edition", font=("Arial", 20, "bold"), bg="#AA00FF", fg="white")
label_title.pack(pady=50)

# Label pour afficher le score
label_score = Label(root, text="Score: 0", font=("Arial", 16), bg="#AA00FF", fg="white")
label_score.place(x=10, y=10)

# Label pour afficher le score maximum
label_score_max = Label(root, text=f"Score max: {score}", font=("Arial", 16), bg="#AA00FF", fg="white")
label_score_max.place(x=220, y=10)

# Crée un label qui permet de faire apparaitre une image sur tkinter
# img_label = Label(root, image=img_win, width=350, height=320, relief="solid")

# Appel des fonctions pour le fonctionnement du jeu
display()       # Appelle la fonction display() pour afficher les tuiles de jeu initiales
root.mainloop() # Boucle principale de la fenêtre de jeu
