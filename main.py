"""Fichier permettant d'encoder une chaine de caractères par une liste de tuples """
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne liste de tuples encodant chaîne de caractères passée en argument selon algo itératif
    """
    if not s:
        return []
    c = [s[0]] # liste des caractères
    o = [1] # listes des occurences
    for k in range(1,len(s)):
        if s[k] == c[-1]: # si le caractère courant est le même que le précédent
            o[-1] += 1 # on incrémente le nombre d'occurences du dernier caractère de la liste O
        else:
            c.append(s[k]) # on ajoute le caractère courant à la liste des caractères
            o.append(1) # on ajoute 1 à la liste des occurences
    return list(zip(c,o)) # on retourne la liste des tuples

def artcode_r(s):
    """retourne liste de tuples encodant chaîne de caractères passée en argument selon algo récursif
    """
    if not s: # cas de base
        return []
    i=0
    u=s[0]
    while i<len(s) and s[i]==u:# recherche nombre de caractères identiques au premier
        i+=1
    return [(u,i)] + artcode_r(s[i:]) # appel récursif

def main():
    """fonction principale de test des fonction iterative et recursive"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
