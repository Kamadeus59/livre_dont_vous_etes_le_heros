from ASCII import ascii_interface
from OUTILS import map
from OUTILS import inventaire
def interface(options = None):
    '''
    Affiche l'interface du jeu.
    '''
    if options == None:
        options = [*interface_de_base()]
        print(options)
    ascii_interface.afficher_menu(options)
    #afficher le menu
    validAnswer = False

def interface_de_base():
    dic1 = dic_interface("MAP (M)", "Cyan", 26)
    dic2 = dic_interface("SE DEPLACER (D)", "Rouge", 42)
    dic3 = dic_interface("INVENTAIRE (I)", "Magenta", 40)
    return dic1, dic2, dic3

def dic_interface(texte : str, couleur : str, largeur : int):
    dic = {"texte" : texte,
           "couleur" : couleur,
           "largeur" : largeur}
    return dic

def ouvrir_map(gameState):
    '''
    Permet d'afficher la map dans le cmd
    '''
    map.afficher_map(gameState)

def ouvrir_inventaire(gameState):
    '''
    Permet d'afficher l'interface dans le cmd
    '''
    inventaire.ouvrir_inventaire(gameState)


