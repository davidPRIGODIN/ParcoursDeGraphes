VERTEX = 10680
DEGREE = [0 for i in range(VERTEX)]

f = open("data/sommets-et-ses-voisins.txt", "r")
lines = f.readlines()
nombre_de_lignes = len(lines)
f.close()


def Compute_degree(start):
    """
    " On ne travaille qu'avec une seule liste pour l'optimisation 
    " La première partie de la liste contient les sommets au tour précédent, la seconde contient les sommets en cours
    """
    
    l = [str(start)]
    sommets = 0
    
    
    print("\nDegre",start)                                             #Pour afficher la progression
    while True:

        #Voisins du dessus 
        cpt=0
        while cpt < nombre_de_lignes:
            if(lines[cpt].split(' ')[0] == l[0]):                       #lines[cpt].split(' ')[0] = $1                   
                i=1                
                while lines[cpt].split(' ')[i] != "\n":                 #On ne met pas les '\n'
                    l.append(lines[cpt].split(' ')[i])                  #On ajoute les nouveaux sommets
                    sommets+=1
                    i+=1
                break
            cpt+=1 
        

        #Voisins du dessous
        cpt_d = 0
        while cpt_d < nombre_de_lignes:                          #On ajoute les sommets qui contiennent le sommet que l'on cherche, jusqu'à ce que l'on trouve notre sommet
            i=1
            while lines[cpt_d].split(' ')[i] != "\n":
                if lines[cpt_d].split(' ')[i]==l[0]:     
                    l.append(lines[cpt_d].split(' ')[0])
                    sommets+=1
                    break
                i+=1
            cpt_d+=1
        DEGREE[start] += sommets
        return;
        
           
       
        
    




if __name__ == '__main__':
    r = open("outputs/Degrés.txt", "w")
    for i in range(VERTEX):
        Compute_degree(i)

    for i in range(VERTEX):
        r.write("\n"+str(i)+" "+str(DEGREE[i])) 
    r.close()
    print("\nTerminé")
