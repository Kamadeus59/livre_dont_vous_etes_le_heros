def ouvrir_inventaire(gameState : dict):
    """
    Ouvre l'inventaire du héros et permet de l'utiliser.

    gameState : le dictionnaire du jeu (contient "inventaire" et "vie" du héros)

    Retourne le dictionnaire gameState mis à jour.
    """
    print("Voici votre inventaire :", gameState["inventaire"])
    print("Vous avez", gameState["vie"], "points de vie")

    # A IMPLEMENTER