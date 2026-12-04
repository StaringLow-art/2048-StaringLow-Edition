"""
Auteur              :   StaringLow-art
Projet              :   2048 - StaringLow Edition
Date de création    :   03.12.2026
Version             :   1.0.0 (gauche = Version fini et stable, centre = Ajout d'une bonne fonctionnalité dans le jeu, droite = micro modification)
Description         :   Ce code est une reprise d'un projet que j'avais réalisé au cours de mon apprentissage. Le projet n'étant pas fini, j'ai décidé de le reprendre et de l'améliorer.
                        Le jeu reprend les principes du jeu 2048, refait à ma façon.
"""

# Import
import tkinter as tk
import random
import copy
import os
import sys

# Chemins des fichiers, calculés à partir du dossier du jeu (fonctionne peu importe d'où le jeu est lancé)
if getattr(sys, "frozen", False):                                               # Jeu lancé depuis le .exe
    BASE_DIR = sys._MEIPASS                                                     # Dossier temporaire contenant les fichiers inclus dans le .exe (icône)
    BEST_FILE = os.path.join(os.path.dirname(sys.executable), "best_score.txt") # Meilleur score sauvegardé à côté du .exe
else:                                                                           # Jeu lancé avec python main.py
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))                      # Dossier où se trouve main.py
    BEST_FILE = os.path.join(BASE_DIR, "sources", "best_score.txt")             # Fichier où le meilleur score est sauvegardé
ICON_FILE = os.path.join(BASE_DIR, "sources", "media", "icons", "low_size_logo.ico")

# Configuration de la fenêtre de jeu
root = tk.Tk()
root.geometry("400x500")
root.resizable(False, False)                                    # Bloque la possibilité de redimensionner la fenêtre de jeu
root.title('2048 - StaringLow Edition')
try:
    root.iconbitmap(ICON_FILE)                                  # Icône de la fenêtre de jeu
except tk.TclError:
    pass                                                        # Icône introuvable ou format non supporté : le jeu se lance sans
root.config(bg="#AA00FF")

# Constantes (ne changent jamais pendant la partie)
RANDOM_LIST = [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4]           # Liste permettant de faire apparaître des 2 ou des 4 dans le jeu
WIDTH = 90                                                      # Espacement horizontal des étiquettes
HEIGHT = 80                                                     # Espacement vertical des étiquettes
TOP = 100                                                       # Position verticale de la première ligne du tableau de jeu

# Dictionnaire pour les couleurs des tuiles
COLORS = {0: "#D0CECA",
          2: "#DCCBDA",
          4: "#C377BB",
          8: "#E26AD6",
          16: "#DF29CD",
          32: "#E80DD2",
          64: "#65075B",
          128: "#471564",
          256: "#7129A4",
          512: "#AF5AEB",
          1024: "#9D63C6",
          2048: "#BB84B5",
          4096: "#8B4984",
          8192: "#64155C"}

# Variables (changent pendant la partie)
score = 0       # Score actuel
best = 0        # Meilleur score (chargé au démarrage) 
win = False     # Passe à True quand le joueur atteint 2048

# Tableau 2 dimensions avec des chiffres (4x4), rempli au lancement par restart()
number = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]

# Tableau 2 dimensions avec des vides qui deviendront des labels
table = [[None, None, None, None], [None, None, None, None], [None, None, None, None], [None, None, None, None]]


# Lecture du meilleur score dans le fichier (0 si le fichier n'existe pas encore)
def load_best():
    try:
        with open(BEST_FILE, "r") as f:
            return int(f.read().strip())
    except (OSError, ValueError):
        return 0

# Sauvegarde du meilleur score dans le fichier (le fichier est créé s'il n'existe pas)
def save_best():
    try:
        os.makedirs(os.path.dirname(BEST_FILE), exist_ok=True)
        with open(BEST_FILE, "w") as f:
            f.write(str(best))
    except OSError:
        pass

# Fin de partie : met à jour et sauvegarde le meilleur score
def end_game():
    global best
    if score > best:
        best = score
        save_best()
    display()


# Affichage des tuiles de jeu (2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192) et des scores
def display():
    for line in range(4):
        for col in range(4):
            var = number[line][col]
            color = COLORS.get(var, "#3C0A36")                        # Couleur de secours au-delà de 8192
            if var == 0:
                table[line][col].config(bg=color, text="")
            else:
                table[line][col].config(bg=color, text=var)
    label_score.config(text=f"Score: {score}")                          # Met à jour le score affiché
    label_score_max.config(text=f"Score max: {max(score, best)}")       # Met à jour le score maximum affiché

# Fonction permettant de faire apparaître un message de victoire ou de défaite
def show_message(text):
    msg_label.config(text=text)
    msg_label.place(x=25, y=TOP, width=355, height=315)
    msg_label.lift()    # Passe le message par-dessus le tableau de jeu

# Fonction permettant de cacher le message de victoire ou de défaite
def hide_message():
    msg_label.place_forget()    # Supprime le message de victoire ou de défaite s'il est affiché
    bt_continue.place_forget()  # Supprime le bouton Continue s'il est affiché


# Apparition aléatoire d'une tuile de 2 ou de 4 dans le tableau de jeu
def spawn_tile():
    empty = [(line, col) for line in range(4) for col in range(4) if number[line][col] == 0]
    if empty:
        line, col = random.choice(empty)
        number[line][col] = random.choice(RANDOM_LIST)

