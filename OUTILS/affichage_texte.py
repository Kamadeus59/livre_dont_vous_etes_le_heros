import time

def afficher(texte: str, speed = 0.05) -> None:
    """
    Affiche le texte caractère par caractère.
    Une touche permet d'afficher directement tout le texte.
    """
    acceleration = False
    for phrase in texte:
        for mot in phrase.split():
            for caractere in mot:
                print(caractere, end="", flush=True)
                if not acceleration:
                    time.sleep(speed)
            print(" ", end="", flush=True)
            if mot[-1] in [".", "!", "?", ":", ";"]:
                time.sleep(0.3)
        print()