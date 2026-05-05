# Exercice 3 — Jeu de devinette avec correspondances

## Objectif
Créer un jeu où l'utilisateur doit deviner un nombre aléatoire entre 1 et 100.  
Le programme utilise des correspondances pour fournir des indices :
- trop petit
- trop grand
- correct

---

##  Fonctionnement

1. Le programme génère un nombre aléatoire.
2. L'utilisateur propose une valeur.
3. Le programme compare et utilise un dictionnaire pour afficher l'indice approprié.
4. La boucle continue jusqu'à ce que l'utilisateur trouve le bon nombre.

---

##  Code Python

```python
import random

nombre_secret = random.randint(1, 100)

indices = {
    -1: "Trop petit !",
    1: "Trop grand !",
    0: "Bravo, vous avez trouvé !"
}

trouve = False

while not trouve:
    guess = int(input("Devinez le nombre (entre 1 et 100) : "))

    if guess < nombre_secret:
        resultat = -1
    elif guess > nombre_secret:
        resultat = 1
    else:
        resultat = 0
        trouve = True

    print(indices[resultat])
