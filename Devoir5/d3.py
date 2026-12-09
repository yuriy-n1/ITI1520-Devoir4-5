#Question 1
"""
Cette fonction lit un liste et retourne le montant de chiffres plus que 100
"""
#contrat de type: ([]) -> int 
def compte100(x):
    plus = 0
    for i in x:
        if i > 100:
            plus += 1
    return plus
    
    

#Question 2
"""
Cette fonction lit un liste d'entiers et retourne la somme des chiffres qui sont divisibles par 2 (nombres pairs)
"""
#contrat de type: ([]) -> int
def sommeListeDiv2(x):
    somme = 0
    for i in x:
        if i % 2 == 0:
            somme +=i
    return somme

#Question 3
"""
Cette fonction lit une chaine de caracteres et verifie s'il y a une chaine de trois chiffres conseuctifs qui sont egales. 
"""
#contrat de type: (str) -> bool
def triples(x):
    for i in range(0, len(x)- 1):
        if x[i] == x[i+1] and x[i] == x[i+2]:
            return True

    return False
            

#Question 4
"""
Cette fonction compte le montant de chiffres egales consecutive et retourne une chaine de caracteres qui montre la sequence et frequences des caracteres ("aabbbbccaaaaa" retourne "a2b4c2a5")
"""
#contrat de type: (str) -> str
def momo(x):
    if x == "":
        return x
    
    resultat = ""
    freq = 1
    
    for i in range(1, len(x)):
        if x[i] == x[i-1]:
            freq += 1
        else:
            resultat += x[i-1] + str(freq)
            freq = 1
            
    #Pour trouver la derniere element d'un liste: https://stackoverflow.com/questions/930397/how-do-i-get-the-last-element-of-a-list
    resultat += x[-1] + str(freq)
    
    return resultat

#Question 5
"""
Cette fonction fait la meme chose que momo() mais sans les chiffres, en effet elle enleve des repetitions consecutifs des caracteres egales.
"""
#contrat de type: (str) -> str
def noDup(x):
    if x == "":
        return x
    
    resultat = x[0]
    for i in range(1, len(x)):
        if x[i] != x[i-1]:
            resultat += x[i]
            
    return resultat
