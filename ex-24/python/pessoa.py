class Pessoa():
    """Representa uma pessoa associada a um Departamento"""
    def __init__(self, nome: str, dia: int, mes: int, ano: int):
        self.nome = nome
        self.dia_nasc = dia
        self.mes_nasc = mes
        self.ano_nasc = ano
        self.idade = 0
        self.departamento = None

    def setDepartamento(self, departamento):
        self.departamento = departamento

    def getDepartamento(self):
        return self.departamento

    def calculaIdade(self, dia_atual: int, mes_atual: int, ano_atual: int):
        self.idade = ano_atual - self.ano_nasc
        if (mes_atual < self.mes_nasc) or (mes_atual == self.mes_nasc and dia_atual < self.dia_nasc):
            self.idade -= 1

    def informaIdade(self) -> int:
        return self.idade

    def informaNome(self) -> str:
        return self.nome

    def informaTrabalho(self) -> str:
        """Retorna o nome da pessoa, o departamento e a universidade correspondente"""
        if self.departamento is None:
            return f"{self.nome} não está associado(a) a nenhum departamento."
        univ = self.departamento.getUniversidade()
        nome_univ = univ.informaNome() if univ is not None else "Universidade não definida"
        return f"{self.nome} trabalhou no departamento de {self.departamento.informaNome()} em {nome_univ}."
