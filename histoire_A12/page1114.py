
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1114(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Le pont est toujours fissuré de part et d'autres mais rien d'alarmant."
        "Vous continuez d'avancer"
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Observer autour de vous (O)", "Orange", 100), *interface.interface_de_base()])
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
            affichage_texte.afficher([
                "Derriere une fissure vous observer un tentacule.",
                "Vous vous rapprocher pour voir ce que c'est.",
                "Soudain le tentacule vous attrape et un kraken surgis d'en dessous le pont.",
                "Pas le choix il va falloir vous battre."
            ])
            combat_kraken = combat.combat(gameState, "kraken")
            if combat_kraken == -1:
                res = -1
                interface_fonctionne = False
            elif combat_kraken == 0:
                affichage_texte.afficher(["Vous arriver à vous échapper et à courir en lieu sur"])
            else: 
                affichage_texte.afficher(["Après votre victoire, vous arrachez un tentacule du kraken pour le garder.",
                                           "Vous prenez aussi de l'encre de son corps."])
                gameState["inventaire"].append("Tentacule de kraken")
                gameState["inventaire"].append("Encre de kraken")
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Observer autour de vous (O)", "Orange", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
