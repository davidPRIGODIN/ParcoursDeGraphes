VERTEX = 10680

with open("outputs/Valeurs_degrés.txt","r") as Valeurs_degres:
    lines = Valeurs_degres.readlines()
    Valeurs_degres.close()
    len_lines = len(lines)
    max = 0
    for i in range(VERTEX):
        if int(lines[i]) > max:
            max = int(lines[i])
    
    NUMBER_OF_VERTEX = [0 for i in range(max)]
    for i in range(len_lines):
        NUMBER_OF_VERTEX[int(lines[i])-1] += 1                

    if __name__ == '__main__':
        #Les dernières lignes ne s'affichent pas, mais elles sont bien là
        #On peut les voir quand on passe à Windows
        Pourcentage_degres = open("outputs/Pourcentage_degrés.txt", "w")
        for i in range(max):
            pourcentage = (NUMBER_OF_VERTEX[i] / VERTEX)*100
            Pourcentage_degres.write(str(i+1)+" "+str(pourcentage)+"\n") #Indice du tableau = degré  ; Valeur = pourcentage  
        Pourcentage_degres.write("")
        Pourcentage_degres.close()
