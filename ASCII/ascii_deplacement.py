import re #autorisé par le professeur

def creer_encadre(texte : str, largeur : int):
    '''
    Crée un encadré ASCII autour du texte donné avec la largeur spécifiée.
    '''
    # Généré par IA 
    texte_visible = re.sub(r'\033\[[0-9;]*m', '', texte) #Permet de retirer les codes ANSI du texte pour calculer correctement la largeur. (Sinon ça prend les \033 comme si c'était des caractères visibles)
    espaces = largeur - 2 - len(texte_visible)

    gauche = espaces // 2
    droite = espaces - gauche

    haut = "╭" + "─" * (largeur - 2) + "╮"
    milieu = "│" + " " * gauche + texte + " " * droite + "│"
    bas = "╰" + "─" * (largeur - 2) + "╯"

    return [haut, milieu, bas]

def afficher_directions():
    '''
    Affiche les quatre directions sous forme d'encadrés.
    '''

    largeur = 20
    espace = 16

    # Création des quatre encadrés
    nord = creer_encadre("↑ NORD (Z)", largeur)
    ouest = creer_encadre("← OUEST (Q)", largeur)
    est = creer_encadre("EST → (D)", largeur)
    sud = creer_encadre("↓ SUD (S)", largeur)

    # Affichage du Nord
    for i in range(3):
        print(" " * (largeur - 2) + nord[i])

    # Affichage de l'Ouest et de l'Est
    for i in range(3):
        print(ouest[i] + " " * espace + est[i])

    # Affichage du Sud
    for i in range(3):
        print(" " * (largeur - 2) + sud[i])