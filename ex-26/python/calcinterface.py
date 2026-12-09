class CalcInterface():
    """Coleta entradas e exibe resultados da calculadora ao usuário"""
    def __init__(self):
        self.controle = None

    def setControle(self, controle):
        self.controle = controle

    def recebeOperando(self, i: int) -> float:
        while True:
            try:
                return float(input(f"Digite o operando {i}: "))
            except ValueError:
                print("Valor inválido inserido.")

    def recebeOperacao(self) -> str:
        while True:
            op = input("Digite a operação (+, -, *, / ou 's' para sair): ").strip().lower()
            if op in ("+", "-", "*", "/", "s"):
                return op
            print("Operação inválida. Use +, -, *, / ou 's'.")

    def mostraResultado(self, res: float):
        print(f"Resultado: {res}")
