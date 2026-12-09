from calccontrole import CalcControle
from calcdados import CalcDados
from calcinterface import CalcInterface

class Principal():
    """Classe principal responsável por instanciar e associar controle, dados e interface"""
    def __init__(self):
        self.controle = CalcControle()
        self.dados = CalcDados()
        self.interface = CalcInterface()

        self.controle.setDados(self.dados)
        self.controle.setInterface(self.interface)
        self.dados.setControle(self.controle)
        self.interface.setControle(self.controle)

    def executar(self):
        self.controle.executar()
