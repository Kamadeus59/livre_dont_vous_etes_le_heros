
from OUTILS.map import *
from OUTILS import interface
from OUTILS.personnages_non_joueurs import dialoguer_avec_PNJ

import os

def page10371(gameState: dict) -> int:
    res = -2

    os.system("cls") #permet de faire une s�paration entre l'introduction et le d�but de la partie
    affichage_texte.afficher(["Vous êtes entrés dans la Boulangerie. La boulangère vous regarde."])
    action : str = ""


    options_d_interface = [interface.dic_interface("Sortir de la boulangerie (S)", "Blanc",35),interface.dic_interface("Parler avec la boulangère (P)","Orange",35),interface.dic_interface("Observer les alentours (o)", "Vert",35), *interface.interface_de_base()]

    interface.interface(options_d_interface)#Afficher l'interface par défaut


    interface_fonctionne = True
    while interface_fonctionne:
        action = str(input(""))
        if action == "I" or action == "i":
            interface.ouvrir_inventaire(gameState)
        elif action =="M" or action =="m":
            interface.ouvrir_map(gameState)
        elif action == "D" or action == "d":
            res, deplacement_reussi = move(gameState,gameState["ID_map"])
            if deplacement_reussi:
                interface_fonctionne = False
        elif action == "B" or action == "b":
            res = nom_page_courante(gameState)[:-1]
            interface_fonctionne = False
        elif action=="":#Si l'utilisateur appuie juste sur entrée : réafficher l'interface
            interface.interface(options_d_interface)#Afficher l'interface par défaut
        elif action=="S" or action=="s":
            res = 1037
            interface_fonctionne = False
        elif action=="P" or action=="p":
            dialoguer_avec_PNJ("Boulangère",gameState)
        else:
            print("Appuyer sur une touche valable")

    
    return res
