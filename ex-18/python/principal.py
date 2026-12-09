from calculadora import CalculadoraLayout

class Principal():
    """Classe principal para executar o programa"""
    def __init__(self):
        self.calculadora = CalculadoraLayout()

    def executar(self):
        self.calculadora.iniciar()
