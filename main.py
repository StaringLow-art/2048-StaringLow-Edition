"""
Auteur              :   StaringLow-art
Projet              :   2048 - StaringLow Edition
Date de création    :   03.12.2026
Version             :   0.0.3
Description         :   Ce code est une reprise d'un projet que j'avais réalisé au cours de mon apprentissage. Le projet n'étant pas fini, j'ai décidé de le reprendre et de l'améliorer.
                        Le jeu reprend les principes du jeu 2048, refait à ma façon.
"""

# Import
from tkinter import *
import random
import copy
import os

# Configuration de la fenêtre de jeu
ROOT = Tk()
ROOT.geometry("400x500")
ROOT.resizable(False, False)                                    # Bloque la possibilité de redimensionner la fenêtre de jeu
ROOT.title('2048 - StaringLow Edition')
try:
    ROOT.iconbitmap('sources/media/icons/low_size_logo.ico')    # Icône de la fenêtre de jeu
except TclError:
    pass                                                        # Icône introuvable ou format non supporté : le jeu se lance sans
ROOT.config(bg="#AA00FF")

# Variables
BEST_FILE = "sources/best_score.txt"                            # Fichier où le meilleur score est sauvegardé
SCORE = 0                                                       # Score actuel
BEST = 0                                                        # Meilleur score (chargé au démarrage)
WIN = False                                                     # Passe à True quand le joueur atteint 2048
RANDOM_LIST = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4]           # Liste permettant de faire apparaître des 2 ou des 4 dans le jeu
# IMG_WIN = PhotoImage(file="sources/media/images/Win.png")     # Image de victoire
# IMG_LOSE = PhotoImage(file="sources/media/images/Lose.png")   # Image de défaite
WIDTH = 90                                                      # Espacement horizontal des étiquettes
HEIGHT = 80                                                     # Espacement vertical des étiquettes
TOP = 100                                                       # Position verticale de la première ligne du tableau de jeu

# Tableau 2 dimensions avec des chiffres (4x4), rempli au lancement par restart()
NUMBER = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

# Tableau 2 dimensions avec des vides qui deviendront des labels
TABLE = [[None, None, None, None], [None, None, None, None], [None, None, None, None], [None, None, None, None]]

# Dictionnaire pour les couleurs des tuiles
COLORS = {0: "#D0CECA",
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
          8192: "#64155C"}


# Lecture du meilleur score dans le fichier (0 si le fichier n'existe pas encore)
def load_best():
    try:
        with open(BEST_FILE, "r") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return 0

# Sauvegarde du meilleur score dans le fichier
def save_best():
    try:
        os.makedirs(os.path.dirname(BEST_FILE), exist_ok=True)
        with open(BEST_FILE, "w") as f:
            f.write(str(BEST))
    except OSError:
        pass


# Affichage des tuiles de jeu (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192) et des scores
def display():
    for line in range(4):
        for col in range(4):
            var = NUMBER[line][col]
            color = COLORS.get(var, "#3C0A36")                  # Couleur de secours au-delà de 8192
            if var == 0:
                TABLE[line][col].config(bg=color, text="")
            else:
                TABLE[line][col].config(bg=color, text=var)
    LABEL_SCORE.config(text=f"Score: {SCORE}")                  # Met à jour le score affiché
    LABEL_SCORE_MAX.config(text=f"Score max: {BEST}")           # Met à jour le score maximum affiché

# Fonction permettant de faire apparaître un message (ou une image) de victoire ou de défaite
def show_message(text):
    MSG_LABEL.config(text=text)
    MSG_LABEL.place(x=25, y=TOP, width=355, height=315)
    MSG_LABEL.lift()                                            # Passe le message par-dessus le tableau de jeu

# Fonction permettant de cacher le message de victoire ou de défaite
def hide_message():
    MSG_LABEL.place_forget()                                    # Supprime l'image de victoire ou de défaite si elle est affichée
    BT_CONTINUE.place_forget()                                  # Supprime le bouton Continue s'il est affiché


# Apparition aléatoire d'une tuile de 2 ou de 4 dans le tableau de jeu
def spawn_tile():
    empty = [(line, col) for line in range(4) for col in range(4) if NUMBER[line][col] == 0]
    if empty:
        line, col = random.choice(empty)
        NUMBER[line][col] = random.choice(RANDOM_LIST)

# Tasse une rangée de 4 cases vers le début de la liste et fusionne les tuiles identiques
def tasse_4(row):
    global SCORE
    tiles = [x for x in row if x != 0]                          # Enlève les cases vides
    result = []
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:     # Deux tuiles identiques : fusion
            result.append(tiles[i] * 2)
            SCORE += tiles[i] * 2
            i += 2
        else:
            result.append(tiles[i])
            i += 1
    result += [0] * (4 - len(result))                           # Complète avec des cases vides
    return result

# Déplacement des tuiles vers la gauche, la droite, le haut et le bas
def move_left():
    for line in range(4):
        NUMBER[line] = tasse_4(NUMBER[line])

def move_right():
    for line in range(4):
        NUMBER[line] = tasse_4(NUMBER[line][::-1])[::-1]

