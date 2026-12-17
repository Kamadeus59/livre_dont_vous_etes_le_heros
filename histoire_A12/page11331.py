
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)
import time
def page11331(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface_options = [interface.dic_interface("Parler au mage (P)", "Bleu", 35),interface.dic_interface("Sortir du manoir (S)", "Blanc", 35)]
    interface.interface(interface_options) #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = ["Vous êtes dans le grand manoir du mage, rempli de livres, de bocaux, et de plantes exotiques."] #Description du lieu

    affichage_texte.afficher(description)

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
            interface.interface(interface_options)
        elif action=="p" or action=="P":
            personnages_non_joueurs.dialoguer_avec_PNJ("Mage", gameState)
            time.sleep(2)
            combat_goblin = combat.combat(gameState, "goblin")
            if combat_goblin == -1:
                res = -1
                interface_fonctionne = False
            elif combat_goblin == "fuite":
                print("Vous avez fuit ...")
            else:
                affichage_texte.afficher(["Après ce combat d'anthologie, vous maitrisez la magie ! Prochaine étape : la ville du nord est !"])
                time.sleep(4)
                gameState["magie_débloquée"] = True
                res = 1133
                interface_fonctionne = False
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
