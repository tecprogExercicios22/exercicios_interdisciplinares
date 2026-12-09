class CalcDados():
    """Armazena os operandos e a operação atual da calculadora (memória)"""
    def __init__(self):
        self.op1 = 0.0
        self.op2 = 0.0
        self.operacao = ""
        self.controle = None

    def setControle(self, controle):
        self.controle = controle

    def setOperando(self, i: int, valor: float):
        if i == 1:
            self.op1 = float(valor)
        elif i == 2:
            self.op2 = float(valor)
        else:
            raise ValueError("Índice de operando deve ser 1 ou 2.")

    def getOperando(self, i: int) -> float:
        if i == 1:
            return self.op1
        elif i == 2:
            return self.op2
        raise ValueError("Índice de operando deve ser 1 ou 2.")

    def setOperacao(self, op: str):
        self.operacao = op

    def getOperacao(self) -> str:
        return self.operacao
