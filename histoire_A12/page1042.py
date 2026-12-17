
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1042(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une séparation entre l'introduction et le début de la partie
    interface.interface() #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Une fois arrivé au sommet de la montagne, vous découvrez un paysage à couper le souffle.",
        "Les nuages s'étendent à perte de vue, et le soleil se couche à l'horizon, peignant le ciel de couleurs flamboyantes.",
        "Du coin de l'oeil, vous apercevez une silhouette qui se détache sur le ciel rougeoyant.",
        "Une femme se tient là, elle semble faire des mouvements étranges, comme si elle dansait avec le vent.",
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Parler à la femme (P)", "Jaune", 100), *interface.interface_de_base()])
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
        elif action=="P" or action=="p": #Si l'utilisateur appuie sur P : parler à la femme
            personnages_non_joueurs.dialoguer_avec_PNJ(gameState, "Sage")
            affichage_texte.afficher(["Ayant appris l'art du calme, vous décidez de repartir, et de continuer votre aventure. Cap vers le village du nord est."])
            affichage_texte.afficher(["Votre vie maximum augmente de 10 points."])
            gameState["vie_max"] += 10
            gameState["vie"] += 10
            affichage_texte.afficher(["Votre vie actuelle est de " + str(gameState["vie"]) + " points."])
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Parler à la femme (P)", "Jaune", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
