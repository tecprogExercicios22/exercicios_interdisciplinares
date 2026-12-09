from departamento import Departamento
from universidade import Universidade
from pessoa import Pessoa

class Principal():
    """Classe principal para demonstrar agregação Universidade-Departamento e associação com Pessoa"""
    def __init__(self):
        self.princeton = Universidade("Princeton")
        self.cambridge = Universidade("Cambridge")

        self.depto_fisica_p = Departamento("Física")
        self.depto_matematica_p = Departamento("Matemática")
        self.depto_astronomia_p = Departamento("Astronomia")

        self.depto_matematica_c = Departamento("Matemática")
        self.depto_fisica_c = Departamento("Física Teórica")
        self.depto_quimica_c = Departamento("Química")

        self.einstein = Pessoa("Albert Einstein", 14, 3, 1879)
        self.newton = Pessoa("Isaac Newton", 4, 1, 1643)

    def executar(self):
        self.princeton.adicionarDepartamento(self.depto_fisica_p)
        self.princeton.adicionarDepartamento(self.depto_matematica_p)
        self.princeton.adicionarDepartamento(self.depto_astronomia_p)

        self.cambridge.adicionarDepartamento(self.depto_matematica_c)
        self.cambridge.adicionarDepartamento(self.depto_fisica_c)
        self.cambridge.adicionarDepartamento(self.depto_quimica_c)

        self.einstein.setDepartamento(self.depto_fisica_p)
        self.newton.setDepartamento(self.depto_matematica_c)

        self.princeton.listarDepartamentos()
        self.cambridge.listarDepartamentos()
        print()
        print(self.einstein.informaTrabalho())
        print(self.newton.informaTrabalho())
