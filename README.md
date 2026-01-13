# Parcours de graphes avec BFS

## Description
Ce projet porte sur le **parcours de graphes** afin de produire des **statistiques personnalisées** (réalisées soi-même).

### Sources des graphes
- **Pretty Good Privacy** : http://konect.cc/networks/arenas-pgp/
- **Slashdot** : http://konect.cc/networks/slashdot-threads

## Scripts Python

- `BFS.py` :
  BFS (Algorithme de parcours en largeur).
  Le parcours du graphe Pretty prend 5 minutes.

- `calculer_pourcentage_degrés.py` :
  On calcule le pourcentage de sommet qu'il y a pour chaque degré, et on le met dans le fichier 'Pourcentage_degrés.txt'

- `mettre_dans_un_fichier_texte_sommets_et_degrés_correspondants.py` :
  On met les valeurs des degrés avec les sommet associés, dans le fichier 'Degrés.txt'

- `regrouper_sommets.py` :
  On regroupe les sommets voisins ayant une valeur supérieure, sur la même ligne, pour chaque sommet.
  La sortie est dans le fichier 'sommets-et-ses-voisins.txt'


## Dossier `data`

- `data-filtre-moins1.txt` : Données d'origines.
- `sommets-et-ses-voisins.txt` : Données avec les sommets des voisins ayant une valeur supérieure regroupés, sur la même ligne, pour chaque sommet.


## Dossier `outputs`

- `BFS 0.txt` : 
  Parcours du graphe en partant du sommet 0.
  On y indique la distance par rapport au sommet de départ, et le nombre de sommets présents à cette distance.
- `Degrés.txt` : Degré de chaque sommet.
- `Pourcentage_degrés.txt` : Pourcentage de sommets qui ont tel degré.
- `Valeurs_degrés.txt` : Valeurs des degrés obtenus après un premier parcours de graphe.


