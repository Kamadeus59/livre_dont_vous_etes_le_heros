
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1121(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie

    action : str = "" #Initialiser le choix de l'utilisateur
    description_arriver = [
        "Vous êtes dans une rue, à l'intérieur de la ville"
    ] #Description du lieu
    narrateur(gameState, description_arriver) #Afficher la narration
    interface.interface([interface.dic_interface("Observer les alentours (O)", "Vert", 100), *interface.interface_de_base()]) #Afficher l'interface par défaut #Afficher l'interface par défaut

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
        elif action=="o" or action == "O": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            description = [
                "Il y a des passants autour de vous.",
                "Il n'ont pas l'air de vouloir être déranger.",
                "Il y a aussi des boutiques.",
                "Elles sont fermées.",
                "Vous voyez le chateau du village, qui est au Sud."
            ]
            affichage_texte.afficher(description)
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Observer les alentours (O)", "Vert", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
