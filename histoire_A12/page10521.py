from OUTILS.map import *
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page10521(gameState: dict) -> int:
    res = -2

    affichage_texte.afficher(["Vous vous enfoncez dans la grotte sombre et mystérieuse...",
                              "Après quelques minutes de marche, vous arrivez dans une grande salle.",
                              "Au centre de cette salle, vous observez un autel avec un bijou mystérieux dessus.",
                              "A votre contact, un petit être sort de l'objet ?"])
    dialoguer_avec_PNJ(gameState, "Plaki")
    affichage_texte.afficher(["Les explications de Plaki était passionante.",
                              "Vous décidez de repartir, et de continuer votre aventure."])
            
    gameState["ID_map"] = 10521
    res = 1052
    return res
