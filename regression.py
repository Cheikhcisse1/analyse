""" Étape 2.3 : Méthode de prédiction
    Consigne : Créez une méthode predire(X) qui calcule les prédictions.
    Spécifications :
    Paramètre d'entrée : X (un tableau numpy de valeurs)
    Doit retourner : les prédictions ŷ calculées selon l'équation de la droite
    Formule à implémenter : ŷ = w × x + b
    Important :
    Si X est un tableau, la méthode doit retourner un tableau de prédictions
    Utilisez les opérations vectorielles de NumPy (pas de boucles for)
    Test manuel :
    Si w = 2, b = 1, et X = [1, 2, 3]
    Calculez à la main ce que devrait retourner votre méthode
    Vérifiez ensuite avec votre code
"""
class RegressionLinear:
    # instanciation de la classe regression linéaire
    def __init_(self,learning_rate,n_iterations):
        self.learning_rate = learning_rate
        self.n_iterations = n_iterations
        self.w = None
        self.b = None
        self.historique_cout = []
        
    #initialisation des paramètres w et b
    def init_params(self):
        self.w = 0
        self.b = 0
        self.historique_cout = []
        
    def predire(self, X):
        # Calculer les prédictions ŷ selon l'équation de la droite ŷ = w × x + b
        return self.w * X + self.b