from OUTILS import combat_epee
from OUTILS import combat_litteraire
from OUTILS import affichage_texte
import random
import time
import os
def liste_incantation(numero :int):
    liste_incan = [
        ["\033[3mQue les flammes de l'enfer s'ouvrent à moi et m'aident à carboniser mon ennemi\033[0m", "\033[3mDéflagration du Purgatoire !\033[0m"],
        ["\033[3mQue les cieux s'assombrissent et que la foudre divine s'abatte sur mon adversaire\033[0m", "\033[3mJugement Céleste !\033[0m"],
        ["\033[3mQue les vents déchaînés emportent tout sur leur passage et déchirent les chairs de mon ennemi\033[0m", "\033[3mTempête du Néant !\033[0m"],
        ["\033[3mQue les profondeurs de la terre engloutissent mon adversaire et l'écrasent sous leur poids\033[0m", "\033[3mSéisme du Titan !\033[0m"],
        ["\033[3mQue les eaux anciennes se déchaînent et submergent celui qui ose me défier\033[0m", "\033[3mCourroux des Abysses !\033[0m"],
        ["\033[3mQue les ténèbres éternelles enveloppent mon ennemi et consument son âme\033[0m", "\033[3mÉtreinte du Néant !\033[0m"],
        ["\033[3mQue mille lames de glace transpercent celui qui se dresse devant moi\033[0m", "\033[3mPrison du Zéro Absolu !\033[0m"],
        ["\033[3mQue les flammes sacrées purifient cette terre de toute présence impure\033[0m", "\033[3mSentence du Phénix !\033[0m"],
        ["\033[3mQue les ombres de ce monde se lèvent et dévorent mon adversaire\033[0m", "\033[3mDanse des Spectres !\033[0m"],
        ["\033[3mQue la puissance des anciens dragons s'éveille en moi et réduise mon ennemi en cendres\033[0m", "\033[3mSouffle Draconique !\033[0m"],
        ["\033[3mQue les chaînes des enfers surgissent des profondeurs et emprisonnent mon adversaire\033[0m", "\033[3mGeôle Infernale !\033[0m"],
        ["\033[3mQue la lumière des astres perce les cieux et frappe mon ennemi de toute sa puissance\033[0m", "\033[3mLance Stellaire !\033[0m"],
        ["\033[3mQue le sang des anciens rois réveille la puissance oubliée et anéantisse mon adversaire\033[0m", "\033[3mHéritage des Anciens !\033[0m"],
        ["\033[3mQue le temps lui-même se fige et condamne mon ennemi à l'immobilité éternelle\033[0m", "\033[3mArrêt du Destin !\033[0m"],
        ["\033[3mQue les flammes du dragon primordial consument tout sur leur passage\033[0m", "\033[3mApocalypse Écarlate !\033[0m"]
    ]
    return liste_incan[numero]

def biblio_monstre(numéro : int): #généré par IA
    dic_monstre = {
        "goblin": {"vie": 1, "damage": 1},
        "slime": {"vie": 1, "damage": 1},
        "rat géant": {"vie": 2, "damage": 1},
        "chauve-souris": {"vie": 2, "damage": 2},
        "squelette": {"vie": 3, "damage": 2},
        "loup": {"vie": 3, "damage": 3},
        "orc": {"vie": 4, "damage": 3},
        "araignée géante": {"vie": 4, "damage": 4},
        "zombie": {"vie": 5, "damage": 3},
        "liche": {"vie": 6, "damage": 4},
        "troll": {"vie": 7, "damage": 5},
        "momie": {"vie": 7, "damage": 5},
        "minotaure": {"vie": 8, "damage": 6},
        "Akali": {"vie" : 15, "damage" : 6},
        "kraken": {"vie": 8, "damage": 7},
        "chevalier maudit": {"vie": 9, "damage": 7},
        "dragonnet": {"vie": 10, "damage": 8},
        "démon": {"vie": 12, "damage": 9},
        "hydre": {"vie": 14, "damage": 10},
        "dragon ancien": {"vie": 18, "damage": 13},
        "seigneur démoniaque": {"vie": 20, "damage": 15},
        "roi des dragons": {"vie": 25, "damage": 3},
        "roi des dragons énervé": {"vie": 25, "damage": 4}
    }
    return dic_monstre[numéro]

def biblio_armes(armes):
    dic_d_armes = {
        "épée en bois": ["1", "moyen"],
        "épée en fer": ["2", "moyen"],
        "gourdin": ["1", "facile"],
        "trident": ["3", "moyen"],
        "hache": ["3", "difficile"],
        "hache des dieux": ["5", "difficile"],
        "master sword" : ["5","facile"],
        'kama et le kunais' :['4', 'difficile'],
        'hache des dieux':['5','difficile']
    }
    return dic_d_armes[armes]

