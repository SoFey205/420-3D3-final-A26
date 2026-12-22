import composite from composites

class Compagnie:
    def __init__(self, nom: str):
        self._nom = nom
        #self._regions = []
        


    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 Compagnie : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for r in self._regions:
            r.afficher(indent + 1)
