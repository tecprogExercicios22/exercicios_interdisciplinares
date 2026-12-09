class Universidade():
    """Representa uma universidade com agregação de até 50 departamentos"""
    MAX_DEPARTAMENTOS = 50

    def __init__(self, nome: str):
        self.nome = nome
        self.departamentos = []

    def informaNome(self) -> str:
        return self.nome

    def adicionarDepartamento(self, departamento) -> bool:
        """Filia um departamento à universidade (agregação), respeitando o limite de 50"""
        if len(self.departamentos) >= self.MAX_DEPARTAMENTOS:
            print(f"Limite máximo de {self.MAX_DEPARTAMENTOS} departamentos atingido em {self.nome}.")
            return False
        if departamento not in self.departamentos:
            self.departamentos.append(departamento)
            departamento.setUniversidade(self)
        return True

    def getDepartamentos(self):
        return self.departamentos

    def listarDepartamentos(self):
        print(f"Departamentos de {self.nome}:")
        if not self.departamentos:
            print("\t(Nenhum departamento filiado)")
        else:
            for depto in self.departamentos:
                print(f"\t- {depto.informaNome()}")
