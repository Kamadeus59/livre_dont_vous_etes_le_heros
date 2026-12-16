
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1140(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface([interface.dic_interface("Observer autour de vous (O)", "Bleu clair", 100), *interface.interface_de_base()])
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [] #Description du lieu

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
            affichage_texte.afficher([
                "Vous voyez un oasis.",
                "Enfin quelque chose pour vous divertir un minimum dans ce gigantesque désert.",
                "En arrivant sur au niveau de l'oasis vous voyez une note planter sur le palmier.",
                ""
                "'Si vous lisez ça, sachez que le lac de lave regorge de secret et d'épée.'",
                ""
                "Sacré message." 
            ])
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface([interface.dic_interface("Observer autour de vous (O)", "Blanc", 100), *interface.interface_de_base()])
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
