
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1014(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Un arbre gigantesque se dresse devant vous, ses branches s'étendant vers le ciel comme des bras protecteurs.",
        "Vous pouvez entendre le bruissement des feuilles et le chant des oiseaux qui habitent cet arbre majestueux.",
        "Il semble y avoir une ouverture à la base de l'arbre, peut-être un passage secret ou un abri pour les créatures de la forêt.",
        "Vous sentez une énergie particulière émaner de cet arbre, comme s'il était un gardien de la forêt, veillant sur tous ceux qui s'y aventurent.",
        "Vous pouvez également remarquer des racines épaisses qui s'entrelacent autour de l'arbre, formant un réseau complexe qui pourrait cacher des trésors ou des secrets anciens.",
        "L'air est frais et empli du parfum des fleurs sauvages qui poussent autour de l'arbre, ajoutant à l'atmosphère mystique de cet endroit.",
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Rentrer dans l'arbre (R)", "Cyan clair", 100), *interface.interface_de_base()])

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
        elif action=="R" or action=="r": #Si l'utilisateur appuie sur R : rentrer dans l'arbre
            affichage_texte.afficher(["L'ouverture est bouché, vous ne pouvez pas entrer."])
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Rentrer dans l'arbre (R)", "Cyan clair", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
