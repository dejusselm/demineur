import tkinter as tk  # module d'interface graphique
import random
import demineur_final as d

# variables globales
grille_jeu = d.generation()
grille_etats = d.grille_etat()
bombe = False
decouvertes = []


def tracer_case(i, j , couleur):
    """Fonction qui trace un carré.
    Paramètres:
        i et j : int, les coordonnées du coin supérieur gauche du carré
        couleur : str, la couleur de remplissage du carré, sous forme hexadcimale
        """
    fond.create_rectangle(26*i + 50, 26*j + 50, 26*i + 75, 26*j + 75, width=2, outline="black", fill=couleur)


def dessiner_grille():
    """Fonction qui dessine la grille de jeu de taille NxN."""
    for i in range(d.N):
        for j in range(d.N):
            if grille_etats[i][j] == 'X':
                tracer_case(j, i, "blue")
            elif grille_etats[i][j] == 'B':
                tracer_case(j, i, "red")
                fond.create_text(j*26+62, i*26+62, text ='B', fill = "black")
            elif grille_etats[i][j] == 'D':
                tracer_case(j, i, "yellow")
                fond.create_text(j*26+62, i*26+62, text ='D', fill = "black")
            elif grille_etats[i][j] == '.':
                tracer_case(j, i, "green")
            else:
                print('ok')
                tracer_case(j, i, "green")
                fond.create_text(j*26+62, i*26+62, text =str(grille_etats[i][j]), fill = "black")


def action(event):
    x = event.x
    y = event.y
    i = (x-50)//26
    j = (y-50)//26
    if i >=0 and i <= d.N - 1 and  j >=0 and j <= d.N - 1 :
        jeu("left", j, i)


def drapeau(event):
    x = event.x
    y = event.y
    i = (x-50)//26
    j = (y-50)//26
    if i >=0 and i <= d.N - 1 and  j >=0 and j <= d.N - 1 :
        jeu("right", j, i)

def fin_jeu(perdu):
    if perdu:
        dialogue.config(text="BOUUMM !")
        consigne.place_forget()
        resultat.place_forget()
    elif len(decouvertes) == d.N*d.N - d.B:
        dialogue.config(text="Bien joué démineur !")
        consigne.place_forget()
        resultat.place_forget()

def jeu(clic, i, j):
    global bombe
    if (i, j) not in decouvertes:
        if clic == 'right':
            grille_etats[i][j] = 'D'
        elif clic == 'left':
            if grille_jeu[i][j] == 9:
                bombe = True
                grille_etats[i][j] = 'B'
            elif grille_jeu[i][j] != 0:
                grille_etats[i][j] = grille_jeu[i][j]
                decouvertes.append((i, j))
            elif grille_jeu[i][j] == 0:
                d.cascade(i, j, decouvertes, grille_jeu, grille_etats)
        dessiner_grille()  # redessiner la grille mise à jour
        fin_jeu(bombe)     # vérifier la fin du jeu



# la fenêtre graphique
WIDTH = d.N*35 + 300  # largeur de la fenêtre en fonction de N
HEIGHT = d.N*35 + 20  # hauteur de la fenêtre en fonction de N
fenetre = tk.Tk()
fenetre.title("Démineur")
fenetre.geometry(str(WIDTH) + "x" + str(HEIGHT))

# Canvas sur lequel on dessine
fond = tk.Canvas(fenetre, width = WIDTH - 250, height = HEIGHT, bg = "white")
fond.place(x = 0, y = 0)

# Zones textes : consignes
dialogue = tk.Label(fenetre, text = "Trouvez les bombes", bg = "white", font=('arial', 10))
dialogue.place(x = WIDTH - 230, y = 30)
consigne = tk.Label(fenetre, text = "clic gauche = révéler la case", bg = "white", font=('arial', 10))
consigne.place(x=WIDTH - 220, y=50)
resultat = tk.Label(fenetre, text = "clic droit = poser un drapeau", bg = "white", font=('arial', 10))
resultat.place(x = WIDTH - 220, y = 70)

# Dessin de la grille de jeu
dessiner_grille()

# évènements que l'on attend
fenetre.bind("<ButtonPress-1>", action)
fenetre.bind("<ButtonPress-3>", drapeau)

print(d.N)
# boucle qui tourne tant que la fenêtre est ouverte
fenetre.mainloop()