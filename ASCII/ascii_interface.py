
import re

def creer_encadre(texte : str, largeur : int):
    '''
    Crée un encadré ASCII autour du texte donné avec la largeur spécifiée.
    '''
    # Généré par IA 
    texte_visible = re.sub(r'\033\[[0-9;]*m', '', texte)
    espaces = largeur - 2 - len(texte_visible)

    gauche = espaces // 2
    droite = espaces - gauche

    haut = "╭" + "─" * (largeur - 2) + "╮"
    milieu = "│" + " " * gauche + texte + " " * droite + "│"
    bas = "╰" + "─" * (largeur - 2) + "╯"

    return [haut, milieu, bas]

def couleur_texte(texte : str, couleur : str):
    couleurs = {
    # Couleurs classiques
    "Rouge"    : f"\033[31m{texte}\033[0m",
    "Vert"     : f"\033[32m{texte}\033[0m",
    "Jaune"    : f"\033[33m{texte}\033[0m",
    "Bleu"     : f"\033[34m{texte}\033[0m",
    "Magenta"  : f"\033[35m{texte}\033[0m",
    "Cyan"     : f"\033[36m{texte}\033[0m",
    "Blanc"    : f"\033[37m{texte}\033[0m",
    "Orange"   : f"\033[38;5;208m{texte}\033[0m",
    "Noir"     : f"\033[30m{texte}\033[0m",


    # Couleurs claires
    "Gris"        : f"\033[90m{texte}\033[0m",
    "Rouge clair" : f"\033[91m{texte}\033[0m",
    "Vert clair"  : f"\033[92m{texte}\033[0m",
    "Jaune clair" : f"\033[93m{texte}\033[0m",
    "Bleu clair"  : f"\033[94m{texte}\033[0m",
    "Rose"        : f"\033[95m{texte}\033[0m",
    "Cyan clair"  : f"\033[96m{texte}\033[0m",
    "Blanc clair" : f"\033[97m{texte}\033[0m",

    # Styles de texte
    "Gras"        : f"\033[1m{texte}\033[0m",
    "Souligné"    : f"\033[4m{texte}\033[0m",
    "Italique"    : f"\033[3m{texte}\033[0m",
    "Barré"       : f"\033[9m{texte}\033[0m",
    }
    if couleur not in couleurs:
        return couleurs["Blanc"]
    return couleurs[couleur]

def afficher_menu(options = None):
    '''
    Affiche le menu selon les actions autorisées.
    '''
    if options == None:
        return 
    options = options.copy()

    largeur_max = 108 # largeur max possible
    # Répartition des actions sur plusieurs lignes.
    
    ligne = []
    groupe_de_ligne = []
    largeur_ligne = 0
    for dictionnaire in options:
        largeur = dictionnaire["largeur"]
        if largeur_ligne + largeur > largeur_max:
            groupe_de_ligne.append(ligne)
            ligne = []
            largeur_max = 108
        ligne.append(couleur_texte(dictionnaire["texte"], dictionnaire["couleur"]))
        largeur_max -= dictionnaire["largeur"]
    groupe_de_ligne.append(ligne)
    ligne = []

    for lignes in groupe_de_ligne:
        taille = (110 - 4 * (len(lignes) - 1)) // len(lignes)
        ligne_afficher = []
        for box in lignes:
            ligne_afficher.append(creer_encadre(box, taille))
        affichage = []
        for i in range(3):
            ligne2 = []
            for box in ligne_afficher:
                ligne2.append(box[i])
            print("    ".join(ligne2))
    
    
    # Affichage des trois encadrés principaux EN DERNIER.
    
