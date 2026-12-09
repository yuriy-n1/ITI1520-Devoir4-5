#Question 1
"""Cette fonction dessine recursivement une pyramide/triangle des apostrophes * avec le montant n de lignes  
"""
#triangle contrat de type: (int) -> None

def triangle(n):
    if n < 1:
        return
    else:
        triangle(n-1)
        print("*"*n)

#Question 2
"""Cette fonction dessine recursivement une pyramide/triangle des apostrophes * avec le montant n de lignes, et apres la même triangle en inverse
"""
#etoiles contrat de type: (int) -> None
def etoiles(n):
    if n < 1:
        return
    else:
        print("*"*n)
        etoiles(n-1)
        print("*"*n)

#Question 3
"""Cette fonction prend une liste et comme deuxième paramètre le nombre des éléments de la liste, et retourne le produit des éléments positifs (> 0).
"""
#prodListePos_rec contrat de type: ([], int) -> int
def prodListePos_rec(liste, n):
    if n < 1:
        return 1
    else:
        prod = prodListePos_rec(liste, n-1)

        if liste[n-1] > 0:
            return prod * liste[n - 1]

        return prod

"""Cette fonction prend une liste, et retourne le produit des éléments positifs (> 0).
"""
#prodLRec1 contrat de type: ([]) -> int
def prodLRec1(liste):
    if len(liste) == 0:
        return 1
    
    premier = liste[0]
    rem = liste[1:]

    if premier > 0:
        return premier * prodLRec1(rem)

    return prodLRec1(rem)
