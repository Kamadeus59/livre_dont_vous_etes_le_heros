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
        "3":["Tu m'as pas vraiment l'air costaud toi",
                ["...","4"]],
        "4":["Tu ferais pas un mètre que tu serais déjà mort",
                ["Ah oui ?","5"]],
        "5":["Va au moins apprendre la magie avec le mage Harry ?",
             ["Je veux bien mais il est où ?","6"]],
        "6":["Il est dans le manoir au sud-ouest de la ville.", ["...","quit"]]
    },
    "Garde":{
            "nom":"Garde",
            "introduction":["Tu quittes la ville ?",
                            ["Oui","1"],
                            ["Non","quit"]],
            "1":["Tu pars vers où ?",
                    ["Vers l'aventure !","2"],
                    ["Je sais pas trop","3"]],
            "2":["Hehe bonne chance alors !",
                    ["","quit"]],
            "3":["Essaie d'aller à la ville du nord est",
                    ["Ah oui ?","4"]],
            "4":["ouaip",
                    ["","quit"]]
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


    "Tavernier":{
        "nom": "Tavernier",
        "introduction":["T'mas l'air perdu toi", 
                        ["J'ai besoin d'aide, s'il vous plait", "1"],
                        ["Pas du tout. Donnez moi une chambre", "7"],   
                        ["Oui c'est le cas, vous pouvez m'expliquer où on est ?", "3"]
                        ],
        "1":["Calme ptit gars, il s'passe quoi.", 
            ["Je ne sais pas, j'aimerai bien savoir je vous avoue","4"],
            ["J'ai l'impression de m'être téléporté ici, tout est flou je vous avoue", "6"]
            
        ],
        "3":["Bienv'nue dans mon échope ptit gars! 'La dernière goutte', Number one de Riolda je t'l'assure, plus belle ville d'Freldia",
            ["Ah mais oui, évidemment ! Je n'ai entendu que du bien de votre échope. Vous auriez une chambre de disponible ? Pour passer la nuit.", "5"],
            ["Une échope banale avec un tavernier tout aussi banale en somme", "7"]
        ],
        "4":["Pas sur de p'voir t'aider pour ça p'tit gars.",
            ["On est où là ?", "3"],
            ["Vous auriez une chambre pour moi ?", "5"]
        ],
        "5":["Tiens je te donne les clés de la 3, je te l'offre, t'as bien l'air d'avoir b'soin de ça.",
            ["Oh ! merci beaucoup", "nuit"]
        ],
        "6":["Ouhlaaa, peu pour moi ces histoires glauque. Bon vu que t'as l'air pas très bien je veux bien te loger.",
            ["C'est vrai ?", "5"]
        ],
        "7":["Si t'as rien pour payer, je te laisse partir de là ptit gars" ,
            ["...","7"]
        ],
        "8" :  ["Alors la nuit était bonne ?", 
                ["Oui merci beaucoup", "9"]
        ],
        "9" : [" Si t'as repris toutes tes forces, je te conseil de parler aux passants dans la rue dehors, ils ont des tas de choses à t'apprendre", 
               ["D'accord merci", "quit"]
        ]
    },
    "Mage":{
        "nom":"Mage",
        "introduction":["Que veux-tu ?",
                        ["apprendre la magie !","1"]
        ],
        "1":["Vois tu, c'est extrémement compliqué la magie. Trop dur pour toi",
             ["Aie ...","2"],
             ["Steuplait, Steuplait","2"]
            ],
        "2":["... Après tout j'ai du temps devant moi, mais vite fait alors",
             ["Vraiment ? Merci beaucoup !","3"]
             ],
        "3":["C'est super simple : tu dis les formules magiques et c'est bon",
             ["C'est ... Juste ça ?","4"]
             ],
        "4":["Oui, allez laisse moi tranquille maintenant",
            ["Sérieux ?, et je me débrouille comme ça ?","5"],
            ["J'ai besoin d'entrainement !", "5"]
            ],
        "5" : ["Bon bon bon, je te créer un entrainement mais après tu me laisse en paix ... Tiens un petit gobelin, tu vas pouvoir t'entrainer dessus",
             ["Merci Mage Harry, je vous suis redevable", "quit"]
        ]
    },
    "John" : {
        "nom" : "John",
        "introduction" : ["Comment puis-je t'aider jeune homme ?",
                         ["Vous pouvez m'expliquer où on est ?", "1"],
                         ["Que peut on faire ici ?", "2"] 
                        ],
        "1": ["Nous sommes à Riolda, ville commerçante, la plus grande du monde de Freldia.",
              ["Merci beaucoup, il y a des choses à faire ici ?", "2"]
        ],
        "2": ["Oui bien sur ! En ce moment, il parait que le mage Harry attends des étudiants pour leur apprendre la magie, il a tellement à nous apprendre.",
            ["Où se trouve t'il ?", "3"]
        ],
        "3" : ["Si tu va vers le sud ouest tu devrait le rencontrer, il est dans le chateau de la ville.",
               ["Merci bien, je vous en dois une", "quit"]
        ]
            

    }
}

