from OUTILS import combat_epee
from OUTILS import combat_litteraire
from OUTILS import affichage_texte
import random

def biblio_monstre(numéro):
    dic_monstre = {
        "goblin" : 1
    }
    return dic_monstre[numéro]

def combat(gameState, monstre):
    vie_monstre = biblio_monstre(monstre)
    while vie_monstre > 0:
        texte = [
            "De quelle façon voulez-vous vous battre ?", 
            "1 - A l'épée",
            "2 - A la magie"
        ]
        affichage_texte.affichage_texte(texte)
        choix = input("")
        if choix == "1": 
            vie_monstre = vie_monstre - combat_epee.combat(gameState)
        elif choix == "2":
            texte2 = [
                "De combien de caractère sera votre incantation ?"
            ]
            affichage_texte.affichage_texte(texte2)
            longueur = int(input(""))
            if longueur <3 or longueur > 15:
                print("choisissez une longueur acceptable")
            texte3 = [
                "Combien de temps disposez vous pour invoquer votre magie ?"
            ]
            affichage_texte.affichage_texte(texte3)
            temps = int(input(''))
            vie_monstre = vie_monstre - combat_litteraire.combat(longueur, temps)
        else: 
            print("Choisissez un choix valide")

    if vie_monstre <= 0: 
        print('Le monstre est mort')
    else: 
        print("Vous êtes mort")
        return -1 
