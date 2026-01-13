if __name__ == '__main__':
    with open("data/data-filtre-moins1.txt","r") as f, open("data/sommets-et-ses-voisins.txt", "w") as sommets_et_ses_voisins:
        lines = f.readlines()
        f.close()
        neighbors = []
        
        
        #lines[cpt].split(' ')[0] = $1
        #lines[cpt].split(' ')[1] = $2
        etat = "sommet"
        cpt = 0
        nombre_de_lignes = len(lines)
        while cpt < nombre_de_lignes:
            if(etat=="sommet"):
                if(cpt==nombre_de_lignes-1 or lines[cpt+1].split(" ")[0] != lines[cpt].split(" ")[0]):
                    neighbors.append(lines[cpt].split(' ')[1])
                    etat = "sommet d'après"
                    continue 
                else:
                    neighbors.append(lines[cpt].split(' ')[1])
                    cpt+=1
                
            if(etat=="sommet d'après"):
                #On supprime les \n appartenant à chaque sommet
                for i in range (len(neighbors)):
                    neighbors[i]= neighbors[i].rstrip('\n')
                print(neighbors)
                sommets_et_ses_voisins.write(lines[cpt].split(" ")[0]+" "+" ".join(neighbors)+" "+'\n')
                neighbors = []
                etat = "sommet"
                cpt+=1   
    sommets_et_ses_voisins.close()  


"""
Validité des données dans le fichier sommets-et-ses-voisins.txt:

Les premières données du fichier sont justes et les dernières aussi.
Vu que sommets-et-ses-voisins.txt a été construit par récursion 
(incrémentation de cpt dans le fichier transformation.py)
 s'il y avait eu une erreur alors il y en aurait d'autres aussi jusqu'à la fin du fichier.
 Or les dernières données sont correctes.
 On peut donc affirmer que les données sont elles aussi correctes.
"""
 