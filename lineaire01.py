import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

##Fixez une graine aléatoire pour la reproductibilité (seed = 42)
np.random.seed(42)
#générer 100 point aléatoires suivant une loi normale
x = np.random.normal(0, 1, 100)
#Générer le bruit uniformément distribué entre -0.5 et 0.5
bruit = np.random.uniform(0.1, 0.5, 100)
#y = 2x +4 + bruit
y = 2 * x + 4 + bruit

#transormer les données en dataframe 
Data_set = pd.DataFrame({"X": x, "Y": y})
#Afficher les 5 premières lignes du dataframe
# print(Data_set.head())
# #sauvegarder le dataframe dans un fichier csv
# Data_set.to_csv("data_lineaire01.csv", index=False)

#Tracer les données 
plt.scatter(Data_set["X"], Data_set["Y"], color='blue', label='Données')
plt.title("Données linéaires avec bruit")
plt.xlabel("X")
plt.ylabel("Y")
plt.legend()
plt.grid()
plt.show()

#calculer la corrélation entre X et Y
correlation = Data_set.corr()
print("Matrice de corrélation :\n", correlation)
#Afficher la corrélation entre X et Y
print("Corrélation entre X et Y :", correlation.loc["X", "Y"])
#Afficher la covariance entre X et Y
covariance = Data_set.cov()
print("Covariance entre X et Y :", covariance.loc["X", "Y"])
# calculer la moyenne et l'écart type de X et Y
mean_x = Data_set["X"].mean()
std_x = Data_set["X"].std()
#afficher la moyenne et l'écart type de X
print("Moyenne de X :", mean_x)
print("Ecart type de X :", std_x)
mean_y = Data_set["Y"].mean()
std_y = Data_set["Y"].std()
#afficher la moyenne et l'écart type de Y
print("Moyenne de Y :", mean_y)
print("Ecart type de Y :", std_y)
#Afficher les statistiques descriptives du dataframe
print("Statistiques descriptives :\n", Data_set.describe())
#Afficher les valeurs minimales et maximales de X et Y
print("Valeur minimale de X :", Data_set["X"].min())
print("Valeur maximale de X :", Data_set["X"].max())
print("Valeur minimale de Y :", Data_set["Y"].min())
print("Valeur maximale de Y :", Data_set["Y"].max())
