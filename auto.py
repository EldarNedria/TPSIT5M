from veicolo import Veicolo

class Auto(Veicolo):
    def __init__(self, marca, modello, porte):
        # Richiama il costruttore della classe genitore (Veicolo)
        super().__init__(marca, modello)
        self.porte = porte

    def descrivi(self):
        # Estende il metodo della classe genitore
        info_base = super().descrivi()
        return f"Auto -> {info_base}, Porte: {self.porte}"