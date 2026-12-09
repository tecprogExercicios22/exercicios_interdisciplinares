class Pessoa():
    """Representa uma pessoa associada opcionalmente a uma Universidade"""
    def __init__(self, nome: str, dia: int, mes: int, ano: int):
        self.nome = nome
        self.dia_nasc = dia
        self.mes_nasc = mes
        self.ano_nasc = ano
        self.idade = 0
        self.universidade = None

    def setUniversidade(self, universidade):
        """Associa a pessoa a um objeto Universidade"""
        self.universidade = universidade

    def calculaIdade(self, dia_atual: int, mes_atual: int, ano_atual: int):
        self.idade = ano_atual - self.ano_nasc
        if (mes_atual < self.mes_nasc) or (mes_atual == self.mes_nasc and dia_atual < self.dia_nasc):
            self.idade -= 1

    def informaIdade(self) -> int:
        return self.idade

    def informaNome(self) -> str:
        return self.nome

    def informaUniversidade(self) -> str:
        """Retorna o nome da pessoa e em qual universidade trabalha"""
        if self.universidade is not None:
            return f"{self.nome} trabalhou em {self.universidade.informaNome()}."
        return f"{self.nome} não está associado(a) a nenhuma universidade."
