class Pilha():
    """Implementação simples de uma estrutura de pilha (LIFO)"""
    def __init__(self):
        self.itens = []

    def empilhar(self, item):
        self.itens.append(item)

    def desempilhar(self):
        if self.estaVazia():
            raise IndexError("Pilha vazia.")
        return self.itens.pop()

    def topo(self):
        if self.estaVazia():
            return None
        return self.itens[-1]

    def estaVazia(self) -> bool:
        return len(self.itens) == 0

    def tamanho(self) -> int:
        return len(self.itens)


class AvaliadorExpressao():
    """Converte expressões infixas para posfixas e as avalia utilizando pilhas"""
    PRECEDENCIA = {
        "+": 1,
        "-": 1,
        "*": 2,
        "/": 2,
        "^": 3
    }

    def __init__(self):
        self.infixa = ""
        self.posfixa = ""
        self.resultado = 0.0

    def setInfixa(self, expressao: str):
        self.infixa = expressao.strip()

    def ehOperador(self, token: str) -> bool:
        return token in self.PRECEDENCIA

    def converterParaPosfixa(self) -> str:
        """Converte a expressão infixa para posfixa usando uma pilha de operadores"""
        pilha_operadores = Pilha()
        saida = []
        tokens = self.infixa.split()

        for token in tokens:
            if token == "(":
                pilha_operadores.empilhar(token)
            elif token == ")":
                while not pilha_operadores.estaVazia() and pilha_operadores.topo() != "(":
                    saida.append(pilha_operadores.desempilhar())
                if pilha_operadores.estaVazia():
                    raise ValueError("Parênteses desbalanceados na expressão.")
                pilha_operadores.desempilhar()
            elif self.ehOperador(token):
                while (
                    not pilha_operadores.estaVazia()
                    and self.ehOperador(pilha_operadores.topo())
                    and (
                        (token != "^" and self.PRECEDENCIA[pilha_operadores.topo()] >= self.PRECEDENCIA[token])
                        or (token == "^" and self.PRECEDENCIA[pilha_operadores.topo()] > self.PRECEDENCIA[token])
                    )
                ):
                    saida.append(pilha_operadores.desempilhar())
                pilha_operadores.empilhar(token)
            else:
                # Valida se é um número válido
                float(token)
                saida.append(token)

        while not pilha_operadores.estaVazia():
            topo = pilha_operadores.desempilhar()
            if topo == "(":
                raise ValueError("Parênteses desbalanceados na expressão.")
            saida.append(topo)

        self.posfixa = " ".join(saida)
        return self.posfixa

    def avaliarPosfixa(self) -> float:
        """Avalia a expressão posfixa usando uma pilha de operandos"""
        pilha_operandos = Pilha()
        tokens = self.posfixa.split()

        for token in tokens:
            if self.ehOperador(token):
                if pilha_operandos.tamanho() < 2:
                    raise ValueError("Expressão inválida: operandos insuficientes.")
                op2 = pilha_operandos.desempilhar()
                op1 = pilha_operandos.desempilhar()

                if token == "+":
                    res = op1 + op2
                elif token == "-":
                    res = op1 - op2
                elif token == "*":
                    res = op1 * op2
                elif token == "/":
                    if op2 == 0:
                        raise ZeroDivisionError("Divisão por zero na expressão.")
                    res = op1 / op2
                elif token == "^":
                    res = op1 ** op2

                pilha_operandos.empilhar(res)
            else:
                pilha_operandos.empilhar(float(token))

        if pilha_operandos.tamanho() != 1:
            raise ValueError("Expressão inválida.")

        self.resultado = pilha_operandos.desempilhar()
        return self.resultado
