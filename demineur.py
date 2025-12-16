import random

# variables globales
N = 7  # taille de la grille carrée
B = 4  # nombre de bombes dans la grille


def voisins(i, j):
    """Fonction qui renvoie les coordonnées des cases voisines de celle dont
    on donne les coordonnées en paramètres, dans une grille de taille NxN.
    Paramètres:
        i et j : int, des entiers compris enter 0 et N - 1 inclus
    Sortie:
        tab: list un tableau contenant des couples d'entiers
    """
    tab = []
    if i > 0:
        tab.append((i - 1, j))
        if j > 0:
            tab.append((i - 1, j - 1))
        if j < N - 1:
            tab.append((i - 1, j + 1))
    if i < N - 1:
        tab.append((i + 1, j))
        if j > 0:
            tab.append((i + 1, j - 1))
        if j < N - 1:
            tab.append((i + 1, j + 1))
    if j > 0:
        tab.append((i, j - 1))
    if j < N - 1:
        tab.append((i, j + 1))
    return tab


def incremente_voisins(tab, i, j):
    """fonction qui incrémente la valeurs des cases voisines de celle dont
    on donne les coordonnées et qui contient une bombe.
    Paramètres:
        i et j : int, des entiers compris enter 0 et N - 1 inclus
    """
    liste_voisins = voisins(i, j)
    for x, y in liste_voisins:
        if tab[x][y] != 9:
            tab[x][y] = tab[x][y] + 1


def generation():
    """Fonction qui crée une grille de démineur de taille NxN, contenant B bombes.
    Sortie:
        tab: list, un tableau de tableaux, contenant des entiers compris entre
        0 et 9, compris.
    """
    tab = [[0 for _ in range(N)] for _ in range(N)]
    compteur = 0
    while compteur < B:
        i = random.randint(0, N - 1)
        j = random.randint(0, N - 1)
        if tab[i][j] != 9:
            tab[i][j] = 9
            compteur = compteur + 1
            incremente_voisins(tab, i, j)
    return tab


def afficher_grille(tab):
    """Fonction qui affiche l'état du jeu en numérotant les lignes et les
     colonnes.
    Paramètres:
        tab: list, grille du jeu
     """
    ligne = '   '
    for k in range(N):
        ligne = ligne + str(k)
    print(ligne)
    for i in range(len(tab)):
        print(i, ' ', end='')
        for j in range(len(tab[i])):
            print(tab[i][j], end="")
        print()
    print()


def grille_etat():
    """Fonction qui crée une grille indiquant l'état des cases du jeu ('X' : case
      non révélée , 'D': un drapeau a été posé sur la case, '.': on a révélé une
       case sans bombe parmi les cases qui lui sont adjacentes ,
    'B': on a révélé une case contenant une bombe.)
    Elle ne contient que des 'X' au départ.
    Sortie:
        tableau de tableaux (type list) de taille NxN
    """
    return [['X' for _ in range(N)] for _ in range(N)]


def proposition():
    """Fonction qui demande au joueur de choisir une case, et s'il veut y déposer
    un drapeau ou bien la révéler.
    Sorties:
        tuple : i, j les coordonnées de la case sélectionnée, puis le caractère
        'd' ou le caractère 'r' pour indiquer le dépôt d'un drapeau ou la
        révélation de la case.
    """
    t = [i for i in range(N)]
    ligne = int(input("Indiquez la ligne choisie "))
    while ligne not in t:
        ligne = int(input("Indiquez la ligne choisie "))
    colonne = int(input("Indiquez la colonne choisie "))
    while colonne not in t:
        colonne = int(input("Indiquez la colonne choisie "))
    choix = input("Que choisissez-vous : poser un drapeau (d) ou découvrir la case (r)")
    return ligne, colonne, choix


def cascade(i, j, decouvertes, grille_jeu, grille_etats):
    """Fonction qui modifie la grille d’états du jeu en révélant toutes les
    cases adjacentes à la case de coordonnées (i, j), et de manière récursive,
    leurs cases adjacentes si celles-ci n’ont pas de bombe dans leur voisinage.
    Paramètres:
        i et j: int, les coordonnées de la case choisie, entre 0 et N-1 ; la
    case n'a pas de bombe parmi ses cases adjacentes
    decouvertes : list, un tableau de tuples contenant les coordonnées des cases
    révélées lors du jeu
        grille_jeu et  grille_etats: list, les tableau représentant la grille du
        démineur et la grille d'états du jeu
    """
    if (i, j) not in decouvertes:
        decouvertes.append((i, j))
        grille_etats[i][j] = '.'
        liste_voisins = voisins(i, j)
        for v in liste_voisins:
            if v not in decouvertes:
                if grille_jeu[v[0]][v[1]] == 0:
                    cascade(v[0], v[1], decouvertes, grille_jeu, grille_etats)
                else:
                    grille_etats[v[0]][v[1]] = grille_jeu[v[0]][v[1]]
                    decouvertes.append((v[0], v[1]))

def fin(perdu):
    """Fonction qui affiche un message de victoire ou de défaite.
    Paramètre:
        perdu: bool, un booléen indiquant si le joueur a perdu ou non
    """
    if perdu:
        print("Oups... BOOOM !")
    else:
        print("Bien joué vous êtes un grand démineur !")


def main():
    """Fonction permettant de jouer au démineur."""
    grille_jeu = generation()
    grille_etats = grille_etat()
    bombe = False
    decouvertes = []
    afficher_grille(grille_etats)
    while not bombe and len(decouvertes) < N*N - B:
        reponse = proposition()
        if (reponse[0], reponse[1]) not in decouvertes:

            if reponse[2].lower() == 'd':
                grille_etats[reponse[0]][reponse[1]] = 'D'
            elif reponse[2].lower() == 'r':
                if grille_jeu[reponse[0]][reponse[1]] == 9:
                    bombe = True
                    grille_etats[reponse[0]][reponse[1]] = 'B'
                elif grille_jeu[reponse[0]][reponse[1]] != 0:
                    grille_etats[reponse[0]][reponse[1]] = grille_jeu[reponse[0]][reponse[1]]
                    decouvertes.append((reponse[0], reponse[1]))
                elif grille_jeu[reponse[0]][reponse[1]] == 0:
                    cascade(reponse[0], reponse[1], decouvertes, grille_jeu, grille_etats)
        afficher_grille(grille_etats)
    fin(bombe)
    afficher_grille(grille_jeu)
