import time
import random
from random import randint


# exercice 1 A
def affichage():
    N = int(input("Entrez votre chiffre/nombre"))
    result = 0
    for i in range(0, N+1):
        result += i
    return result

# print(affichage())

# Exercice 1 B

def boucle_attente():
    n = None
    while n != 100:
        n = int(input("Donnez une valeur pour n :"))
    return "La boucle s'est stopée"

# print(boucle_attente())

# Exercice 1 C

def valeur_reele_10():
    liste = []
    for i in range(10):
        n = int(input("Donnez un chiffre entre 0 et 20 :"))
        liste.append(n)
    val_inf = []
    val_sup_egal = []
    val_sup = []
    for j in range(len(liste)):
        if liste[j] < 10 :
            val_inf.append(liste[j])
        elif liste[j] >= 10 and liste[j] <= 15 :
            val_sup_egal.append(liste[j])
        elif liste[j] > 15 :
            val_sup.append(liste[j])
    return val_inf, val_sup_egal, val_sup

#print(valeur_reele_10())

# Exercice 1 D

def exo1D():
    X = int(input("Donnez la valeur de X (>1) : "))
    somme = 0
    N = 0
    while somme + N <= X:
        somme += N
        N += 1
    print("Le plus grand N est :", N - 1)

#print(exo1D())

# Exercice 2

def timer_for():
    n = int(input("Entrez un entier positif"))
    for i in range(n , -1, -1):
        print(i)
        time.sleep(1)

# print(timer_for())

def timer_while():
    n = int(input("Entrez un entier positif : "))
    while n >= 0:
        print(n)
        time.sleep(1)
        n -= 1

#print(timer_while())

# Exercice 3

def nombre_mystere():
    n = randint(0,100)
    nbre = 0
    while True:
        test = int(input("Donnez une valeur :"))
        nbre += 1
        if test == n :
            print("Vous avez trouvé ! Avec comme nombre d'essai", nbre)
        elif test < n :
            print("Trop petit !")
        elif test > n :
            print("Trop grand !")

#print(nombre_mystere())

# Exercice 4

def factorielle_for():
    n = int(input("Choisir le chiffre :"))
    fact = 1
    for i in range(1, n+1):
        fact *= i
        print(f"Étape {i} : {fact}")
    return fact


def factorielle_while():
    n=int(input("Choisir le chiffre :"))
    fact = 1
    i = 1
    while i <= n:
        fact *= i
        print(f"Étape {i} : {fact}")
        i += 1
    return fact

#print(factorielle_while())
#print(factorielle_for())
