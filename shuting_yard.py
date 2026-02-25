

def tokenize(expression : str) :
    tokens = []
    chiffres = ""

    ### GÉRER L'EXPRESSION
    for caractere in expression :
        #si c'est un nombre : flottant/int
        if caractere.isdigit() or caractere == "." :
            #rajoute le à chiffres
            chiffres += caractere 
        elif caractere in "+-*/()" :
            #former le chiffre avant d'ajouter l'opérateur, ensuite rajoute l'opérateur
            if chiffres :
                tokens.append(chiffres)
                chiffres = ""
            tokens.append(caractere)
        elif caractere == " " :
            continue   #ignore les espaces
        else :
            raise ValueError(f"opérateur inconnu : {caractere}") #gérer les opérateurs inconnus
    if chiffres :
        tokens.append(chiffres)

    return tokens 


