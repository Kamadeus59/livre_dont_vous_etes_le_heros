
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1112(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
     #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Une femme se tient en face du pont qu'il faut traverser pour aller vers le désert.",
        "Elle est marqué de tatouage de nuages bleu.",
        "Elle est armé, un kunai et un kama.",
        "Elle a l'air de vous attendre patiemment.",
        "Un sourire narquois sur son visage elle s'avance vers vous pour vous parler",
        "------------------------------------------------------"
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Continuer à Parler a la femme (C)", "Jaune", 100), *interface.interface_de_base()])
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
        elif action=="C" or action == "c":
            personnages_non_joueurs.dialoguer_avec_PNJ("Akali", gameState)
            combat_akali = combat.combat(gameState, "Akali")
            if combat_akali == -1:
                affichage_texte.afficher(["Reviens me voir quand tu pourras m'oposer un peu de résistance"])
            elif combat_akali == "fuite":
                affichage_texte.afficher(["Vous avez osez fuir devant cette ennemi, malheureusement pour vous c'est une assassine de renom, elle vous a donc tuer dans votre fuite."])
                res = -1
                interface_fonctionne = False
            else: 
                affichage_texte.afficher(["Suite à votre victoire vous pouvez récupèrer son kama et son kunai comme arme.",
                                         "Voulez vous récupérer ses armes ? Y/N"])
                demande = input("")
                if demande == "Y":
                    gameState["inventaire"][0] = "kama et le kunais"
                elif demande == "N":
                    print("Vous pouvez avancer")
                else:
                    ascii_attention.choix_non_valide()
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Continuer à Parler a la femme (C)", "Jaune", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
