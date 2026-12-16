
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)
from time import sleep
def page1066(gameState: dict) -> int:
    res : int = -2 #Valeur par défaut de res
    affichage_texte.afficher(["Vous vous enfoncez dans le tunnel..."])
    sleep(1)
    affichage_texte.afficher(["Vous arrivez de l'autre côté du tunnel..."])
    sleep(1)
    ascii_dragon.ascii_dragon()
    sleep(1)
    affichage_texte.afficher(["Vous êtes face au roi des dragons."])
    resultat:str = combat.combat(gameState, "roi des dragons")

    if resultat == "fuite":
        affichage_texte.afficher(["Vous avez fui le combat contre le roi des dragons."])
        res = 1056
        gameState["position"] = (8, 5)
        gameState["ID_map"] = 1056
        gameState["vie"] = 10
    elif resultat == -1:
        affichage_texte.afficher(["Vous avez perdu contre le roi des dragons"])
        sleep(3)
        res=-1
    elif resultat == "victoire":
        affichage_texte.afficher(["Vous avez vaincu le roi des dragons !"])
        sleep(3)
        affichage_texte.afficher(["Euuuuh..."])
        sleep(3)
        affichage_texte.afficher(["Il se relève..."])
        sleep(2)
        affichage_texte.afficher(["Et il est très énervé !"])
        sleep(1)
        affichage_texte.afficher(["Il inflige désormais deux fois plus de dégats !"])
        sleep(1)
        resultat2 = combat.combat(gameState, "roi des dragons énervé")
        if resultat2=="fuite":
            affichage_texte.afficher(["Vous avez fui le combat contre le roi des dragons."])
            res = 1056
            gameState["position"] = (8, 5)
            gameState["ID_map"] = 1056
            gameState["vie"] = 10
        elif resultat2 == -1:
            affichage_texte.afficher(["Vous avez perdu contre le roi des dragons"])
            sleep(3)
            res=-1
        elif resultat2 == "victoire":
            affichage_texte.afficher(["Vous avez vaincu le roi des dragons !"])
            sleep(3)
            affichage_texte.afficher([f"Vous avez libéré la vallée de Freldia, et tous ses habitants vous remercient pour votre courage et votre bravour {gameState["nom"]}!"])
            ascii_titre.titre(end=True)
            print()
            print()
            res = 0
    return res
    """res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface() #Afficher l'interface par défaut
    #téléportation dans le cratère avec le dragon.
    gameState["ID_map"] = 1066
    gameState["position"] = (6, 6)
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = ["Vous êtes face au roi des dragons."] #Description du lieu


    narrateur(gameState, description) #Afficher la narration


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
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface()
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res"""
