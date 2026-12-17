def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    gameState: dict = {
        "nom": '',
        "inventaire": ['épée en bois'],
        "map" : [],
        "position" : (2,11), # postion[0] = X, postion[1] = Y   /// 1122 = [2,11]
        "ancienne position":(2,11),
        "ID_map" : 1122, #l'id de la tuile sur laquelle on est. Départ : 1122 
        "lieux visités" :[],
        "vie" : 10,
        "vie_maximum" : 10,
        "magie_débloquée" : False,
        "mort" : False
    }
    iteration_page = 1
    for y in range(14):
        gameState["map"].append([])
        for x in range(14):
            if x == 0 or x == 13 or y == 0 or y == 13 :
                gameState["map"][y].append(-1)
            else:
                if iteration_page < 10: 
                    gameState["map"][y].append("1" + "0" + "0"+str(iteration_page))
                elif iteration_page < 100:
                    gameState["map"][y].append("1" + "0"+str(iteration_page))
                else: 
                    gameState["map"][y].append("1" + str(iteration_page))
                iteration_page += 1
    for y in range(14):
        gameState["lieux visités"].append([])
        for x in range(14):
            gameState["lieux visités"][y].append("inconnu") #Initialisation des lieux non visités
            
    return gameState
