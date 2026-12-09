from datetime import date
from pessoa import Pessoa

class Principal():
    """Classe principal para instanciar e exibir as idades de Einstein e Newton"""
    def __init__(self):
        self.einstein = Pessoa("Albert Einstein")
        self.newton = Pessoa("Isaac Newton")

    def executar(self):
        self.einstein.ajustaDataDeNascimento(14, 3, 1879)
        self.newton.ajustaDataDeNascimento(4, 1, 1643)

        hoje = date.today()
        self.einstein.calculaIdade(hoje.day, hoje.month, hoje.year)
        self.newton.calculaIdade(hoje.day, hoje.month, hoje.year)

        print(f"{self.einstein.informaNome()} teria {self.einstein.informaIdade()} anos hoje.")
        print(f"{self.newton.informaNome()} teria {self.newton.informaIdade()} anos hoje.")
