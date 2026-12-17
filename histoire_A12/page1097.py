
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1097(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Vous arrivez dans une plaine cachée.",
        "Vous voyez les murs du village d'où vous venez, un sentiment de peur s'empare de vous.",
        "Etait-ce réellement un bon choix de partir ? De risquer sa vie ?",
        "Vous sentez une aura obscure sortir d'une forêt proche de vous.",
        "En regardant de plus proche cette forêt vous vous rendez compte qu'elle est en noir et blanc.",
        "Malgré votre peur votre envie de l'aventure vous donnne envie de vous y engoufrez.",
        "Qu'allez vous faire ?"
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Observer autour de vous (O)", "Orange", 50), interface.dic_interface("Aller dans la forêt (A)", "Vert", 55), *interface.interface_de_base()])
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
        elif action=="o" or action =="O": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
            description_plus = [
                "...",
                "...",
                "...",
                "Vous sentez une pression immense se déchainé autour de vous.",
                "En vous retournant vous le voyez devant vous, un immense dragon",
                "Malgré votre apréhension vous comprenez vite que si vous voulez survivre, il va falloir vous battre."
            ]
            affichage_texte.afficher(description_plus)
            comb_dragon = combat.combat(gameState, "dragon ancien")
            if comb_dragon == -1:
                res = -1
                interface_fonctionne = False
            elif comb_dragon == "fuite":
                print("Vous avez fuit ...")
            else : 
                recompense_dragon = [
                    "Vous avez réussi, vous avez térassé ce dragon.",
                    "En le tuant vous avez bu un peu de son sang.",
                    "Le sang de dragon vous permet d'augmenter votre vie maximum",
                    "Votre vie maximum a augmenté de 5 points."
                ]
                affichage_texte.afficher(recompense_dragon)
                gameState["vie_maximum"] += 5
        elif action == "A" or action == "a":
            combat_liche = [
                "Une liche apparait !",
                "Elle vous empeche de rejoindre la forêt.",
                "Vous allez devoir la combattre."
            ]
            affichage_texte.afficher(combat_liche)
            comb = combat.combat(gameState, "liche")
            if comb == -1:
                res = -1
                interface_fonctionne = False
            elif comb == "fuite":
                print("Vous avez fuit ...")
            else:
                recompense_liche = [
                    "",
                    "Vous obtenez une mystérieuse branche de liche."
                ]
                affichage_texte.afficher(recompense_liche)
                gameState["inventaire"].append("branche de liche")
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Observer autour de vous (O)", "Orange", 50), interface.dic_interface("Aller dans la forêt (A)", "Vert", 55), *interface.interface_de_base()])
        else:
            ascii_attention.choix_non_valide()
    
    return res
