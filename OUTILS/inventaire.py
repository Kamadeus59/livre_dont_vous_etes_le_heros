from OUTILS import combat
def ouvrir_inventaire(gameState : dict):
    """
    Ouvre l'inventaire du héros et permet de l'utiliser.

    gameState : le dictionnaire du jeu (contient "inventaire" et "vie" du héros)

    Retourne le dictionnaire gameState mis à jour.
    """
    print("> Votre arme :",gameState["inventaire"][0])
    print("    > degats :",combat.biblio_armes(gameState["inventaire"][0])[0]),
    print("    > difficulté :",combat.biblio_armes(gameState["inventaire"][0])[1])
    for i in range(1,len(gameState["inventaire"])):
        print("> ",gameState["inventaire"][i])
    print("Vous avez", gameState["vie"], "points de vie")

    # A IMPLEMENTER