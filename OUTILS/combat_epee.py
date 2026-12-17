import time
import msvcrt #autorisé par le professeur
from OUTILS import affichage_texte
import os
import random
def biblio_combats(type):
    biblio_facile = {
        1 : "━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━",
        2 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░░░░░░░░░░━━━━━━━━━━━━━",
        3 : "━━━━━━━━━━━━━░░░░░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        4 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░░░░░░░░━━━━━━━━━━━━━━━━━",
        5 : "━━━━━━━░░░░░░░░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
    }

    biblio_moyen = {
        1 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        2 : "━━━━━━━━░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        3 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━",
        4 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        5 : "━━━━━━━━━━━━━━━━━━━━━░░░░░░░░━━━━━━━━━━━━━━━━━━━━",
    }

    biblio_difficile = {
        1 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        2 : "━━━━━━━━━━━━━━━━━░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        3 : "━━━━━━━━━━━━━━░░░░━━━━━━━━",
        4 : "━━━━━━━━━━━━━━━━━━━━━━░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        5 : "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░━━━━━━━━━━━━",
    }
    

    if type == "facile":
        return biblio_facile[random.randint(1,5)]
    elif type == "moyen":
        return biblio_moyen[random.randint(1,5)]
    elif type == "difficile":
        return biblio_difficile[random.randint(1,5)]

def combat(gameState, type):
    erreur = 0
    dic_temps = {"facile" : [0.01, 0.02, 0.03, 0.04],
                 "moyen" : [0.02, 0.03, 0.04],
                 "difficile" : [0.015, 0.02, 0.03]}
    temps = random.randint(0, len(dic_temps[type]) - 1)
    os.system("cls")
    while erreur != 1:
        affichage = biblio_combats(type)
        longueur = len(affichage)
        # Affichage progressif
        i = 0
        termine = False
        debut = time.time()
        while i < longueur and not termine:
            if msvcrt.kbhit(): #Verifie si une touche est appuyée
                touche = msvcrt.getwch() #Récupère la touche appuyée
                if touche == "\r": #Si la touche est entrée : on termine l'affichage
                    termine = True
            if time.time() - debut >= dic_temps[type][temps]:

                affichage2 = affichage[:i] + "|" + affichage[i:]
                i += 1
                debut = time.time()
                print("\r" + affichage2, end="", flush=True)
        print()
        if termine and affichage2[i-2] == "░":
            return 1
        else:
            return 2
            