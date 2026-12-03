"""
Auteur : Cardamone Ryan
Projet : 2048
Description : Recréé le jeu 2048 de A à Z.
Version : 0.3
Date création : 03.02.2023
"""


#  Importation de tkinter
from tkinter import *
import random
import copy


#  Création de la fenêtre + configuration :
root = Tk()
root.minsize(400, 500)
root.maxsize(400, 500)
root.title('2048 - StaringLow Edition')
root.config(bg="#F5E3A4")


#  Variable
score = 0 #  affiche le score actuelle
win = False
random_list = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4] # Liste permettant de faire apparaitre des deux ou des 4 dans le jeu.
img_win = PhotoImage(file="You WIn.png")


#  Tableau 2 dimensions avec des chiffres (4x4).
number = [[2, 4, 8, 16], [32, 64, 128, 256], [512, 1024, 2048, 4096], [8192, 0, 0, 0]]


#  Tableau 2 dimensions avec des vides qui deviendront des labels.
table = [[None, None, None, None], [None, None, None, None], [None, None, None, None], [None, None, None, None]]


#  Dictionnaire pour les couleurs des tuiles.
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


#  Espacement horizontal(width) et vertical(height) en pixels des étiquettes.
width = 90
height = 80


#  Création des labels.
for line in range(len(number)):
    for col in range(len(number[line])):
        # construction de chaque label sans le placer.
        table[line][col] = Label(width=7, height=3, borderwidth=1, relief="solid", font=("Arial", 15))
        # placement du label dans la fenêtre par ses coordonnées en pixels.
        table[line][col].place(x=25 + width * col, y=165 + height * line)


#  Création d'une def qui nous permet de faire apparaître les tuiles.
def display():
    for line in range(len(number)):
        for col in range(len(number[line])):
            var = number[line][col]
            colors2 = colors[var]
            if number[line][col] == 0:
                table[line][col].config(bg=colors2, text="")
            else:
                table[line][col].config(bg=colors2, text=var)

display()


#  Fonction permettant de faire apparaitre des tuiles de deux aléatoirement dans le tableau du jeu.
def spawn_tuile():
    for i in range(1):
        x = random.randint(0, 3)
        y = random.randint(0, 3)
        while number[x][y] != 0:
            x = random.randint(0, 3)
            y = random.randint(0, 3)
        number[x][y] = random.choice(random_list)

    display()


#  fonction permettant de remettre le jeu de base si la partie a déjà commencé.
def restart():
    global number, score, win
    score = 0
    number = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    if 0 in number[0]+number[1]+number[2]+number[3]:
        for i in range(2):
            x = random.randint(0, 3)
            y = random.randint(0, 3)
            while number[x][y] != 0:
                x = random.randint(0, 3)
                y = random.randint(0, 3)
            number[x][y] = random.choice(random_list)
            win = False
            img_label.place_forget()
            bt_continue.place_forget()
            root.bind("<Key>", lambda event: move(event))

        display()


#  Fonction qui permet de tasser les cases vers la gauche, droite, haut, bas.
def move_left(event):
    for line in range(len(number)):
        [number[line][0], number[line][1], number[line][2], number[line][3]] = tasse_4(number[line][0], number[line][1], number[line][2], number[line][3])
    display()


def move_right(event):
    for line in range(len(number)):
        [number[line][3], number[line][2], number[line][1], number[line][0]] = tasse_4(number[line][3], number[line][2], number[line][1], number[line][0])
    display()


def move_up(event):
    for col in range(len(number)):
        [number[0][col], number[1][col], number[2][col], number[3][col]] = tasse_4(number[0][col], number[1][col], number[2][col], number[3][col])
    display()


def move_down(event):
    for col in range(len(number)):
        [number[3][col], number[2][col], number[1][col], number[0][col]] = tasse_4(number[3][col], number[2][col], number[1][col], number[0][col])
    display()


