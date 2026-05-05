import random

# Génération du nombre
nombre_secret = random.randint(1, 100)

# Dictionnaire des correspondances
indices = {
    -1: "Trop petit !",
    1: "Trop grand !",
    0: "Bravo, vous avez trouvé !"
}

trouve = False

while not trouve:
    guess = int(input("Devinez le nombre (entre 1 et 100) : "))

    # Comparaison
    if guess < nombre_secret:
        resultat = -1
    elif guess > nombre_secret:
        resultat = 1
    else:
        resultat = 0
        trouve = True

    print(indices[resultat])
