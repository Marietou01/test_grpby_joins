# Exercice sur données synthétiques :
import pandas as pd


vols = pd.DataFrame({
    "vol_id":      [1,2,3,4,5,6],
    "aeroport_dep":["CDG","LYS","CDG","NCE","MRS","CDG"],
    "aeroport_arr":["LYS","CDG","NCE","CDG","CDG","MRS"],
    "passagers":   [180, 95, 220, 140, 75, 310],
    "retard_min":  [0, 15, 45, 0, 120, 5],
})
aeroports = pd.DataFrame({
    "code":  ["CDG","LYS","NCE","MRS"],
    "nom":   ["Paris-CDG","Lyon-St Exupéry","Nice-Côte d'Azur","Marseille-Provence"],
    "region":["Île-de-France","Auvergne-RA","PACA","PACA"],
})

"""
############# Dans le même fichier : répondez aux questions ci dessous  
"""
# 1 joindre deux fois la table aeroports (départ et arrivée
# Jointure pour ajouter les infos de l'aéroport de départ
vols_dep = vols.merge(
    aeroports,                       # Table à joindre
    left_on="aeroport_dep",          # Clé dans la table vols
    right_on="code",                 # Clé dans la table aeroports
    how="left",                      # LEFT JOIN pour garder tous les vols
    suffixes=("", "_dep")            # Suffixe pour éviter les collisions
).drop(columns=["code"])             # On supprime la colonne code dupliquée

# Jointure pour ajouter les infos de l'aéroport d'arrivée
vols_full = vols_dep.merge(
    aeroports,                       # Deuxième jointure
    left_on="aeroport_arr",          # Clé d'arrivée
    right_on="code",                 # Clé dans aeroports
    how="left",                      # LEFT JOIN
    suffixes=("", "_arr")            # Suffixe pour les colonnes d'arrivée
).drop(columns=["code"])             # On supprime la colonne code dupliquée

# 2 calculer le retard moyen par région de départ
retard_par_region = vols_full.groupby("region")["retard_min"].mean()
print(retard_par_region)             # Affichage du retard moyen par région

# 3 Trouver les aéroports avec le plus de vols (départ + arrivée cumulés)

# Comptage des départs
dep_counts = vols["aeroport_dep"].value_counts()

# Comptage des arrivées
arr_counts = vols["aeroport_arr"].value_counts()

# Somme des deux (en remplaçant les valeurs manquantes par 0)
total_vols = (dep_counts + arr_counts).fillna(0).sort_values(ascending=False)
print(total_vols)                    # Affichage du classement des aéroports

# 4 identifier la route (dep→arr) la plus fréquente

# Création d'une colonne route
vols["route"] = vols["aeroport_dep"] + "→" + vols["aeroport_arr"]

# Route la plus fréquente
route_freq = vols["route"].value_counts().idxmax()
print("Route la plus fréquente :", route_freq)

# 5 Transformer les quatres questions ci-dessus en code OOP
class AnalyseVols:
    # Constructeur : stocke les tables et prépare la table jointe
    def __init__(self, vols, aeroports):
        self.vols = vols
        self.aeroports = aeroports
        self.data = self._join_tables()   # Appel automatique à la jointure

    # Méthode privée : jointure double (départ + arrivée)
    def _join_tables(self):
        df = self.vols.merge(
            self.aeroports,
            left_on="aeroport_dep",
            right_on="code",
            how="left",
            suffixes=("", "_dep")
        ).drop(columns=["code"])

        df = df.merge(
            self.aeroports,
            left_on="aeroport_arr",
            right_on="code",
            how="left",
            suffixes=("", "_arr")
        ).drop(columns=["code"])

        return df

    # Retard moyen par région
    def retard_moyen_par_region(self):
        return self.data.groupby("region")["retard_min"].mean()

    # Aéroport avec le plus de vols cumulés
    def aeroport_plus_de_vols(self):
        dep = self.vols["aeroport_dep"].value_counts()
        arr = self.vols["aeroport_arr"].value_counts()
        return (dep + arr).fillna(0).sort_values(ascending=False)

    # Route la plus fréquente
    def route_la_plus_frequente(self):
        self.vols["route"] = self.vols["aeroport_dep"] + "→" + self.vols["aeroport_arr"]
        return self.vols["route"].value_counts().idxmax()


# Instanciation de la classe
analyse = AnalyseVols(vols, aeroports)

# Appels des méthodes
print(analyse.retard_moyen_par_region())
print(analyse.aeroport_plus_de_vols())
print(analyse.route_la_plus_frequente())



"""
################ à rendre, le mardi 12/05/2026

################ N.B : COMMENTEZ chaque ligne de code

################# versioning :
Pour pousser le fichier test_grpby_joins.py, veuillez respecter :
git pull
git add .
git commit -m "NOM_Prénom_test_grpby_joins.py" 
git push 


########### mail prof : nourine.berrekia@gmail.com
"""