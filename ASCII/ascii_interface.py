
import re

def creer_encadre(texte, largeur):
    '''
    Crée un encadré ASCII autour du texte donné avec la largeur spécifiée.
    '''
    texte_visible = re.sub(r'\033\[[0-9;]*m', '', texte)
    espaces = largeur - 2 - len(texte_visible)

    gauche = espaces // 2
    droite = espaces - gauche

    haut = "╭" + "─" * (largeur - 2) + "╮"
    milieu = "│" + " " * gauche + texte + " " * droite + "│"
    bas = "╰" + "─" * (largeur - 2) + "╯"

    return [haut, milieu, bas]

def actions_autorises(liste):
    map_box = creer_encadre("\033[36mMAP ( M )\033[0m", 18)
    deplacement_box = creer_encadre("\033[31mSE DEPLACER ( D )\033[0m", 54)
    inventaire_box = creer_encadre(" \033[38;5;94mINVENTAIRE ( I )\033[0m", 24)
    action_possible_box = creer_encadre("\033[32mACTION POSSIBLE ( A )\033[0m", 54)

    dic_actions = {
        "1": map_box,
        "2": deplacement_box,
        "3": inventaire_box,
        "4": action_possible_box
    }

    liste_rendu = []
    for valeur in liste:
        liste_rendu.append(dic_actions[valeur])
    return liste_rendu
        
        


def afficher_menu(options=[]):
    '''
    Affiche le menu selon les actions autorisées.
    '''

    if options == []:
        options = ["1", "2", "3", "4"]

    actions = actions_autorises(options)

    # On récupère les encadrés dans leur ordre d'origine.
    dic_actions = {
        "1": creer_encadre("\033[36mMAP ( M )\033[0m", 18),
        "2": creer_encadre("\033[31mSE DEPLACER ( D )\033[0m", 54),
        "3": creer_encadre(" \033[38;5;94mINVENTAIRE ( I )\033[0m", 24),
        "4": creer_encadre("\033[32mACTION POSSIBLE ( A )\033[0m", 54)
    }

    # ACTION POSSIBLE au-dessus si elle est autorisée.
    if "4" in options:
        for ligne in dic_actions["4"]:
            print(" " * 22 + ligne)

    # Les trois autres encadrés côte à côte.
    autres = [dic_actions[x] for x in options if x in ("1", "2", "3")]

    for i in range(3):
        print("    ".join(box[i] for box in autres))

