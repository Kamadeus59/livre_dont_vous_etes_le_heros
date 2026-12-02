import time

def afficher(texte: str, speed = 0.02) -> None:
    """
    Affiche le texte caractère par caractère avec un délai.
    """
    for phrase in texte:
        for mot in phrase.split():
            for caractere in mot:
                print(caractere, end="", flush=True)
                time.sleep(speed) #permet un petit temps d'attente entre chaque caractere des mots 
            print(" ", end="", flush=True)
            if mot[-1] in [".", "!", "?",":",";"]:
                time.sleep(0.5)
            time.sleep(0.01)
        print()
        
