
from OUTILS.map import *
from OUTILS import interface
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page11221(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une s�paration entre l'introduction et le d�but de la partie
    affichage_texte.afficher(["Vous êtes entrés dans la taverne."])
    dialoguer_avec_PNJ("Tavernier",gameState)
    gameState["ID_map"] = 11221
    res = 1122

    
    return res