# fait descendre un plot vers le "bas", et fusionne s'il tombe sur une de même valeur
# reçoit 4 nombres, tasse vers le a, et en renvoie 4
def tasse_4(a, b, c, d):
    global score
    # ici le code va manipuler a,b,c et d si ils sont = 0.
    if c == 0:
        c = d
        d = 0

    if b == 0:
        b = c
        c = d
        d = 0

    if a == 0:
        a = b
        b = c
        c = d
        d = 0

    #  Le code va additionner les chiffres s'ils sont de la même valeur.
    if a == b:
        a = a * 2
        b = c
        c = d
        d = 0
        score += a

    if b == c:
        b = b * 2
        c = d
        d = 0
        score += b

    if c == d:
        c = c * 2
        d = 0
        score += c

    # Permet d'afficher le score acctuelle.
    label_score.config(text=f"Score: {score}")
    label_score_max.config(text=f"Score Max: {score}")
    # ici on retourne les quatre valeurs en un tableau
    temp = [a, b, c, d]  #  tableau temporaire de fin
    return temp


#  Fonction permettant de continuer la partie lorsque le joueur gagne.
def continu():
    img_label.place_forget()
    bt_continue.place_forget()
    root.bind("<Key>", lambda event: move(event))


# Fonction permettant de bloquer les cases lorsque le joueur perd ou gagne.
def unbind(event):
    root.unbind("<Key>")


#  Fonction permettant de faire apparaitre l'affichage de la partie gagnée.
def game_win():
    print("win")
    img_label.place(x=25, y=160)
    bt_continue.place(x=260, y=130)
    root.unbind("<Key>")

# def Loose_Game:


#  Commande permettant de faire bouger les cases si l'on appuie sur une touche précise.
root.bind("<Key>", lambda event: move(event))


def move(event):
    global win, img_label
    touch = event.keysym
    save = copy.deepcopy(number)
    if touch == "a" or touch == "A" or touch == "Left":
        move_left(event)
    if touch == "d" or touch == "D" or touch == "Right":
        move_right(event)
    if touch == "w" or touch == "W" or touch == "Up":
        move_up(event)
    if touch == "s" or touch == "S" or touch == "Down":
        move_down(event)
    if save != number:
        spawn_tuile()
    #  Sert à faire apparaitre l'écran de fin gagnant si le joueur arrive à 2048.
    if win == False:
        for line in range(len(number)):
            for col in range(len(number[line])):
                if number[line][col] == 2048:
                    game_win()
                    win = True
   #  lossesave = copy.deepcopy(number)
    #for line in range(len(lossesave)):
    #    for col in range(len(lossesave)-1):
     #       if lossesave[line][col] == lossesave[line][col + 1] and lossesave[line][col]!= 0:


      #  for col in range(len(lossesave)):
      #      for line in range(len(lossesave)-1):
       #         if lossesave[line][col] == lossesave[line + 1][col] and lossesave[line][col]!= 0:




#  Label du titre.
label_title = Label(text="2048", font=("Arial", 40), bg="#F5E3A4")
label_title.place(x=25, y=25)

#  Label permettant d'afficher le score actuelle.
label_score = Label(text=f"Score: {score}", relief="solid", font=("Arial", 10))
label_score.place(x=25, y=130)


#  Label permettant d'afficher le score maximal atteint.
label_score_max = Label(text=f"Score Max: {score}", relief="solid", font=("Arial", 10))
label_score_max.place(x=115, y=130)


#  Crée un label qui permet de faire apparaitre une image sur tkinter
img_label = Label(root, image=img_win, width=350, height=320, relief="solid")


#  Bouton permettant de restart le jeu.
bt_restart = Button(text="Restart", command=restart)
bt_restart.place(x=330, y=130)


#  Bouton permettant de continuer la partie lorsque le joueur a gagné
bt_continue = Button(text="Continuer", command=continu)


#  Permets à la fenêtre de se créer et de s'ouvrir.
root.mainloop()
