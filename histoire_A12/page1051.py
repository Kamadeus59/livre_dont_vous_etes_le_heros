
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1051(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface() #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Vous voyez une hydre dans la forêt."
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Attaquer l'Hydre (H)", "Vert", 100), *interface.interface_de_base()])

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
        elif action=="H" or action=="h": #Si l'utilisateur appuie sur H : combat contre l'hydre
            combat_hydre =combat.combat(gameState, "hydre")
            if combat_hydre == -1:
                res = -1
                interface_fonctionne = False
                affichage_texte.afficher(["Vous êtes mort."])
            elif combat_hydre == "fuite":
                affichage_texte.afficher(["Vous avez fui le combat contre l'hydre."])
            else:
                affichage_texte.afficher(["Vous avez vaincu l'hydre."])
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Attaquer l'Hydre (H)", "Vert", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