# Tasse une rangée de 4 cases vers le début de la liste et fusionne les tuiles identiques
def tasse_4(row):
    global score
    tiles = [x for x in row if x != 0]   # Enlève les cases vides
    result = []
    i = 0
    while i < len(tiles):
        if i + 1 < len(tiles) and tiles[i] == tiles[i + 1]:  # Deux tuiles identiques : fusion
            result.append(tiles[i] * 2)
            score += tiles[i] * 2
            i += 2
        else:
            result.append(tiles[i])
            i += 1
    result += [0] * (4 - len(result))    # Complète avec des cases vides
    return result

# Déplacement des tuiles vers la gauche, la droite, le haut et le bas
def move_left():
    for line in range(4):
        number[line] = tasse_4(number[line])

def move_right():
    for line in range(4):
        number[line] = tasse_4(number[line][::-1])[::-1]

def move_up():
    for col in range(4):
        new = tasse_4([number[line][col] for line in range(4)])
        for line in range(4):
            number[line][col] = new[line]

def move_down():
    for col in range(4):
        new = tasse_4([number[line][col] for line in range(3, -1, -1)])
        for line in range(4):
            number[3 - line][col] = new[line]

# Vérifie s'il reste au moins un mouvement possible
def can_move():
    for line in range(4):
        for col in range(4):
            if number[line][col] == 0:
                return True
            if col < 3 and number[line][col] == number[line][col + 1]:
                return True
            if line < 3 and number[line][col] == number[line + 1][col]:
                return True
    return False


# Écran de victoire
def game_win():
    root.unbind("<Key>")                                        # Désactive les touches du clavier pour empêcher le joueur de continuer à jouer après la victoire
    show_message("Bravo !\nTu as atteint 2048 !")
    bt_continue.place(relx=0.5, y=TOP + 220, anchor="n")
    bt_continue.lift()

# Écran de défaite
def game_over():
    root.unbind("<Key>")                                        # Désactive les touches du clavier pour empêcher le joueur de continuer à jouer après la défaite
    end_game()                                                  # Sauvegarde le meilleur score
    show_message(f"Perdu !\nPlus aucun mouvement.\n\nScore : {score}")

# Fonction permettant de continuer la partie après la victoire
def continu():
    hide_message()
    root.bind("<Key>", move)                                    # Réactive les touches du clavier pour jouer

# Remise à 0 du jeu (restart)
def restart():
    global number, score, win
    end_game()                                                  # La partie en cours se termine : sauvegarde du meilleur score
    score = 0
    win = False
    number = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    spawn_tile()
    spawn_tile()
    hide_message()
    root.bind("<Key>", move)                                    # Lie les touches du clavier à la fonction move() pour permettre le déplacement des tuiles
    display()                                                   # Appelle la fonction display() pour afficher les tuiles de jeu initiales

# Fermeture de la fenêtre : sauvegarde du meilleur score avant de quitter
def on_close():
    end_game()
    root.destroy()

# Fonction permettant de déplacer les tuiles dans le tableau de jeu
def move(event):
    global win
    touch = event.keysym.lower()                                # "Left" devient "left", "A" devient "a"
    save = copy.deepcopy(number)                                # Sauvegarde de l'état actuel du tableau de jeu avant le mouvement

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

    if save == number:                                          # Vérifie si le tableau de jeu a changé après le mouvement
        return

    spawn_tile()                                                # Fait apparaître une nouvelle tuile après le mouvement
    display()

    if not win and any(2048 in line for line in number):        # Vérifie si le joueur a gagné (une seule fois par partie)
        win = True
        game_win()
    elif not can_move():                                        # Vérifie si le joueur a perdu
        game_over()


# Label de titre du jeu
label_title = tk.Label(root, text="2048 - StaringLow Edition", font=("Arial", 20, "bold"), bg="#AA00FF", fg="white")
label_title.place(relx=0.5, y=45, anchor="n")

# Label pour afficher le score
label_score = tk.Label(root, text="Score: 0", font=("Arial", 16), bg="#AA00FF", fg="white")
label_score.place(x=10, y=10)

# Label pour afficher le score maximum
label_score_max = tk.Label(root, text="Score max: 0", font=("Arial", 16), bg="#AA00FF", fg="white")
label_score_max.place(x=220, y=10)

# Cases du tableau de jeu
for line in range(4):
    for col in range(4):
        # Construction de chaque case sans la placer
        table[line][col] = tk.Label(root, width=7, height=3, borderwidth=1, relief="solid", font=("Arial", 15))
        # Placement de chaque case dans la fenêtre par ses coordonnées en pixels
        table[line][col].place(x=25 + WIDTH * col, y=TOP + HEIGHT * line)

# Label pour afficher le message de victoire ou de défaite (créé après les cases pour passer par-dessus)
msg_label = tk.Label(root, font=("Arial", 18, "bold"), bg="#AA00FF", fg="white", relief="solid", borderwidth=2, justify="center")

# Bouton permettant de restart le jeu
bt_restart = tk.Button(root, text="Restart", command=restart, font=("Arial", 12), bg="#AA00FF", fg="white")
bt_restart.place(relx=0.5, y=450, anchor="n")

# Bouton permettant de continuer le jeu après la victoire
bt_continue = tk.Button(root, text="Continue", command=continu, font=("Arial", 12), bg="#AA00FF", fg="white")

# Appel des fonctions pour le fonctionnement du jeu
best = load_best()
restart()
root.protocol("WM_DELETE_WINDOW", on_close)    # Sauvegarde le meilleur score à la fermeture de la fenêtre
root.mainloop() # Boucle principale de la fenêtre de jeu
