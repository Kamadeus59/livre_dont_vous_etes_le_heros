
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1096(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "Vous sentez un souffle chaud derriere vous.",
        "Vous avez beau être devant un lac de lave et dans un désert, ce souffle n'est pas normal du tout.",
        "Vous vous retournez petit a petit pour voir un petit dragon.",
        "C'est un gentil mignon dragonnet, il n'a pas l'air de vous voulor du mal."
    ] #Description du lieu

    narrateur(gameState, description) #Afficher la narration
    interface.interface([interface.dic_interface("Lui parler (P)", "Orange", 100), *interface.interface_de_base()])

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
        elif action == "P" or action == "p":
            affichage_texte(["Dès votre premier mos le dragonnet ce met sur ces gardes et vous attaque."])
            combat_Smolder = combat.combat(gameState, "dragonnet")
            if combat_Smolder == -1:
                res = -1
                interface_fonctionne = False
            elif combat_Smolder == "fuite":
                affichage_texte.afficher(["le dragonnet est déçu ..."])
            else:
                affichage_texte.afficher(["Il semble avoir retrouver la parole..."])
                personnages_non_joueurs.dialoguer_avec_PNJ("Smolder", gameState)
                affichage_texte.afficher(["Vous auriez préféré qu'il ne retrouve pas la parole..."])
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface()
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
