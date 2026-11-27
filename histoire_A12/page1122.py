
from OUTILS.map import *
from OUTILS import interface
import os

def page1122(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface()
    print("hey, c'est le début de l'aventure !")
    print("Vous êtes dans un petit village cool")
    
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
            res  = int(nom_page_courante(gameState) + "1")
            interface_fonctionne = False
            
        else:
            print("Appuyer sur une touche valable")

    
    return res
