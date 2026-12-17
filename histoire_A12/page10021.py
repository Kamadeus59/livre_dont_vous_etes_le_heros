from OUTILS.map import *
from OUTILS import interface
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page10021(gameState: dict) -> int:
    res = -2

    affichage_texte.afficher(["Vous vous approchez de l'autel.",
                              "En son centre, vous observez un bijou mystérieux, cependant il est brisé."
                              "Peut être pouvez vous le réparer ?"])
    interface.interface([interface.dic_interface("Essayer de réparer le bijou (R)", "Magenta", 100)])
    réponse = input("")
    if réponse == "R" or réponse == "r":
        if "Branche de liche" in gameState["inventaire"]:
            affichage_texte.afficher(["Vous utilisez la branche de liche pour réparer le bijou.",
                                      "Le bijou est réparé !"])
            gameState["inventaire"].remove("Branche de liche")
            gameState["inventaire"].append("Bijou mystérieux")
            res = 1002
        else:
            affichage_texte.afficher(["Vous n'avez pas ce qu'il faut pour réparer le bijou.",
                                      "Vous décidez de repartir."])
            res = 1002
            
    gameState["ID_map"] = 10021
    return res
