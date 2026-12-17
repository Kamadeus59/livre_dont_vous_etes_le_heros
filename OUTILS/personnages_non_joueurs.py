from OUTILS.affichage_texte import afficher
from OUTILS import personnages_par_ia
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
    "Mendiant":{
        "nom":"Mendiant",
        "introduction":["Une petite pièce pour un pauvre homme ?",
                        ["Je n'ai pas d'argent","1"],
                        ["Pourquoi es-tu ici ?","2"],
                        ["Non","quit"]],
        "1":["Alors assieds-toi à côté de moi, on va faire fortune ensemble.",
             ["Très drôle","quit"],
             ["Comment en es-tu arrivé là ?","2"]],
        "2":["J'étais autrefois un chevalier au service du roi.",
             ["Que s'est-il passé ?","3"],
             ["Je ne te crois pas","4"]],
        "3":["J'ai refusé d'exécuter un ordre. Certains ordres ne devraient jamais être donnés.",
             ["Quel ordre ?","5"]],
        "4":["Le roi non plus ne me croyait pas.",
             ["...","quit"]],
        "5":["Tu es bien curieux. Méfie-toi de cette qualité, elle pourrait te coûter la vie.",
             ["...","quit"]]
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
            ["Oh ! merci beaucoup", "8"]
        ],
        "6":["Ouhlaaa, peu pour moi ces histoires glauque. Bon vu que t'as l'air pas très bien je veux bien te loger.",
            ["C'est vrai ?", "5"]
        ],
        "7":["Si t'as rien pour payer, je te laisse partir de là ptit gars" ,
            ["...","quit"]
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
        "3":["C'est super simple : tu n'as qu'a épeller les formules magiques en un temps donné",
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
            

    },

    "Forgeron":{
        "nom":"Forgeron",
        "introduction":["Qu'est-ce que tu veux ? J'ai du travail moi.",
                        ["Une épée","1"],
                        ["Des renseignements","2"],
                        ["Rien","quit"]],
        "1":["Avec tes petits bras ? Tu ferais mieux de prendre une dague.",
             ["Je suis plus fort que j'en ai l'air","3"],
             ["Tu as peut-être raison","4"]],
        "2":["Je travaille le fer, pas les ragots.",
             ["Tu ne sais vraiment rien ?","5"],
             ["D'accord","quit"]],
        "3":["C'est ce que disait mon ancien apprenti. Il lui manque trois doigts maintenant.",
             ["...","quit"]],
        "4":["Au moins, tu n'es pas complètement idiot.",
             ["Merci...","quit"]],
        "5":["Les livraisons de fer n'arrivent plus depuis une semaine. Quelque chose rôde dans la forêt.",
             ["Intéressant","quit"]]
    },



    "Vieille femme":{
        "nom":"Vieille femme",
        "introduction":["Approche, jeune voyageur. Je reconnais ce regard.",
                        ["Quel regard ?","1"],
                        ["Qui êtes-vous ?","2"],
                        ["Je suis pressé","quit"]],
        "1":["Celui des gens qui pensent pouvoir changer le monde.",
             ["Et pourquoi pas ?","3"],
             ["Vous vous trompez","4"]],
        "2":["Une femme qui a vécu suffisamment longtemps pour savoir qu'elle ne sait rien.",
             ["...","quit"]],
        "3":["Commence donc par comprendre le monde avant de vouloir le changer.",
             ["Comment faire ?","5"]],
        "4":["Je l'espère pour toi.",
             ["...","quit"]],
        "5":["Écoute tes ennemis autant que tes amis. Les deux ont des raisons de te mentir.",
             ["Je m'en souviendrai","quit"]]
    },
    "Aventurier":{
        "nom":"Rémi Bernard",
        "introduction":["Que viens-tu faire par ici, si proche du roi des dragons",
                        ["Du roi des dragons ?","1"],
                        ["Je viens arracher le roi des dragons","2"],
                        ["Je visite","quit"]],
        "1":["Oui, tu sais le dragon qui terrorise le monde entier ? ",
                ["Et pourquoi pas ?","3"],
                ["Vous vous trompez","4"]],
        "2":["Oooh c'est vrai ? Tu nous délivrerais de son emprise ?",
                ["Oui !","4"]],
        "3":["D'accord ! fais bien attention à toi, ne va pas dans le cratère, le roi des dragon y vit..",
                ["Le roi des dragons ?","1"],
                ["Ok !","quit"]],
        "4":["Tu serais notre héros. Il faut que tu sois très fort pour le battre. Tu te sens prêt ?",
                ["Oui Carrément !","10"],
                ["Je ne sais pas comment m'améliorer...","5"]],
        "5":["Ah oui ? Eh bien, il n'y a rien de tel que l'entraînement. Entraîne toi à prononcer les formules, et améliore tes timings lors du combat à l'épée !",
                ["D'accord ! je pense que je suis prêt.","10"],
                ["Comment améliorer mon arme ?","6"]],
        "6":["Eh bien, tu peux trouver des meilleurs armes en te promenant dans le monde ! les armes ont une difficulté et une puissance, essaie de trouver une arme puissante, mais pas trop difficile à utiliser !",
             ["Une difficulté ?","7"],
             ["D'accord ! Si je trouve une meilleure arme, je la prendrai !","10"]],
        "7":["Oui, une arme plus difficile demande d'avoir des bons réflexes, et d'avoir un bon sens du timing !",
             ["d'accord !","10"]],
        "10":["Eh bien, je te souhaite bonne chance, et que tu accomplisses ton destin !",
              ["Compte sur moi !","quit"]]
    },
    "Akali":{
        "nom" : "Akali",
        "introduction" : ["Tu comptes vraiment traverser ce pont ?",
                          ["Evidemment qu'est ce que tu crois ?", "1"]
                          ],
        "1" : ["Tu me fais rire, comme si t'en avais les capacités.", 
               ["Je les ai, si il faut te le prouver ça sera avec plaisir", "2"]
               ],
        "2" : ["Ca me va ! Montre moi ce que tu vaux.", 
               ["Viens donc gouter à ma magie", "3"]
               ],
        "3" : ["La magie c'est bien, l'acier c'est mieux.",
               ["Ne t'inquiète pas pour moi, j'ai aussi de ça en stock.", "quit"]
        ]
    },
    "Cassiopeia" :{
        "nom" : "Cassiopeia",
        "introduction" : ["Oh ! Un voyageur. Que nous vaut le plaisir de votre visite ?",
                          ["Vous êtes ... Moitié serpent, Moitié femme ?", "1"],
                          ["Je part à l'aventure voyez vous, pret à combattre tout type de monstre", "2"]],
        "1" : ["Et oui, voyez vous, je me suis fait trahir par ma propre soeur. Cette malédiction en est la conséquence.",
               ["Je vous plains, je ne saurais comment faire à votre place.", "3"]],
        "2" : ["Et bien ! J'espère que vous ne m'en prenez pas pour un malgré mon apparence...",
               ["C'est vrai qu'elle dénote mais vous avez l'air amical.", "4"]],
        "3" : ["On s'y habitue... Où allez vous ?", 
               ["Vers la ville du nord est, c'est là où se trouve ma quête.", "5"],
               ["Là où le destin me mêne, mais surement vers le nord est.", "5"]],
        "4" : ["Vous êtes fort sympathique mon brave.",
               ["Il faut bien se faire des compagnons sur la route plutot que toujours des ennemis.", "5"]],
        "5" : ["Face à tant de gentillesse je peux me résoudre qu'à vous donnez un conseil.",
               ["Quoi donc ?", "6"]],
        "6" : ["Il parait que dans l'une des maison de la ville la plus proche résidait le maitre forgeron. Il aurait laisser dans sa maison une épée d'une extrême rareté. Il parait qu'elle est la mieux forger au monde.",
               ["Merci pour ce conseil, je tacherai dans mon souvenir lors de mon périple.", "quit"],
               ["J'espere que c'est vrai, j'ai hate de voir cette épée. Merci beaucoup.", "quit"]]
               
    },
    "Smolder" : {
        "nom" : "Smolder",
        "introduction" : ["Mamaaaaaaaaaaan ! C'est pas du jeu ! Je devais gagner d'abord !", 
                            ["On ne défi jamais le maitre ...", "1"],
                            ["Avec un peu d'entrainement tu sais on peut tout accomplir", "1"]              
            ],
        "1" : ["Un jour, je serais le plus grand de tout les dragons !",
               ["Mais oui j'y crois ...", "quit"]
               ]
    },
    "Plaki" : {
    "nom" : "Plaki",
    "introduction" : [
        "Bonjour, je suis Plaki, le maître de ce précieux bijou.",
        ["Enchanté, maître Plaki.", "1"],
        ["Pourquoi es-tu le maître de ce bijou ?", "2"]
    ],
    "1" : [
        "Bienvenue dans mon domaine, aventurier. Je suis celui qui détient les connaissances sur ce bijou.",
        ["Depuis combien de temps possèdes-tu ce bijou ?", "3"]
    ],
    "2" : [
        "Je suis le maître de ce bijou depuis des siècles. J'en connais chaque secret et chaque pouvoir.",
        ["Quels secrets renferme-t-il ?", "3"]
    ],
    "3" : [
        "Ce bijou renferme un pouvoir exceptionnel, mais son histoire est bien plus mystérieuse que tu ne le penses...",
        ["Raconte-moi son histoire !", "4"]
    ]
    },
    "Nunu" : {
        "nom" : "Nunu",
        "introduction" : [
            "Salut ! Je suis Nunu, et voici Willump ! La plus gentille boule de poil que tu puisses rencontrer !",
            ["Salut Nunu ! Enchanté de te rencontrer.", "1"],
            ["Wow, Willump est énorme ! Comment est-ce que tu fais pour le contrôler ?", "2"]
        ],
        "1" : ["Toi aussi tu es perdu ?",
               ["Oui, un peu...", "3"],
               ["Non, je suis juste curieux de savoir ce qui se passe ici.", "4"]
        ],
        "2" : ["Willump est mon compagnon fidèle. Il m'aide à explorer le monde et à protéger les habitants.",
               ["C'est incroyable ! Vous devez être un duo redoutable.", "1"]],
        "3" : ["Hahahahaha on est trois...", ["Oh mince ...", "4"]],
        "4" : ["Si tu pouvais m'aider. J'avais une quête mais j'ai completement oublié ce que c'était. Mon seul indice était qu'elle était au nord est.",
               ["Ne t'inquiète pas, je vais t'aider. Pour sortir d'ici. va vers l'ouest pendant 2/3kilomètres, tu devrais tomber sur un village dans les bois. Pour ta quête je vais m'en occuper.", "7"]],
    },
    "Sage": { #Faite par IA
    "nom": "Sage",
    "introduction": [
        "Approche, voyageur. Je ressens en toi une force certaine... mais aussi une agitation qui trouble ton esprit.",
        ["Qui êtes-vous ?", "1"],
        ["Je suis déjà assez fort pour me défendre.", "2"],
        ["Que voulez-vous dire par agitation ?", "3"]
    ],
    "1": [
        "Je suis Sage. J'ai consacré ma vie à comprendre l'équilibre entre le corps et l'esprit. Et toi, jeune voyageur, que cherches-tu réellement ?",
        ["Je veux devenir plus fort.", "4"],
        ["Je veux accomplir mon destin.", "5"]
    ],
    "2": [
        "La confiance est une qualité précieuse. Mais l'excès de confiance est le premier pas vers la chute. La force ne se mesure pas uniquement à ce que tu peux détruire.",
        ["Alors comment mesurer ma force ?", "4"],
        ["Je n'ai pas besoin de leçons.", "6"]
    ],
    "3": [
        "Ton esprit semble toujours courir vers le prochain combat, la prochaine victoire, le prochain obstacle. Mais dis-moi... sais-tu seulement rester immobile lorsque tout autour de toi s'effondre ?",
        ["Je ne sais pas vraiment...", "7"],
        ["Je n'ai pas le temps de réfléchir.", "6"]
    ],
    "4": [
        "Alors écoute attentivement. Un guerrier qui ne maîtrise pas ses émotions devient prisonnier de ses propres réactions. Apprends à observer avant d'agir, à respirer avant de répondre et à réfléchir avant de frapper.",
        ["Comment puis-je apprendre cela ?", "7"]
    ],
    "5": [
        "Un destin ne se conquiert pas dans la précipitation. Chaque pas compte, même ceux qui semblent insignifiants. Si tu souhaites aller loin, tu dois d'abord apprendre à te connaître.",
        ["Et comment faire ?", "7"]
    ],
    "6": [
        "Je comprends. Tu crois que la force consiste à ne jamais douter. Mais sache ceci : reconnaître ses faiblesses demande parfois plus de courage que d'affronter un ennemi.",
        ["Je... n'avais jamais vu les choses ainsi.", "4"],
        ["Je préfère apprendre par moi-même.", "quit"]
    ],
    "7": [
        "Ferme les yeux un instant. Inspire lentement... puis expire. Ne cherche pas à chasser tes pensées. Laisse-les passer sans les laisser te contrôler.",
        ["Je me sens plus calme.", "8"],
        ["Je n'arrive pas à faire le vide.", "9"]
    ],
    "8": [
        "Bien. Tu viens de comprendre une chose essentielle : le calme n'est pas l'absence de peur ou de colère. C'est la capacité à ne pas leur laisser décider à ta place.",
        ["Et cela me rendra plus fort ?", "10"]
    ],
    "9": [
        "C'est normal. La maîtrise de soi ne s'obtient pas en un instant. Ne sois pas dur envers toi-même. Chaque tentative est un progrès, chaque échec une occasion de mieux te comprendre.",
        ["Je vais continuer à essayer.", "10"]
    ],
    "10": [
        "Alors retiens ces paroles, voyageur. Lorsque ton adversaire cherchera à te faire perdre patience, reste maître de ton esprit. Lorsque la peur te fera hésiter, avance avec lucidité. Et lorsque tu tomberas, relève-toi sans laisser la rancœur guider tes pas.",
        ["Je comprends maintenant. Je deviendrai plus fort, sans perdre le contrôle de moi-même.", "11"]
    ],
    "11": [
        "Voilà. Tu n'as pas besoin de devenir quelqu'un d'autre pour devenir puissant. Renforce ton corps, affine ton esprit et protège la paix que tu viens de trouver. La véritable maîtrise commence lorsque tu n'as plus besoin de prouver ta force à qui que ce soit.",
        ["Merci Sage. Je n'oublierai pas vos enseignements.", "quit"]
    ]
},
} | personnages_par_ia.get()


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

        if un_seul_choix:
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

            
            

