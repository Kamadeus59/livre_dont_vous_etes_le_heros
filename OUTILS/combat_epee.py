import time
import msvcrt
from OUTILS import affichage_texte
import os

def biblio_armes(armes):
    dic_d_armes = {
        'épée en bois': 1
    }
    return dic_d_armes[armes]


def combat(gameState):
    arme_actuel = biblio_armes(gameState["inventaire"][0])
    dmg = 0
    erreur = 0
    os.system("cls")

    while erreur != 1:
        a = "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━░░░░░░░░░░░░░░░░░░░░░━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
        longueur = len(a)

        # Affichage initial de toute la chaîne
        time.sleep(1)

        # Affichage progressif
        i = 0
        termine = False
        debut = time.time()
        while i < longueur and not termine:
            if msvcrt.kbhit():
                touche = msvcrt.getwch()
                if touche == "\r":
                    termine = True

            if time.time() - debut >= 0.05  :
                a2 = a[:i] + "|" + a[i:]
                i += 1
                debut = time.time()

                print("\r" + a2, end="", flush=True)

        print()

        if termine and a2[i-2] == "░":
            dmg = arme_actuel
            erreur = 1
        else:
            dmg = 0
            erreur = 1

    print("Dégâts infligés :", dmg)
    return 1