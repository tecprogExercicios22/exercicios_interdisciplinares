from funcoes import PlotadorFuncoes

class Principal():
    """Classe principal para executar o plotador de funções"""
    def __init__(self):
        self.plotador = PlotadorFuncoes()

    def executar(self):
        self.plotador.iniciar()