def move_up():
    for col in range(4):
        new = tasse_4([NUMBER[line][col] for line in range(4)])
        for line in range(4):
            NUMBER[line][col] = new[line]

def move_down():
    for col in range(4):
        new = tasse_4([NUMBER[line][col] for line in range(3, -1, -1)])
        for line in range(4):
            NUMBER[3 - line][col] = new[line]

# Vérifie s'il reste au moins un mouvement possible
def can_move():
    for line in range(4):
        for col in range(4):
            if NUMBER[line][col] == 0:
                return True
            if col < 3 and NUMBER[line][col] == NUMBER[line][col + 1]:
                return True
            if line < 3 and NUMBER[line][col] == NUMBER[line + 1][col]:
                return True
    return False


# Écran de victoire
def game_win():
    ROOT.unbind("<Key>")                                        # Désactive les touches du clavier pour empêcher le joueur de continuer à jouer après la victoire
    show_message("Bravo !\nTu as atteint 2048 !")
    BT_CONTINUE.place(relx=0.5, y=TOP + 220, anchor="n")
    BT_CONTINUE.lift()

# Écran de défaite
def game_over():
    ROOT.unbind("<Key>")                                        # Désactive les touches du clavier pour empêcher le joueur de continuer à jouer après la défaite
    show_message(f"Perdu !\nPlus aucun mouvement.\n\nScore : {SCORE}")

# Fonction permettant de continuer la partie après la victoire
def continu():
    hide_message()
    ROOT.bind("<Key>", move)                                    # Réactive les touches du clavier pour jouer

# Remise à 0 du jeu (restart)
def restart():
    global NUMBER, SCORE, WIN
    SCORE = 0
    WIN = False
    NUMBER = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    spawn_tile()
    spawn_tile()
    hide_message()
    ROOT.bind("<Key>", move)                                    # Lie les touches du clavier à la fonction move() pour permettre le déplacement des tuiles
    display()                                                   # Appelle la fonction display() pour afficher les tuiles de jeu initiales

# Fonction permettant de déplacer les tuiles dans le tableau de jeu
def move(event):
    global BEST, WIN
    touch = event.keysym.lower()                                # "Left" devient "left", "A" devient "a"
    save = copy.deepcopy(NUMBER)                                # Sauvegarde de l'état actuel du tableau de jeu avant le mouvement

    if touch in ("a", "left"):
        move_left()
    elif touch in ("d", "right"):
        move_right()
    elif touch in ("w", "up"):
        move_up()
    elif touch in ("s", "down"):
        move_down()
    else:
        return                                                  # Autre touche : on ne fait rien

    if save == NUMBER:                                          # Vérifie si le tableau de jeu a changé après le mouvement
        return

    spawn_tile()                                                # Fait apparaître une nouvelle tuile après le mouvement
    if SCORE > BEST:
        BEST = SCORE
        save_best()
    display()

    if not WIN and any(2048 in line for line in NUMBER):        # Vérifie si le joueur a gagné (une seule fois par partie)
        WIN = True
        game_win()
    elif not can_move():                                        # Vérifie si le joueur a perdu
        game_over()


# Label de titre du jeu
LABEL_TITLE = Label(ROOT, text="2048 - StaringLow Edition", font=("Arial", 20, "bold"), bg="#AA00FF", fg="white")
LABEL_TITLE.place(relx=0.5, y=45, anchor="n")

# Label pour afficher le score
LABEL_SCORE = Label(ROOT, text="Score: 0", font=("Arial", 16), bg="#AA00FF", fg="white")
LABEL_SCORE.place(x=10, y=10)

# Label pour afficher le score maximum
LABEL_SCORE_MAX = Label(ROOT, text="Score max: 0", font=("Arial", 16), bg="#AA00FF", fg="white")
LABEL_SCORE_MAX.place(x=220, y=10)

# Cases du tableau de jeu
for line in range(4):
    for col in range(4):
        # Construction de chaque case sans la placer
        TABLE[line][col] = Label(ROOT, width=7, height=3, borderwidth=1, relief="solid", font=("Arial", 15))
        # Placement de chaque case dans la fenêtre par ses coordonnées en pixels
        TABLE[line][col].place(x=25 + WIDTH * col, y=TOP + HEIGHT * line)

# Crée un label qui permet de faire apparaître une image sur tkinter
# IMG_LABEL = Label(ROOT, image=IMG_WIN, width=350, height=320, relief="solid")

# Label pour afficher le message de victoire ou de défaite (créé après les cases pour passer par-dessus)
MSG_LABEL = Label(ROOT, font=("Arial", 18, "bold"), bg="#AA00FF", fg="white", relief="solid", borderwidth=2, justify="center")

# Bouton permettant de restart le jeu
BT_RESTART = Button(ROOT, text="Restart", command=restart, font=("Arial", 12), bg="#AA00FF", fg="white")
BT_RESTART.place(relx=0.5, y=450, anchor="n")

# Bouton permettant de continuer le jeu après la victoire
BT_CONTINUE = Button(ROOT, text="Continue", command=continu, font=("Arial", 12), bg="#AA00FF", fg="white")

# Appel des fonctions pour le fonctionnement du jeu
BEST = load_best()
restart()
ROOT.mainloop() # Boucle principale de la fenêtre de jeu
