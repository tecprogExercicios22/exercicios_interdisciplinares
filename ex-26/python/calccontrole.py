import sys

class CalcControle():
    """Controlador da calculadora responsável pelo fluxo e execução das operações"""
    def __init__(self):
        self.dados = None
        self.interface = None

    def setDados(self, dados):
        self.dados = dados

    def setInterface(self, interface):
        self.interface = interface

    def _opera(self, opn1: float, opn2: float, op: str) -> float:
        if op == "+":
            return opn1 + opn2
        elif op == "-":
            return opn1 - opn2
        elif op == "*":
            return opn1 * opn2
        elif op == "/":
            if opn2 == 0:
                raise ZeroDivisionError("Divisão por zero não é permitida.")
            return opn1 / opn2
        raise ValueError(f"Operação desconhecida: {op}")

    def executar(self):
        """Executa o ciclo contínuo da calculadora até a operação 's'"""
        primeiro = self.interface.recebeOperando(1)
        self.dados.setOperando(1, primeiro)

        while True:
            segundo = self.interface.recebeOperando(2)
            self.dados.setOperando(2, segundo)

            operacao = self.interface.recebeOperacao()
            self.dados.setOperacao(operacao)

            if self.dados.getOperacao() == "s":
                print("Encerrando calculadora...")
                sys.exit(0)

            try:
                resultado = self._opera(
                    self.dados.getOperando(1),
                    self.dados.getOperando(2),
                    self.dados.getOperacao()
                )
            except ZeroDivisionError as erro:
                print(erro)
                continue

            self.interface.mostraResultado(resultado)
            self.dados.setOperando(1, resultado)
