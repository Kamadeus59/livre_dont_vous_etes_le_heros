
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1098(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie

    options_d_interface = [interface.dic_interface("Parler au Caillou (C)", "Gris", 100), *interface.interface_de_base()]

    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = ["Il y a un caillou sur le sol"] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface(options_d_interface) #Afficher l'interface par défaut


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
        elif action=="o" or action=="O": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface(options_d_interface)
        elif action=="c" or action=="C":
            personnages_non_joueurs.dialoguer_avec_PNJ("Caillou",gameState)
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
