from abc import ABC, abstractmethod 

class ComposantVentes():
    def __init__(self, nom):
        self.nom = nom
        #AJOUTER LISTE ENAFNT QUI REMPLACE : self._succursales, self._regions
    
    @abstractmethod 
    def ajouter_employe(self) 
        pass

    @abstractmethod
    def ventes_totales(self) 
        pass

    @abstractmethod
    def nombre_transactions(self) 
        pass

    @abstractmethod
    def afficher(self) 
        pass
