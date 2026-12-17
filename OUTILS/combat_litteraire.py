'''import time

def combat(gameState, texte : str, timing : int):
    debut = time.time()
    reponse = ''
    while reponse != texte and time.time() - debut <= timing:
        reponse = str(input(f'Ecrivez {texte} rapidement'))
        print(reponse)
        print(texte)    

    if reponse == texte: 
        print("YOU WIN")
        return 1
    else:
        print("NULLOS")
        return 2 '''

import time
import msvcrt #autorisé par le professeur
import random
def biblio_mot_magique(longueur):
    dic_mot_magique = {
        3: [
            "feu", "air", "eau", "roc", "gel", "arc", "elf", "orc", "roi", "cle",
            "mur", "ile", "lac", "vol", "cri", "don", "mal", "vie", "sol", "fer"
        ],

        4: [
            "lame", "rune", "sort", "arme", "aura", "onde", "vent", "orbe", "mana", "ogre",
            "dame", "dieu", "lion", "nuit", "lune", "tour", "rage", "cape", "clan", "sang"
        ],

        5: [
            "magie", "demon", "golem", "ombre", "glace", "terre", "sabre", "venin", "lueur", "enfer",
            "brume", "herbe", "givre", "titan", "hydre", "fable", "epees", "runes", "sorts", "lance"
        ],

        6: [
            "arcane", "potion", "druide", "goblin", "eclair", "oracle", "blason", "sphinx", "harpie", "esprit",
            "foudre", "grotte", "crypte", "temple", "dragon", "poison", "grelot", "chaman", "glaive", "espoir"
        ],

        7: [
            "sorcier", "vampire", "griffon", "basilic", "mystere", "royaume", "chimere", "spectre", "vengeur", "harpies",
            "druides", "glaives", "dragons", "oracles", "licorne", "wyverne", "satyres", "nymphes", "sylphes", "arcanes"
        ],

        8: [
            "malefice", "tenebres", "dragonne", "divinite", "alchimie", "magicien", "armurier", "grimoire", "fantomes", "bouclier",
            "enchante", "cristaux", "diamants", "vampires", "griffons", "basilics", "spectres", "pouvoirs", "guerrier", "chasseur"
        ],

        9: [
            "elemental", "ensorcele", "malefique", "necromant", "dragonnet", "gargoules", "sorcieres", "magiciens", "demonique", "spectrale",
            "incendies", "sacrilege", "sangliers", "vengeance", "conjurant", "sortilege", "puissante", "mystiques", "alchimies", "invocants"
        ],

        10: [
            "ensorceler", "necromants", "necromante", "invocateur", "invocantes", "ensorcelee", "ensorceles", "ensorcelez", "elementaux", "elementale",
            "elementals", "demoniaque", "surnaturel", "sacrifices", "apocalypse", "cataclysme", "flamboyant", "protecteur", "conjurants", "conjurante"
        ],

        11: [
            "incantation", "ensorceleur", "ensorcelant", "ensorcelait", "ensorcelera", "ensorcelent", "ensorcelons", "conjurateur", "invocatrice", "maleficieux",
            "demonologie", "magiquement", "sorcellerie", "elementaire", "sacrificiel", "abomination", "destructeur", "transfigure", "incantateur", "incantations"
        ],

        12: [
            "necromancien", "enchantement", "purification", "metamorphose", "destructrice", "elementaires", "ensorcelants", "ensorcelante", "conjurateurs", "conjuratrice",
            "transfiguree", "transfigurer", "sorcelleries", "incantations", "maleficieuse", "manifestants", "invocatrices", "sacrificiels", "demonologues", "ensanglantes"
        ],

        13: [
            "transmutation", "incandescence", "transcendance", "metamorphique", "cataclysmique", "sacrificielle", "elementalisme", "manifestation", "incorruptible", "apocalyptique",
            "purificatrice", "ensorcelantes", "maleficieuses", "surnaturelles", "resurrections", "conjuratrices", "incantatrices", "transfigurant", "necromantique", "destructrices"
        ],

        14: [
            "necromancienne", "metamorphismes", "manifestations", "desenchantants", "elementalistes", "purificatrices", "transmutations", "incorruptibles", "apocalyptiques", "cataclysmiques",
            "enchanteresses", "transfigurants", "incandescences", "ensorcellement", "sacrificatrice", "conjuratrices", "surnaturelles", "resurrections", "incantatoires", "maleficieuses"
        ],

        15: [
            "transcendantale", "incandescemment", "metamorphiques", "necromanciens", "manifestations", "apocalyptiques", "cataclysmiques", "enchanteresses", "desenchantants", "elementalistes",
            "purificatrices", "transmutations", "incorruptibles", "resurrections", "sacrificatrices", "conjuratrices", "ensorcellements", "maleficieuses", "incantatrices", "surnaturellement"
        ]
    }

    return random.choice(dic_mot_magique[longueur])

def nouvelle_facon(numero):
    liste_incan = [
        "Que les flammes de l'enfer s'ouvrent à moi et m'aident à carboniser mon ennemi",
        "Que les cieux s'assombrissent et que la foudre divine s'abatte sur mon adversaire",
        "Que les vents déchaînés emportent tout sur leur passage et déchirent les chairs de mon ennemi",
        "Que les profondeurs de la terre engloutissent mon adversaire et l'écrasent sous leur poids",
        "Que les eaux anciennes se déchaînent et submergent celui qui ose me défier",
        "Que les ténèbres éternelles enveloppent mon ennemi et consument son âme",
        "Que mille lames de glace transpercent celui qui se dresse devant moi",
        "Que les flammes sacrées purifient cette terre de toute présence impure",
        "Que les ombres de ce monde se lèvent et dévorent mon adversaire",
        "Que la puissance des anciens dragons s'éveille en moi et réduise mon ennemi en cendres",
        "Que les chaînes des enfers surgissent des profondeurs et emprisonnent mon adversaire",
        "Que la lumière des astres perce les cieux et frappe mon ennemi de toute sa puissance",
        "Que le sang des anciens rois réveille la puissance oubliée et anéantisse mon adversaire",
        "Que le temps lui-même se fige et condamne mon ennemi à l'immobilité éternelle",
        "Que les flammes du dragon primordial consument tout sur leur passage"
    ]
    return liste_incan[numero]

def combat(longueur: int, timing: int):
    if longueur > 15:
        texte = nouvelle_facon(random.randint(0, 14))
        timing = 15
    else:
        texte = biblio_mot_magique(longueur)
    debut = time.time()
    reponse = ""
    termine = False

    print(f"Ecrivez : '{texte}'")

    while time.time() - debut < timing and not termine:
        if msvcrt.kbhit(): #Regarde si une touche est préssée ( kbhit = keyboard hit = touche de clavier préssée )
            touche = msvcrt.getwch() #Regarde quelle touche est préssée ( getwch = get wich = laquelle )

            if touche == "\r":
                termine = True
            elif touche == "\b":
                reponse = reponse[:-1]
            elif touche.isprintable():
                reponse += touche

            print("\r" + reponse, end="", flush=True)
    print()
    if reponse == texte:
        return 1
    else:
        return 2
        

