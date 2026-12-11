from OUTILS.affichage_texte import afficher
import time
PNJ_dialogues : dict = {
    "Mia" : {
        "nom":"Mia",
        "introduction" : ["bonjour !",
             ["Bonjour, ça va ?","1"],
             ["où est le boss ?","2"],
             ["dis moi bonjour !","1"],
             ["au revoir !", "quit"]
            ]
        ,
        "1":["ça marche !",
             ["Tu peux juste dire ça gros","introduction"]
        ]
        ,
        "2":["alors euuuuh",["","3"]]
        ,
        "3":["attends que je réfléchisse", ["j'attends","2"]]
        
    },
    "Celeste":{
        "nom":"Celeste",
        "introduction":["T'as l'air perdu toi",
                        ["Bah non","1"],
                        ["Euh oui un peu","2"],
                        ["...",""]
        ],
        "1":["bon bah niquel alors",
             ["","quit"]],
        "2":["dis moi tout tu veux aller où ?",
             ["Je veux sauver le monde","3"],
             ["Je veux aller aux toilettes","4"]],
        "3":["ah ouaip carrément ?",
             ["ouaip !","6"]],
        "4":["dans la taverne juste là, au fond à gauche",
             ["merciii !","quit"]],
        "5":["..........",["","quit"]],
        "6":["alors je t'explique : ya un grand grand méchant. Il vit dans le volcan au au milieu du continent. Il faut que tu te rende au village au nord du volcan pour commencer.",
             ["Ah bah merci !","quit"]]
    },
    "Garde avant magie":{
        "nom":"Garde",
        "introduction":["Tu sors de la ville ?",
                        ["Oui","1"],
                        ["Non","2"]],
        "1":["Tu sors comme ça ?",
                ["Oui pourquoi ?","3"]],
        "2":["Ah bah tant mieux",
                ["Non en fait je sors","1"],
                ["Ouaip","quit"],
                ["Pourquoi tant mieux ?","3"]],
        "3":["Tu as l'air vraiment pas très fort",
                ["...","4"]],
        "4":["Tu ferais pas un mètre tu serais déjà mort",
                ["Ah oui ?","5"]],
        "5":["Va au moins apprendre la magie avec le mage Harry ?",
             ["...","6"]],
        "6":["Il est dans le manoir au sud-ouest de la ville.", ["...","quit"]]
    },
    "Garde":{
            "nom":"Garde",
            "introduction":["Tu sors de la ville ?",
                            ["Oui","1"],
                            ["Non","2"]],
            "1":["Tu sors comme ça ?",
                    ["Oui pourquoi ?","3"]],
            "2":["Ah bah tant mieux",
                    ["Non en fait je sors","1"],
                    ["Ouaip","quit"],
                    ["Pourquoi tant mieux ?","3"]],
            "3":["Tu as l'air vraiment pas très fort",
                    ["...","4"]],
            "4":["Tu ferais pas un mètre tu serais déjà mort",
                    ["Ah oui ?","5"]],
            "5":["Va au moins apprendre la magie avec le mage Harry ?",
                 ["...","6"]],
            "6":["Il est dans le manoir au sud-ouest de la ville.", ["...","quit"]]
        },
    "Caillou":{
                "nom":"Caillou",
                "introduction":["...",
                                ["Oh un caillou","1"]],
                "1":["...",
                        ["Tu ne parles pas ?","2"]],
                "2":["...",
                        ["Logique en vrai","quit"],
                        ["Bon parle là","1"]],
                "3":["Tu as l'air vraiment pas très fort",
                        ["...","4"]],
                "4":["Tu ferais pas un mètre tu serais déjà mort",
                        ["Ah oui ?","5"]],
                "5":["Va au moins apprendre la magie avec le mage Harry ?",
                     ["...","6"]],
                "6":["Il est dans le manoir au sud-ouest de la ville.", ["...","quit"]]
            },

}
"""
PNJ_dialogues contient les PNJ
Un PNJ contient plusieurs états de conversation
Un état de conversation contient plusieurs choix
Chaque choix contient : son texte dis par le joueur PUIS l'état de conversation auquel ça va mener
Si il n'y a qu'un choix : le choix est pris en appuyant sur entrée
"""
def dialoguer_avec_PNJ(nom:str,gameState):
    PNJ = PNJ_dialogues[nom]
    Conversation_en_cours = True
    Stade_de_la_conversation = "introduction"
    while Conversation_en_cours: #un passage de la boucle : un choix et on affiche le texte du joueur.
        print()
        print(f"----------->                {PNJ_dialogues[nom]["nom"]} :    ",end ="")
        afficher([PNJ[Stade_de_la_conversation][0]],0.05)
        print()

        #print tous les choix possibles et les mettre dans choix_possibles
        choix_possibles = []
        un_seul_choix = len(PNJ[Stade_de_la_conversation])==2
        if un_seul_choix:                       #cas où on peut juste aller à la suite
            print("Entrée pour continuer")
        else:                                   #cas où on peut choisir
            for choix in range(1,len(PNJ[Stade_de_la_conversation])):
                choix_possibles.append(str(choix))
            
            #print tous les choix possibles de discussion
            for texteId in choix_possibles:
                print("    ", texteId,":",PNJ[Stade_de_la_conversation][int(texteId)][0])
        print()
        print("     q pour quitter")


        #récupérer le choix de l'utilisateur
        Choix_de_l_utilisateur = input(">>>")

        if un_seul_choix and Choix_de_l_utilisateur=="":
            Choix_de_l_utilisateur = "1"
        else: #vérification que le choix est valide
            while (not Choix_de_l_utilisateur.isdigit() or not (Choix_de_l_utilisateur in choix_possibles)) and (not Choix_de_l_utilisateur=="q" or Choix_de_l_utilisateur=="Q"):
                print("Entre un choix valide !")
                Choix_de_l_utilisateur = input(">")

        #traitement du choix
        if Choix_de_l_utilisateur == "q" or Choix_de_l_utilisateur =="Q":
            Conversation_en_cours = False
        else:
            if PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][0] != "":
                print()
                print(f"----------->                {gameState["nom"]} :    ",end ="")
                afficher([PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][0]],0.05)
                print()
                time.sleep(1.5) #attendre un peu avant de passer à la boucle suivante (temps de réaction du PNJ)
            Stade_de_la_conversation = PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][1]

        #si on est dans la dernière interaction de la conversation 
        if Stade_de_la_conversation == "quit":
            Conversation_en_cours = False

            
            

