import composant_ventes from composite 


class Composite(ComposantVentes):
    def __init__(self):
        super().__init__(nom)
        self._enfants = []

    
    @property
    def nom(self) -> str:
        return self._nom

    def ajouter_succursale(self, enfant) -> None:
        self.enfants.append(enfant)
    
    def ventes_totales(self) -> float:
        total = 0.0
        for e in self._enfants:
            total += e.ventes_totales()
        return total
    
    def nombre_transactions(self) -> int:
        count = 0
        for e in self._enfants:
            count += e.nombre_transactions()
        return count

    @abstractmethod
    def afficher(self) -> None: #abstraite
        pass

        