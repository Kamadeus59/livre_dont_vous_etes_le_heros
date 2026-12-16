
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1101(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
     #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Un parterre de fleur magnifique s'étend autour de vous.",
        "Des fleurs d'une beauté a coupé le soufle se succéde.",
        "Vous n'en croyez pas vos yeux, c'est si beau.",
    ] #Description du lieu
    narrateur(gameState, description)
    
     #Afficher la narration

    interface.interface([interface.dic_interface("Ceuillir une fleur (C)", "Vert", 100), *interface.interface_de_base()])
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
        elif action == "C" or action == "c":
            ceuillette = [
            "Vous ramassez une fleur pour vous souvenir la prochaine fois des beautés de ce monde",
            "",
            "1 - Une fleur rouge vif, aux pétales lisses et sans aucun défaut.",
            "2 - Une fleur bleur profond, elle vous fait penser aux yeux de votre mère",
            "3 - Une fleur violette, elle n'a aucune particularité mais pourtant elle resplendi plus que n'importe quelle autre fleur"
            ]
            affichage_texte.afficher(ceuillette)
            print("")
            print("Quelle fleur voulez vous prendre ?")
            print("")
            question = str(input(""))
            print("")
            if question == "1":
                gameState["inventaire"].append("Fleur aux pétales rouges")
            elif question == "2":
                gameState["inventaire"].append("Fleur aux pétales bleus profonds")
            elif question == "3":
                gameState["inventaire"].append("Fleur aux pétales violettes")
            else: 
                ascii_attention.choix_non_valide()
            print("Votre choix vous satisfait, vous repartez à l'aventure avec encore plus d'envie")
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface()
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
