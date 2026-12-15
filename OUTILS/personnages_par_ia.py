def get()->dict:
    return {
    "Boulangère":{
        "nom":"Margot",
        "introduction":["Bonjour mon petit ! Qu'est-ce qui t'amène ?",
                        ["Ça sent bon ici","1"],
                        ["Vous faites du pain depuis longtemps ?","2"],
                        ["Je voulais simplement discuter","3"],
                        ["J'ai faim","4"],
                        ["Qui êtes-vous ?","5"],
                        ["Au revoir","quit"]],

        "1":["Encore heureux ! Tu imagines une boulangerie qui sentirait mauvais ?",
             ["Quel est votre secret ?","6"],
             ["Ça pourrait arriver","7"],
             ["Vous avez raison","introduction"]],

        "2":["Depuis que je suis assez grande pour atteindre le pétrin.",
             ["Vous aimez votre métier ?","8"],
             ["Qui vous a appris ?","9"],
             ["Ce n'est pas trop fatigant ?","10"]],

        "3":["Eh bien, ça change des gens qui ne pensent qu'à manger ! De quoi veux-tu parler ?",
             ["De la vie","11"],
             ["Des gens","12"],
             ["De l'amour","13"],
             ["De la magie","14"],
             ["Racontez-moi une blague","15"],
             ["Finalement, rien","introduction"]],

        "4":["C'est généralement pour cette raison qu'on entre dans une boulangerie.",
             ["Je pourrais avoir du pain gratuitement ?","16"],
             ["Quel est votre meilleur pain ?","17"],
             ["Je pourrais manger un cheval","18"],
             ["Laissez tomber","introduction"]],

        "5":["Margot. Boulangère de métier, philosophe quand la pâte repose.",
             ["Philosophe ?","19"],
             ["Enchanté, Margot","20"],
             ["Vous avez quel âge ?","21"]],

        "6":["De la farine, de l'eau, du sel et beaucoup de patience.",
             ["C'est tout ?","22"],
             ["Et pas de magie ?","14"],
             ["Ça semble facile","23"]],

        "7":["Si ça arrive, c'est que j'ai oublié quelque chose dans le four.",
             ["Ça vous arrive souvent ?","24"],
             ["...","introduction"]],

        "8":["Évidemment ! Il faut bien aimer quelque chose pour se lever avant le soleil.",
             ["Vous vous levez si tôt ?","10"],
             ["Moi, je déteste me lever","25"],
             ["C'est admirable","26"]],

        "9":["Ma mère. Elle disait toujours qu'on reconnaît un bon boulanger à ses mains.",
             ["Pourquoi ses mains ?","27"],
             ["Elle était sévère ?","28"],
             ["C'est une belle tradition","26"]],

        "10":["Mon dos te répondrait mieux que moi.",
              ["Vous devriez vous reposer","29"],
              ["Pourquoi continuer alors ?","30"],
              ["Bon courage","introduction"]],

        "11":["La vie, rien que ça ! Tu ne commences pas par les sujets les plus simples.",
              ["Quel est le sens de la vie ?","31"],
              ["Comment être heureux ?","32"],
              ["Avez-vous des regrets ?","33"],
              ["Parlons d'autre chose","3"]],

        "12":["Les gens sont comme le pain. Certains sont tendres, d'autres ont la croûte dure.",
              ["Et moi, je suis comment ?","34"],
              ["Vous aimez les gens ?","35"],
              ["Certains sont vraiment idiots","36"],
              ["Parlons d'autre chose","3"]],

        "13":["Oh ! Voilà un sujet qui fait lever davantage de sourcils que de pâte.",
              ["Vous croyez au grand amour ?","37"],
              ["Comment séduire quelqu'un ?","38"],
              ["L'amour est une perte de temps","39"],
              ["Je préfère parler d'autre chose","3"]],

        "14":["La magie ? Je transforme de la farine en quelque chose qui rend les gens heureux. Ça compte ?",
              ["Non, je parle de vraie magie","40"],
              ["Oui, évidemment","41"],
              ["Vous aimeriez savoir lancer des sorts ?","42"]],

        "15":["Pourquoi les boulangers sont-ils toujours fatigués ?",
              ["Pourquoi ?","43"],
              ["Je connais déjà la réponse","44"],
              ["Je déteste les blagues","45"]],

        "16":["Et moi, je pourrais avoir de la farine gratuitement ?",
              ["Non","46"],
              ["Pourquoi pas ?","47"],
              ["Vous êtes radine","48"]],

        "17":["Celui qui sort du four. Le pain chaud n'a pas besoin de réputation.",
              ["Vous préférez le pain blanc ou le pain noir ?","49"],
              ["Vous mangez beaucoup de pain ?","50"],
              ["Intéressant","introduction"]],

        "18":["Je te conseille de commencer par la selle. C'est probablement le morceau le plus tendre.",
              ["Très drôle","51"],
              ["Vous êtes bizarre","52"],
              ["...","introduction"]],

        "19":["Bien sûr ! Quand on attend que la pâte lève, on a le temps de réfléchir.",
              ["À quoi pensez-vous ?","53"],
              ["Vous devriez écrire un livre","54"],
              ["Parlons philosophie","11"]],

        "20":["Enchantée également ! Enfin quelqu'un de poli.",
              ["Les gens ne sont pas polis ?","35"],
              ["Merci","introduction"]],

        "21":["Assez pour savoir qu'on ne pose pas cette question à une dame.",
              ["Désolé","55"],
              ["Trente ans ?","56"],
              ["Cinquante ans ?","57"],
              ["Cent ans ?","58"]],

        "22":["C'est tout. Mais avoir les ingrédients ne suffit pas à savoir cuisiner.",
              ["Je pourrais apprendre","23"],
              ["C'est vrai","introduction"]],

        "23":["Tout paraît facile quand c'est quelqu'un d'autre qui travaille.",
              ["Je suis plutôt doué de mes mains","59"],
              ["Vous marquez un point","introduction"]],

        "24":["Seulement quand des bavards me distraient.",
              ["Comme moi ?","60"],
              ["Je vais vous laisser travailler","quit"]],

        "25":["Alors couche-toi plus tôt. Voilà, je viens de résoudre ton problème.",
              ["Ce n'est pas aussi simple","61"],
              ["Quelle sagesse !","19"]],

        "26":["Oh, arrête avec tes compliments, je vais finir par rougir.",
              ["Vous le méritez","62"],
              ["...","introduction"]],

        "27":["Parce qu'elles racontent toutes les années qu'on a passées à travailler.",
              ["C'est poétique","19"],
              ["Montrez-moi vos mains","63"],
              ["Je comprends","introduction"]],

        "28":["Très. Mais elle savait aussi rire de ses propres erreurs. C'est une qualité rare.",
              ["Vous lui ressemblez ?","64"],
              ["C'est une bonne qualité","introduction"]],

        "29":["Le problème avec le repos, c'est qu'on ne peut pas le vendre au poids.",
              ["L'argent ne fait pas le bonheur","65"],
              ["C'est dommage","introduction"]],

        "30":["Parce que j'aime ce que je fais. Et parce qu'il faut bien manger.",
              ["Vous êtes courageuse","26"],
              ["Je comprends","introduction"]],

        "31":["Manger quand on a faim, dormir quand on est fatigué et aimer tant qu'on le peut.",
              ["C'est un peu simpliste","66"],
              ["Ça me plaît","67"],
              ["Comment être heureux ?","32"]],

        "32":["Commence par arrêter de croire que tu dois être heureux à chaque instant.",
              ["Pourquoi ?","68"],
              ["C'est un bon conseil","67"],
              ["Je ne suis pas d'accord","69"]],

        "33":["Bien sûr. Mais je préfère regretter ce que j'ai fait plutôt que ce que je n'ai jamais osé faire.",
              ["Vous êtes courageuse","26"],
              ["Moi, j'ai peur de me tromper","70"],
              ["Parlons d'autre chose","3"]],

        "34":["Je dirais que tu manques encore un peu de cuisson.",
              ["C'est une insulte ?","71"],
              ["Et vous ?","72"],
              ["Très drôle","51"]],

        "35":["Dans l'ensemble, oui. Individuellement, ça dépend des jours.",
              ["Qu'est-ce qui vous agace ?","73"],
              ["Vous êtes sociable","74"],
              ["Parlons d'autre chose","3"]],

        "36":["Certainement. Mais nous sommes tous l'idiot de quelqu'un.",
              ["Même vous ?","75"],
              ["Pas moi","76"],
              ["C'est vrai","3"]],

        "37":["Je crois surtout aux petites attentions répétées pendant de longues années.",
              ["Ce n'est pas très romantique","77"],
              ["C'est plutôt beau","78"],
              ["Parlons d'autre chose","3"]],

        "38":["Écoute cette personne, fais-la rire et évite de parler uniquement de toi.",
              ["Et si ça ne fonctionne pas ?","79"],
              ["Vous êtes experte ?","80"],
              ["Merci du conseil","3"]],

        "39":["Peut-être. Mais toutes les choses agréables ne sont pas obligées d'être utiles.",
              ["Comme quoi ?","81"],
              ["Vous avez raison","3"]],

        "40":["Si je savais faire apparaître du pain, je dormirais trois heures de plus chaque matin.",
              ["Vous seriez riche","82"],
              ["Vous êtes paresseuse","83"],
              ["...","3"]],

        "41":["Enfin quelqu'un qui reconnaît mon immense talent !",
              ["Ne vous emballez pas","84"],
              ["Vous êtes une grande magicienne","85"]],

        "42":["Un sort pour nettoyer la farine serait amplement suffisant.",
              ["Seulement ça ?","86"],
              ["C'est raisonnable","3"]],

        "43":["Parce qu'ils passent leur temps à travailler pour gagner leur pain !",
              ["Elle est horrible","87"],
              ["Ah ah ah !","88"],
              ["Vous en avez une autre ?","89"]],

        "44":["Impossible. Je viens de l'inventer.",
              ["Alors racontez","43"],
              ["Je vous crois","3"]],

        "45":["Quelle existence terriblement sérieuse tu dois mener.",
              ["Effectivement","90"],
              ["Je plaisantais","43"]],

        "46":["Eh bien, nous voilà d'accord.",
              ["...","introduction"]],

        "47":["J'admire ton optimisme, mais il ne remplit pas mes sacs de farine.",
              ["Dommage","introduction"]],

        "48":["Et toi, tu es généreux avec le bien des autres.",
              ["Désolé","55"],
              ["C'est pas faux","introduction"]],

        "49":["Le pain noir nourrit mieux, mais le pain blanc flatte davantage le palais.",
              ["Et le pain brûlé ?","91"],
              ["D'accord","introduction"]],

        "50":["Moins que tu ne le crois. À force d'en voir toute la journée, on finit par rêver de soupe.",
              ["Vous aimez la soupe ?","92"],
              ["Je comprends","introduction"]],

        "51":["Merci, merci. Je donne des représentations gratuites entre deux fournées.",
              ["Racontez-moi une blague","15"],
              ["...","introduction"]],

        "52":["Il faut bien se divertir quand on passe ses journées à parler à de la pâte.",
              ["Vous parlez à votre pâte ?","93"],
              ["...","introduction"]],

        "53":["À tout et à rien. Par exemple, pourquoi les gens veulent-ils toujours ce qu'ils n'ont pas ?",
              ["Parce qu'ils sont insatisfaits","94"],
              ["Parce qu'ils sont ambitieux","95"],
              ["Je ne sais pas","96"]],

        "54":["Un livre ? Avec mes mains pleines de farine, les pages seraient blanches avant même d'être écrites.",
              ["Quel serait son titre ?","97"],
              ["Dommage","3"]],

        "55":["Allez, je ne suis pas rancunière.",
              ["Merci","introduction"]],

        "56":["Oh ! Toi, tu sais parler aux femmes.",
              ["J'ai deviné juste ?","98"],
              ["...","introduction"]],

        "57":["Tu étais pourtant bien sympathique jusqu'à présent.",
              ["Désolé","55"],
              ["...","introduction"]],

        "58":["Et encore, je ne compte pas les années passées sous forme de dragon.",
              ["Vous étiez un dragon ?","99"],
              ["Très drôle","51"]],

        "59":["C'est généralement ce que disent les gens avant de casser quelque chose.",
              ["Vous ne me faites pas confiance ?","100"],
              ["...","introduction"]],

        "60":["Je te laisse tirer tes propres conclusions.",
              ["Je vais partir","quit"],
              ["Je reste encore un peu","3"]],

        "61":["Les choses simples ne sont pas toujours les choses faciles.",
              ["C'est profond","19"],
              ["...","introduction"]],

        "62":["Bon, ça suffit maintenant. Tu vas me donner une trop haute opinion de moi-même.",
              ["...","introduction"]],

        "63":["Regarde-les. Pas très élégantes, mais elles savent ce qu'elles font.",
              ["Elles ont l'air solides","26"],
              ["...","introduction"]],

        "64":["Je l'espère. Même si j'ai probablement hérité de son mauvais caractère.",
              ["Vous n'avez pas mauvais caractère","62"],
              ["Je confirme","84"]],

        "65":["Non, mais il permet d'acheter du beurre. C'est déjà un début.",
              ["Vous aimez le beurre ?","101"],
              ["...","3"]],

        "66":["Les gens compliquent souvent les choses pour avoir l'impression d'être intelligents.",
              ["Vous pensez que je suis idiot ?","71"],
              ["Peut-être","3"]],

        "67":["Tant mieux. Pour une fois que quelqu'un écoute une vieille boulangère.",
              ["Vous n'êtes pas vieille","62"],
              ["...","3"]],

        "68":["Parce que même le meilleur pain devient ordinaire quand on en mange tous les jours.",
              ["Je comprends","3"],
              ["J'aime pourtant beaucoup le pain","50"]],

        "69":["Heureusement ! Ce serait bien ennuyeux si tout le monde pensait comme moi.",
              ["C'est vrai","3"]],

        "70":["Tout le monde se trompe. Moi aussi, et pourtant je recommence chaque matin.",
              ["Merci pour ce conseil","3"],
              ["...","introduction"]],

        "71":["Non, une observation culinaire.",
              ["...","3"]],

        "72":["Moi ? Une vieille miche. Un peu dure à l'extérieur, mais encore bonne à l'intérieur.",
              ["Jolie comparaison","19"],
              ["...","3"]],

        "73":["Les gens qui posent une question sans écouter la réponse.",
              ["Pardon, vous disiez ?","102"],
              ["Je comprends","3"]],

        "74":["Il paraît. Mais j'apprécie aussi beaucoup le silence.",
              ["Je vais vous laisser","quit"],
              ["Continuons à discuter","3"]],

        "75":["Surtout moi ! Je ne prétends pas faire exception.",
              ["Vous êtes humble","26"],
              ["...","3"]],

        "76":["Ah, nous avons donc trouvé l'unique exception de l'humanité !",
              ["Exactement","84"],
              ["Je plaisantais","3"]],

        "77":["Le romantisme, c'est joli. Mais quelqu'un qui pense à toi quand tu es fatigué, c'est mieux.",
              ["Je comprends","3"]],

        "78":["Les belles choses sont souvent les moins spectaculaires.",
              ["...","3"]],

        "79":["Alors accepte-le. On ne force pas un coeur à aimer, pas plus qu'une pâte à lever.",
              ["Merci","3"]],

        "80":["Non. Les experts en amour sont généralement ceux qui en parlent le plus et le comprennent le moins.",
              ["C'est amusant","3"]],

        "81":["Regarder le ciel, rire pour rien, discuter avec un inconnu...",
              ["Comme maintenant ?","103"],
              ["...","3"]],

        "82":["Peut-être. Mais je serais surtout bien reposée.",
              ["...","3"]],

        "83":["Non, économe de mes efforts. La nuance est importante.",
              ["Bien sûr...","3"]],

        "84":["Fais attention, je pourrais te prendre au sérieux.",
              ["...","introduction"]],

        "85":["Je devrais peut-être me fabriquer un chapeau pointu.",
              ["Excellente idée","3"],
              ["...","introduction"]],

        "86":["Les petits problèmes quotidiens méritent aussi de grandes solutions.",
              ["C'est vrai","3"]],

        "87":["Je suis boulangère, pas troubadour. On ne peut pas tout avoir.",
              ["Une autre !","89"],
              ["...","3"]],

        "88":["Ah ! Enfin quelqu'un qui apprécie mon humour.",
              ["Une autre !","89"],
              ["...","3"]],

        "89":["Qu'est-ce qu'un pain qui raconte des mensonges ?",
              ["Je ne sais pas","104"],
              ["Pitié, arrêtez","105"]],

        "90":["Je te prescris deux bonnes nuits de sommeil et une conversation inutile.",
              ["Comme celle-ci ?","103"],
              ["...","3"]],

        "91":["Le pain brûlé flatte surtout les dents de ceux qui veulent s'en débarrasser.",
              ["...","introduction"]],

        "92":["Évidemment. C'est de l'eau qui a fait un effort.",
              ["Belle définition","19"],
              ["...","introduction"]],

        "93":["Oui, mais elle ne me répond jamais. C'est reposant.",
              ["Vous devriez lui poser des questions plus intéressantes","84"],
              ["...","introduction"]],

        "94":["Peut-être. À force de regarder ce qui leur manque, ils oublient ce qu'ils possèdent.",
              ["C'est vrai","3"]],

        "95":["L'ambition est une bonne chose, tant qu'on sait quand s'arrêter.",
              ["...","3"]],

        "96":["Moi non plus. Voilà pourquoi j'y réfléchis.",
              ["...","3"]],

        "97":["Les grandes pensées d'une petite boulangère.",
              ["J'aimerais le lire","26"],
              ["...","3"]],

        "98":["Je préfère préserver le mystère.",
              ["...","introduction"]],

        "99":["Mais non, voyons ! Tu crois vraiment tout ce qu'on te raconte ?",
              ["Oui","106"],
              ["Non","84"]],

        "100":["Je ne confierais pas mon four à quelqu'un que je connais depuis cinq minutes.",
               ["C'est raisonnable","introduction"]],

        "101":["Le beurre améliore presque tout. Sauf les vêtements et les poignées de porte.",
               ["...","introduction"]],

        "102":["Très spirituel. Vraiment.",
               ["...","3"]],

        "103":["Exactement. Toutes les conversations n'ont pas besoin d'avoir un but.",
               ["J'aime bien discuter avec vous","107"],
               ["Je vais y aller","quit"],
               ["Continuons","3"]],

        "104":["Un pain de mauvaise foi ! Bon, celle-là était vraiment mauvaise.",
               ["Effectivement","87"],
               ["J'ai bien aimé","88"]],

        "105":["Très bien, je t'épargne la suivante.",
               ["Merci","3"]],

        "106":["Alors sache que je suis également reine de la lune et duchesse des tartes aux pommes.",
               ["Votre Majesté","85"],
               ["...","introduction"]],

        "107":["Et moi aussi, mon petit. Ça fait du bien de parler sans que personne ne soit pressé.",
               ["Parlons encore","3"],
               ["Au revoir Margot","quit"]]
    },
    }