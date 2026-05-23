import random

def nombre_magique(NB_MAGIQUE):
    essais = 4
    print(f"Trouver le nombre magique ( Entre {NB_MIN} et {NB_MAX} ) ")
    print("Vous avez " + str(essais) + " essais")
    print()
    for i in range(0, essais):
        while True:
            nb =input("Quel est le nombre magique ? ")
            try:
                nb = int(nb)
            except ValueError:
                print("ERREUR Veuillez entrer un nombre")
                print()
            else:
                if NB_MIN <= nb <= NB_MAX:
                    break
                print(f"Veuillez entrer un nombre compris entre {NB_MIN} et {NB_MAX}")
                print()
        if nb < NB_MAGIQUE :
            print("Raté !!!   LE NOMBRE MAGIQUE EST PLUS GRAND")
            essais -= 1
            print("Il vous reste " + str(essais) + " essais")
        elif nb > NB_MAGIQUE :
            print("Raté !!!  LE NOMBRE MAGIQUE EST PLUS PETIT")
            essais -= 1
            print("Il vous reste " + str(essais) + " essais")
        else :
            print("Vous avez gagné !!!")
            break
        if i == 3 :
            print("VOUS AVEZ PERDU !!!")
            print("Le nombre magique était " + str(NB_MAGIQUE))
        print()

NB_MIN = 1
NB_MAX = 10
NB_MAGIQUE = random.randint(NB_MIN, NB_MAX)

nombre_magique(NB_MAGIQUE)
