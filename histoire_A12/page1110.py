
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)
import time

def page1110(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
     #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description : list = ["Vous arrivez à la porte nord de la ville. Un garde est devant l'entrée."] #Description du lieu

    narrateur(gameState, description) #Afficher la narration

    if gameState["magie_débloquée"] == False:
        affichage_texte.afficher(["Le garde vous interpelle"])
        time.sleep(1)
        personnages_non_joueurs.dialoguer_avec_PNJ("Garde avant magie", gameState)
    else:
        personnages_non_joueurs.dialoguer_avec_PNJ("Garde", gameState)

    options_d_interface = [interface.dic_interface("Parler au garde (G)", "Orange", 100), *interface.interface_de_base()]
    interface.interface(options_d_interface)
    interface_fonctionne = True #Si cette variable est True : On reste sur cette page. Sinon : on passe à la prochaine.
    while interface_fonctionne:
        action = str(input(strings.Input()))    #Récupérer le choix du joueur
        if action == "I" or action == "i":          #Afficher l'inventaire
            interface.ouvrir_inventaire(gameState)
        elif action =="M" or action =="m":#Afficher la carte
            interface.ouvrir_map(gameState)
        elif action == "D" or action == "d":#Se déplacer sur la carte
            res, deplacement_reussi = move(gameState,gameState["ID_map"])
            if res == 1098 or res == 1111 and gameState["magie_débloquée"] == False:
                affichage_texte.afficher(["Vous ne pouvez pas sortir de la ville pour l'instant."])
                gameState["position"] = gameState["ancienne position"]
            elif deplacement_reussi:
                interface_fonctionne = False    
        elif action=="o": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface(options_d_interface)
        elif action == "G" or action == "g" and gameState["magie_débloquée"] == False:
            personnages_non_joueurs.dialoguer_avec_PNJ("Garde avant magie", gameState)
        elif action == "G" or action == "g" and gameState["magie_débloquée"]:
            personnages_non_joueurs.dialoguer_avec_PNJ("Garde", gameState)
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
