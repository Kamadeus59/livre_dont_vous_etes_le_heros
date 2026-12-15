import time
import msvcrt

def afficher(texte: str, speed = 0.02,skippable = True) -> None:
    """
    Affiche le texte caractère par caractère.
    Une touche permet d'afficher directement tout le texte.
    """
    acceleration = False
    for phrase in texte:
        for mot in phrase.split():
            for caractere in mot:
                if msvcrt.kbhit() and skippable:
                    msvcrt.getch()
                    
                    acceleration = True
                print(caractere, end="", flush=True)
                if not acceleration:
                    time.sleep(speed)
            print(" ", end="", flush=True)
            if mot[-1] in [".", "!", "?", ":", ";"] and not acceleration:
                time.sleep(0.01)
            if not acceleration:
                time.sleep(0.01)
        print()