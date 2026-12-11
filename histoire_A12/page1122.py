
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1122(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur    
    X = gameState["position"][0]
    Y = gameState["position"][1]
    if gameState["lieux visités"][Y][X]=="inconnu": # si le lieux est inconnu, afficher la description. (Juste la première fois)
        description = [
                    "",
                    "\033[3mQu'est-ce que ? ...\033[0m",
                    "",
                    "Vous regardez autour de vous.",
                    "Un marché pullule, des passants viennent de tous les côtés, une joie de vivre se fait resentir.",
                    "Mais vous n'êtes pas dans le même état d'esprit, vous ne comprenez pas ce qu'il vient d'arriver.",
                    "Vous ne comprenez pas où vous êtes; plus le temps passe, plus vous perdez de souvenir.",
                    "Vous flanchez, posez un genou à terre, et un relan s'empare de vous.",
                    "Les passants ne vous remarquent même pas, vous n'êtes qu'un simple point de couleur dans leur champ de vision.",
                    "Vous arrivez peu à peu à reprendre vos esprits",
                    "",
                    "\033[3mOù suis-je ?\033[0m",
                    "",
                    "Cet endroit ne ressemble en rien à ce que vous connaissiez",
                    "Tout cela vous parait tellement iréel.",
                    "Vous parvenez à utiliser les restes de force qu'il vous reste pour analyser votre environnement.",
                    "Il fait nuit. La lune est déjà haute dans le ciel, certains marchand commencent à faire baggages.",
                    "Un panneau attire votre attention, une auberge, juste devant vous.",
                    "Mais devez vous y aller maintenant, ou vous renseignez sur cette endroit avant ?",
                ]#Description du lieu
        affichage_texte.afficher(description)
        gameState["lieux visités"][Y][X]="connu"
    else:
        description = [
            ""
        ]
        narrateur(gameState,description)
    interface.interface([interface.dic_interface("Taverne (T)", "Orange", 35), interface.dic_interface("Parler aux passants (P)", "Vert", 55), *interface.interface_de_base()]) #Afficher l'interface par défaut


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
            interface.interface([interface.dic_interface("Taverne (T)", "Orange", 35), interface.dic_interface("Parler aux passants (P)", "Vert", 55), *interface.interface_de_base()])
        elif action == "T" or action == "t":
            res = 11221
            interface_fonctionne = False
        elif action == "P" or action == "p":
            action = [
                "Vous vous rapprochez du premier passant que vous voyez, vous commencez à lui parler."
            ]
            affichage_texte.afficher(action)
            personnages_non_joueurs.dialoguer_avec_PNJ("John",gameState)
        elif action=="tp": #A SUPPRIMER88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
            X = int(input("x"))
            Y = int(input("y"))
            gameState["position"] = (X,Y)
            res = gameState["map"][Y][X]
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