"""
PNJ_dialogues contient les PNJ
Un PNJ contient plusieurs états de conversation
Un état de conversation contient plusieurs choix
Chaque choix contient : son texte dis par le joueur PUIS l'état de conversation auquel ça va mener
Si il n'y a qu'un choix : le choix est pris en appuyant sur entrée
"""
def dialoguer_avec_PNJ(nom:str,gameState):
    PNJ : dict = PNJ_dialogues[nom]
    Conversation_en_cours : bool = True
    Stade_de_la_conversation : str = "introduction"
    while Conversation_en_cours: #un passage de la boucle : un choix et on affiche le texte du joueur.
        print()
        print(f"----------->                {PNJ_dialogues[nom]['nom']} :    ",end ="")
        afficher([PNJ[Stade_de_la_conversation][0]],0.05) #on affiche le texte prononcé par le PNJ
        print()

        #print toutes les réponses possibles et les mettre dans choix_possibles
        choix_possibles : list = []
        un_seul_choix = len(PNJ[Stade_de_la_conversation])==2
        if un_seul_choix:                       #cas où on peut juste aller à la suite
            print("Entrée pour continuer")
            print()
            print("q pour quitter")
            print()
        else:                                   #cas où on peut choisir
            for choix in range(1,len(PNJ[Stade_de_la_conversation])):
                choix_possibles.append(str(choix))
            
            #print tous les choix possibles de discussion
            for texteId in choix_possibles:
                print("    ", texteId,":",PNJ[Stade_de_la_conversation][int(texteId)][0])
            print()
            print("     q pour quitter")
            print()


        #récupérer le choix de l'utilisateur
        Choix_de_l_utilisateur : str = input(">>>")

        if un_seul_choix and Choix_de_l_utilisateur=="":
            Choix_de_l_utilisateur = "1"    #on ne peux choisir que le 1
        else: #vérification que le choix est valide
            while (not Choix_de_l_utilisateur.isdigit() or not (Choix_de_l_utilisateur in choix_possibles)) and (not Choix_de_l_utilisateur=="q" or Choix_de_l_utilisateur=="Q"):
                print("")
                print("Entre un choix valide !")
                print("")
                Choix_de_l_utilisateur = input(">>>")

        #traitement du choix
        if Choix_de_l_utilisateur == "q" or Choix_de_l_utilisateur =="Q":
            print("Vous fuyez la conversation")
            Conversation_en_cours = False
        else:
            if PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][0] != "":
                print()
                print(f"----------->                {gameState['nom']} :    ",end ="") #on fait parler le joueur
                afficher([PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][0]],0.05)
                print()
                time.sleep(1.5) #attendre un peu avant de passer à la boucle suivante (temps de réaction du PNJ)
            Stade_de_la_conversation = PNJ[Stade_de_la_conversation][int(Choix_de_l_utilisateur)][1]

        #si on est dans la dernière interaction de la conversation 
        if Stade_de_la_conversation == "quit":
            Conversation_en_cours = False

            
            

