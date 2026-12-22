import composite from composites

class Succursale:
    def __init__(self, nom: str):
        self._nom = nom


    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏬 Succursale : {self._nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for e in self._employes:
            e.afficher(indent + 1)