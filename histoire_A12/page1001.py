from OUTILS.importation import *
import os

def page1001(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une séparation entre l'introduction et le début de la partie
    interface.interface()
    action : str = ""

    description = [] #Description du lieu
    map.narrateur(gameState, description)

    interface_fonctionne = True
    while interface_fonctionne:
        action = str(input(""))
        if action == "I" or action == "i":
            interface.ouvrir_inventaire(gameState)
        elif action =="M" or action =="m":
            interface.ouvrir_map(gameState)
        elif action == "D" or action == "d":
            res, deplacement_reussi = map.move(gameState,gameState["ID_map"])
            if deplacement_reussi:
                interface_fonctionne = False
        elif action =="C" or action =="c":
            res = gameState["ID_map"]
            combat.combat(gameState, "goblin")
        else:
            print("Appuyer sur une touche valable")
    
    return res