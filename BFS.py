VERTEX = 10680
DISTANCE_SUM = []
visited = [False for i in range(VERTEX)]  #Indispensable pour garantir la fiabilité du résultat

f = open("data/sommets-et-ses-voisins.txt", "r")
lines = f.readlines()
nombre_de_lignes = len(lines)
f.close()


def BFS(start):
    """
    " On ne travaille qu'avec une seule liste pour l'optimisation 
    " La première partie de la liste contient les sommets au tour précédent, la seconde contient les sommets en cours
    """
    

    l = [str(start)]
    d = 0
    sommets = 0
    visited[start] = True
    
    print("\nBFS",start)                                                #Pour afficher la progression (1)
    while True:
        print(d)                                                        #Pour afficher la progression (2)

        len_l = len(l)  

        #On va une fois au dessus
        for n in range (len_l):
            cpt=0
            while cpt < nombre_de_lignes:
                if(lines[cpt].split(' ')[0] == l[n]):                   #lines[cpt].split(' ')[0] = $1               
                    i=1                
                    while lines[cpt].split(' ')[i] != "\n":             #On ne met pas les '\n'
                        if visited[int(lines[cpt].split(' ')[i])]:      #On ne met pas les sommets déjà parcourus
                            i+=1
                            continue
                        l.append(lines[cpt].split(' ')[i])              #On ajoute les nouveaux sommets
                        visited[int(lines[cpt].split(' ')[i])] = True
                        sommets+=1
                        i+=1
                    break
                cpt+=1 

        #On va une fois en dessous
        for n in range (len_l):
            cpt_d = 0
            while cpt_d < nombre_de_lignes:                          #On ajoute les sommets qui contiennent le sommet que l'on cherche, jusqu'à ce que l'on trouve notre sommet
                i=1
                while lines[cpt_d].split(' ')[i] != "\n":
                    if lines[cpt_d].split(' ')[i]==l[n] and visited[int(lines[cpt_d].split(' ')[0])]==False:      #On ne met pas les sommets déjà parcourus
                        l.append(lines[cpt_d].split(' ')[0])
                        visited[int(lines[cpt_d].split(' ')[0])] = True
                        sommets+=1
                        break
                    i+=1
                cpt_d+=1

        i = len_l
        while i>0:                                                      #On vide la première partie de la liste
            l.pop(0)
            i-=1

        if sommets > 0:
            try:
                DISTANCE_SUM[d] += sommets
            except IndexError:
                DISTANCE_SUM.append(0)
                DISTANCE_SUM[d] += sommets  
        else:
            return; 
        sommets = 0
        d+=1


def Results():
    diametre = 0
    sommets = 1

    len_DISTANCE_SUM = len(DISTANCE_SUM)
    print("\nDISTANCE_SUM")
    for i in range (len_DISTANCE_SUM):
        print(i,"              ",DISTANCE_SUM[i])
        sommets += DISTANCE_SUM[i]
        
    if sommets == 1:
        diametre = 0
    else:
        diametre = len_DISTANCE_SUM-1   
    print("\nDistance parcourue : ", diametre)
    print("Nombre de sommets traversés : ", sommets)
    
    r.write("DISTANCE_SUM\n")
    for j in range (len_DISTANCE_SUM):
        r.write(str(j)+" "+str(DISTANCE_SUM[j])+"\n")
    r.write("\n\nDistance parcourue : "+str(diametre)+"\n")
    r.write("Nombre de sommets traversés : "+str(sommets))
    


if __name__ == '__main__':
    #BFS partir du sommet 0
    r = open("outputs/BFS 0.txt", "w")
    BFS(0)
    Results()
    r.close()
    print("\nTerminé")