def coup_critique():
    numero = random.randint(1, 16)
    if numero == 1:
        return True
    return False


def chance_attaque_surprise():
    numero = random.randint(1, 8)
    if numero == 1:
        return True
    return False


def combat(gameState : dict, monstre : str) -> bool:
    monstre_a_combattre = biblio_monstre(monstre)
    vie_monstre = monstre_a_combattre["vie"]
    degats_monstre = monstre_a_combattre["damage"]

    choix = ""
    fuite = False
    combo = 0

    while vie_monstre > 0 and choix != 3 and gameState["vie"] > 0 and fuite == False:
        resultat = 0
        texte = [
            "Choisissez votre prochaine attaque !",
            "",
            "1 - A l'épée",
            "2 - A la magie",
            "3 - Fuir",
            ""
        ]

        affichage_texte.afficher(texte)
        choix = input("")

        # ATTAQUE A L'EPEE
        if choix == "1":
            arme_actuel = int(biblio_armes(gameState["inventaire"][0])[0])
            difficulté_arme = biblio_armes(gameState["inventaire"][0])[1]
            if degats_monstre > 8 or monstre == "roi des dragons" or monstre == "roi des dragons énervé":
                difficulté_arme = "difficile"
            resultat = combat_epee.combat(gameState, difficulté_arme)
            if resultat == 1:
                combo += 1
                dmg = arme_actuel*combo
            else:
                dmg = 0

        # ATTAQUE MAGIQUE
        elif choix == "2":
            if degats_monstre > 8 or monstre == "roi des dragons" or monstre == "roi des dragons énervé":
                print("Vous disposer de 15 secondes pour écrire la formule. Bonne chance.")
                resultat = combat_litteraire.combat(16, 8)
                longueur = 25
                temps = 15
            else:
                longueur = random.randint(3, 15)
                print("")
                print("Votre incantation comprendra", longueur, "lettres")
                print("")
                time.sleep(1)
                temps = random.randint(3, 5)
                print("Vous disposez de", temps, "secondes pour écrire votre incantation")
                print("")
                time.sleep(2)
                resultat = combat_litteraire.combat(longueur, temps)

            if resultat == 1:
                dmg = max(1, longueur - temps)
                if dmg > 5:
                    os.system("cls")
                    time.sleep(0.5)
                    incantation = liste_incantation(random.randint(0, 14))
                    affichage_texte.afficher(incantation, 0.01)
                    print("")
                    time.sleep(0.5)
            else:
                dmg = 0

        # FUITE
        elif choix == "3":
            affichage_texte.afficher(["Vous fuyez ..."])
            fuite = True
            resultat = 0
            res = "fuite"

        # CHOIX INVALIDE
        else:
            print("Choisissez un choix valide")

        # GESTION DES DEGATS
        if resultat == 1:

            if coup_critique():
                time.sleep(1)
                print("")
                affichage_texte.afficher(["VOUS INFLIGEZ UN COUP CRITIQUE !"])
                dmg = dmg * 2

            print("")
            if dmg > 5:
                print ("VOUS INFLIGEZ", dmg, "degats")
            else : 
                print("Vous infligez", dmg, "dégats.")

            vie_monstre -= dmg

            if vie_monstre > 0 and monstre != "Akali":
                print("")
                print("Le monstre a maintenant", vie_monstre, "points de vie")
                print("")
            elif vie_monstre > 0 and monstre == "Akali":
                print("")
                print("Akali a maintenant", vie_monstre, "points de vie")
                print("")

        elif resultat != 0:
            print("")
            print("Votre attaque a échoué !")
            combo = 0

        # ATTAQUE DU MONSTRE
        if vie_monstre > 0 and resultat != 1 and resultat != 0 or chance_attaque_surprise():
            if chance_attaque_surprise() and monstre != "Akali":
                print("Le monstre vous attaque par surprise")
            elif chance_attaque_surprise() and monstre == "Akali":
                print("Akali vous attaque par surprise")
            gameState["vie"] -= degats_monstre

            print("")
            print("VOUS PRENEZ", degats_monstre, "DÉGÂTS")
            print("")
            print("Vous possédez", gameState["vie"], "points de vie")
            print("")

    # FIN DU COMBAT
    if vie_monstre <= 0:
        if monstre != "roi des dragons":
            affichage_texte.afficher(["Vous avez gagné !"])
        gameState["vie"] = gameState["vie_maximum"]
        res = "victoire"

    elif gameState["vie"] <= 0:
        print("Vous êtes mort ...")
        res = -1
    return res
