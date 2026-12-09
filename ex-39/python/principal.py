from gravitacao import SimuladorGravitacional

class Principal():
    """Classe principal para executar a simulação gravitacional"""
    def __init__(self):
        self.simulador = SimuladorGravitacional()

    def executar(self):
        self.simulador.iniciar()
