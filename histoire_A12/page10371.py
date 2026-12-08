
from OUTILS.map import *
from OUTILS import interface
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page10371(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface()
    affichage_texte.afficher(["Vous êtes entrés dans la boulangerie.","Dans la pièce, vous êtes seul avec la boulangère."])
    dialoguer_avec_PNJ("Celeste",gameState)
    action : str = ""


    interface_fonctionne = True
    while interface_fonctionne:
        action = str(input(""))
        if action == "I" or action == "i":
            interface.ouvrir_inventaire(gameState)
        elif action =="M" or action =="m":
            interface.ouvrir_map(gameState)
        elif action == "D" or action == "d":
            res, deplacement_reussi = move(gameState,gameState["ID_map"])
            if deplacement_reussi:
                interface_fonctionne = False
        elif action == "B" or action == "b":
            res  = nom_page_courante(gameState)[:-1]
            interface_fonctionne = False
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface()
        else:
            print("Appuyer sur une touche valable")

    
    return res
