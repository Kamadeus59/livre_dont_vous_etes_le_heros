
from OUTILS.map import *
from OUTILS import interface
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page11221(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface()
    affichage_texte.afficher(["vous êtes entrés dans la boulangerie","Dans la pièce, vous êtes seul avec la boulangère."," La boulangère : 19 ans, 92i"])
    dialoguer_avec_PNJ("Mia",gameState)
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
            
        else:
            print("Appuyer sur une touche valable")

    
    return res
