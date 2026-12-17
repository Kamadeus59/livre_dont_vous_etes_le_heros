
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1062(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Vous êtes dans la forêt, vous décidez de monter sur les arbres.",
        "Après avoir fait quelques pas, vous glissez et tombez."
        "Cependant, vous êtes tombé dans de l'eau, annulant tout dégats de chute possibles",
        "Vous n'avez pas le temps de vous remettre de vos émotions qu'un loup-garou vous attaque.",
    ] #Description du lieu
    interface.interface()
    narrateur(gameState, description) #Afficher la narration
    combat_loup = combat.combat(gameState, "Loup-garou")
    if combat_loup == -1:
        res = -1
        interface_fonctionne = False
        affichage_texte.afficher(["Vous êtes mort."])
    elif combat_loup == "fuite":
        affichage_texte.afficher(["Vous avez fui le combat contre le loup-garou."])
    else:
        affichage_texte.afficher(["Vous avez vaincu le loup-garou."])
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
    
    return res
