
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)

def page1122(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = [
        "vous êtes au nord du village. Autour de vous :",
        "des passants, une boulangerie"
   ] #Description du lieu
    
    
    
    X = gameState["position"][0]
    Y = gameState["position"][1]
    if gameState["lieux visités"][Y][X]=="inconnu": # si le lieux est inconnu, afficher la description. (Juste la première fois)
        affichage_texte.afficher(description)
        gameState["lieux visités"][Y][X]="connu"
    else:
        narrateur(gameState,description)
    interface.interface([{"texte" : "Boulangerie (B)", "couleur" : "Bleu", "largeur" : 35}, {"texte" : "Test", "couleur" : "Rouge", "largeur" : 47}]) #Afficher l'interface par défaut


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
        elif action =="b" or action =="B":
            res = 11221
            interface_fonctionne = False
        elif action=="o" or action=="O": #Si l'utilisateur appuie sur o : observation : décrir les alentours.
            affichage_texte.afficher(description)
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface()
        elif action=="tp": #A SUPPRIMER88888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888888
            X = int(input("x"))
            Y = int(input("y"))
            gameState["position"] = (X,Y)
            res = gameState["map"][Y][X]
        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
