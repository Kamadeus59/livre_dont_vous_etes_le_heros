
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)
import time
def page1144(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Vous avez pris votre courage à deux mains et êtes entrés dans le trou.",
        "Dedans vous vosu rendez compte que c'est un tunnel qui menne vers un endroit qui semble illuminé.",
        "Plus vous avancez dans le chemin plus il fait chaud.",
        "Au bout du tunnel, vous voyez une arme.",
        "Elle brille et est entouré de feu.",
        "Vous hésitez à la prendre."
    ]
    affichage_texte.afficher(description) #Afficher la narration
    interface.interface([interface.dic_interface("Prendre l'arme (P)", "Rouge", 100), interface.dic_interface("Partir sans (Q)", "Vert", 100)])
    action = str(input(strings.Input()))
    if action == "P" or action == "p":
        gameState["inventaire"][0] == "épée des flammes"
        affichage_texte.afficher(["Vous obtenez l'épée des flammes.",
                                  "Elle semble tellement parfaite...",
                                  "Vous avez hate de l'utiliser en combat."])
        time.sleep(2)
        res = 1138
    elif action == "Q" or action == "q":
        affichage_texte.afficher(["Vous partez"])
        res = 1138
    else:
        ascii_attention.choix_non_valide()


    return res
