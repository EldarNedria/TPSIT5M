from veicolo import Veicolo

class Moto(Veicolo):
    def __init__(self, marca, modello, tipologia):
        super().__init__(marca, modello)
        self.tipologia = tipologia

    def descrivi(self):
        info_base = super().descrivi()
        return f"Moto -> {info_base}, Tipo: {self.tipologia}"