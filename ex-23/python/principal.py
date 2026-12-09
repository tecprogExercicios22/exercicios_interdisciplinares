from datetime import date
from pessoa import Pessoa
from universidade import Universidade

class Principal():
    """Classe principal para associar Pessoa e Universidade"""
    def __init__(self):
        self.princeton = Universidade("Princeton (Nova Jersey - Estados Unidos da América)")
        self.cambridge = Universidade("Cambridge (Inglaterra)")

        self.einstein = Pessoa("Albert Einstein", 14, 3, 1879)
        self.newton = Pessoa("Isaac Newton", 4, 1, 1643)

    def executar(self):
        self.einstein.setUniversidade(self.princeton)
        self.newton.setUniversidade(self.cambridge)

        hoje = date.today()
        self.einstein.calculaIdade(hoje.day, hoje.month, hoje.year)
        self.newton.calculaIdade(hoje.day, hoje.month, hoje.year)

        print(f"{self.einstein.informaUniversidade()} (Teria {self.einstein.informaIdade()} anos)")
        print(f"{self.newton.informaUniversidade()} (Teria {self.newton.informaIdade()} anos)")
