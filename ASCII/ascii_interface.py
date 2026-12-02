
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


def afficher_menu(options=None):
    '''
    Affiche le menu selon les actions autorisées.
    '''
    if options is None:
        options = []

    options = options.copy()

    for x in ("1", "2", "3"):
        if x not in options:
            options.append(x)

    textes = { #Dictionnaire des actions possibles
        "1": "\033[36mMAP ( M )\033[0m",
        "2": "\033[31mSE DEPLACER ( D )\033[0m",
        "3": " \033[38;5;94mINVENTAIRE ( I )\033[0m",
        "4": "\033[32mACTION POSSIBLE ( A )\033[0m",
        "5": "\033[34mOBSERVER SES ALENTOURS ( B )\033[0m",
    }

    largeurs = { #Dictionnaire des largeurs de bases
        "1": 20,
        "2": 54,
        "3": 26,
        "4": 54,
        "5": 40
    }

    largeur_max = 108 # largeur max possible

    # On récupère uniquement les actions supplémentaires.
    liste_actions = []
    for action_demande in options:
        if action_demande in textes and action_demande not in ("1", "2", "3"):
            liste_actions.append(action_demande)

    # Répartition des actions sur plusieurs lignes.
    groupes = [] #Groupe de lignes, permet de revenir à la ligne si trop de cases dans une ligne
    ligne = []
    largeur_ligne = 0

    # On ajoute chaque actions 
    for action in liste_actions:
        largeur = largeurs[action]
        if ligne != []:
            largeur_ajout = largeur + 4 #Espace entre deux cases
        else:
            largeur_ajout = largeur
        if largeur_ligne + largeur_ajout > largeur_max:
            groupes.append(ligne)
            ligne = []
            largeur_ligne = 0
            largeur_ajout = largeur
        ligne.append(action)
        largeur_ligne += largeur_ajout

    if ligne != []:
        groupes.append(ligne)

    # Affichage des actions supplémentaires.
    for ligne in groupes:
        largeur_ligne = 0
        for x in ligne:
            largeur_ligne += largeurs[x]
        largeur_ligne += (len(ligne) - 1) * 4
        
        # On agrandit le dernier encadré pour remplir la ligne.
        derniere_largeur = largeur_max - largeur_ligne
        encadres = []
        for cases in ligne:
            largeur = largeurs[x]
            if cases == ligne[-1]:
                largeur += derniere_largeur
            encadres.append(creer_encadre(textes[cases], largeur))

        for i in range(3):
            ligne = []
            for box in encadres:
                ligne.append(box[i])
            print("    ".join(ligne))

    # Affichage des trois encadrés principaux EN DERNIER.
    principaux = []

    for x in ("1", "2", "3"):
        principaux.append(creer_encadre(textes[x], largeurs[x]))

    for i in range(3):
        ligne = []

        for box in principaux:
            ligne.append(box[i])

        print("    ".join(ligne))
