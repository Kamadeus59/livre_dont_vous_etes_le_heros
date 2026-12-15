from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page10381(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s paration entre l'introduction et le d but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = ["Vous êtes entrés dans l'atelier de forgeron.","Il fait très chaud.","Un forgeron travaille."] #Description du lieu
    options_d_interface = [interface.dic_interface("Sortir de l'atelier (S)", "Blanc",35),interface.dic_interface("Parler au forgeron (P)", "Orange",35),interface.dic_interface("Observer les alentours (o)", "Vert",35), *interface.interface_de_base()]

    affichage_texte.afficher(description)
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
        elif action=="o": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface(options_d_interface)
        elif action=="S" or action =="s":
            res = 1038
            interface_fonctionne = False
        elif action =="p" or action=="P":
            personnages_non_joueurs.dialoguer_avec_PNJ("Forgeron",gameState)
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
