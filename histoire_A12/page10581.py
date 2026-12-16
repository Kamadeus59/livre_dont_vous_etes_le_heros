
from OUTILS.importation import * #Import toutes nos dépendances en une ligne. (voir fichier OUTILS/importation.py)
import time
def page10581(gameState: dict) -> int:
    res = -2 #Valeur par défaut de res

    os.system("cls") #Permet de faire une s�paration entre l'introduction et le d�but de la partie
    interface.interface() #Afficher l'interface par défaut
    
    action : str = "" #Initialiser le choix de l'utilisateur
    description = ["Vous êtes entrés dans la maison abandonnée. Il semblerait que ses habitants soient partis précipitament...","Autour de vous :","Un coffre", "Un lit","Une table","Un bureau","Des fleurs"] #Description du lieu
    options_d_interface = [interface.dic_interface("Sortir de la maison (S)", "Magenta",100),interface.dic_interface("Regarder sur le bureau (B)", "Jaune",100),interface.dic_interface("Regarder sous le lit (L)", "Orange",100),interface.dic_interface("Ouvrir le coffre (C)", "Cyan",100),interface.dic_interface("Observer les alentours (o)", "Vert",35), *interface.interface_de_base()]

    affichage_texte.afficher(description) #Afficher la narration
    interface.interface(options_d_interface)#Afficher l'interface par défaut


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
            interface.interface(options_d_interface)#Afficher l'interface par défaut
        elif action=="S" or action=="s":
            res = 1058
            interface_fonctionne = False
        elif action=="B" or action=="b":
            affichage_texte.afficher(["Vous regardez sur le bureau. Vous trouvez un journal intime "])
            input("Appuyez sur entrée pour lire le journal...")
            affichage_texte.afficher(["Cher journal,","Aujourd'hui, j'ai été voir Julia au marché. Elle m'a dit qu'elle avait trouvé un travail dans une autre ville. Je suis triste de la voir partir, mais je suis heureux pour elle. J'espère qu'elle sera heureuse là-bas.","Je me demande si je devrais lui dire que je l'aime. Je ne sais pas si elle ressent la même chose pour moi. Peut-être que je devrais attendre et voir comment les choses évoluent.","Cher journal, aujourd'hui, j'ai entendu mon père dire que le roi des dragons était de plus en plus agité. La légende raconte qu'un jour il se réveillera, et que notre ville serait en grand danger.","Cher journal, aujourd'hui, le dragon s'est réveillé... les anciens disent qu'il faut partir. Mais je n'ai jamais quitté ma ville, j'ai peur."])
        elif action=="L" or action=="l":
            affichage_texte.afficher(["Vous regardez sous le lit. Vous ne trouvez rien"])
        elif action=="C" or action=="c":
            affichage_texte.afficher(["Vous ouvrez le coffre."])
            time.sleep(1)
            affichage_texte.afficher(["A l'intérieur, une lumière..."])
            time.sleep(1)
            affichage_texte.afficher(["Vous venez d'obtenir la master sword."])
            time.sleep(1)
            affichage_texte.afficher([f"Elle inflige {combat.biblio_armes("master sword")[0]}, et sa difficulté d'utilisation est : {combat.biblio_armes("master sword")[1]}"])
            time.sleep(1)
            affichage_texte.afficher(["C'est la meilleure arme du jeu."])


        else:#Si l'utilisateur se trompe de touche : on affiche le ASCII choix_non_valide
            ascii_attention.choix_non_valide()
    
    return res
