'''
Version de la page 1 pour les tests
'''
import time
from OUTILS.importation import *

def page1(gameState: dict) -> int:
    """
    Affiche la présentation du jeu.
    """
    os.system("cls")
    nom: str = input("Quel est votre nom ? ")
    gameState["nom"] = nom
    ascii_titre.titre()
    time.sleep(5)
    res = 1122

    return res
