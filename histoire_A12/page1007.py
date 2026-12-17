
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1007(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Une épée est plantée dans le lac de glace",
        "Vous vous approchez de l'épée."
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Retirer l'épée", "Rouge clair", 100), *interface.interface_de_base()])
    interface_fonctionne = True #Si cette variable est True : On reste sur cette page. Sinon : on passe à la prochaine.
    while interface_fonctionne:
        action = str(input(strings.Input()))    #Récupérer le choix du joueur
        if action == "I" or action == "i":          #Afficher l'inventaire
            interface.ouvrir_inventaire(gameState)
        elif action =="M" or action =="m":#Afficher la carte
            interface.ouvrir_map(gameState)
        elif action == "D" or action == "d":#Se déplacer sur la carte
            res, deplacement_reussi = move(gameState,gameState["ID_map"])
            if deplacement_reussi:
                interface_fonctionne = False
        elif action=="o": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
        elif action=="R" or action=="r": #Si l'utilisateur appuie sur R : retirer l'épée
            if "Tentacule de kraken" in gameState["inventaire"]:
                affichage_texte.afficher(["Vous retirez l'épée du lac de glace et ce grâce au tentacule de kraken.",
                                          "Voulez vous la garder ? "
                                          "Y/N"])
                input = str(input(strings.Input()))
                if input == "Y" or input == "y":
                    affichage_texte.afficher(["Vous décidez de garder l'épée du lac de glace.",
                                              "Vous décidez de repartir, et de continuer votre aventure."])
                    gameState["inventaire"][0] = ("Épée du lac de glace")
                    gameState["inventaire"].remove("Tentacule de kraken")
                elif input == "N" or input == "n":
                    affichage_texte.afficher(["Vous décidez de ne pas garder l'épée du lac de glace.",
                                              "Vous décidez de repartir, et de continuer votre aventure."])
                else:
                    ascii_attention.choix_non_valide()
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Retirer l'épée", "Rouge clair", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
