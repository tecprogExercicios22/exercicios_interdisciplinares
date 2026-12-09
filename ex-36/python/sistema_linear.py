class SistemaLinear():
    """Lê e resolve sistemas lineares de até 10 incógnitas via determinante e Regra de Cramer / Gauss"""
    MAX_INCOGNITAS = 10

    def __init__(self):
        self.matriz_a = []
        self.vetor_b = []
        self.n = 0

    def carregarArquivo(self, caminho: str):
        """Lê os coeficientes e termos independentes de um arquivo de texto"""
        self.matriz_a = []
        self.vetor_b = []

        with open(caminho, "r", encoding="utf-8") as arquivo:
            linhas = [linha.strip() for linha in arquivo if linha.strip()]

        if not linhas:
            raise ValueError("Arquivo vazio.")

        n = len(linhas)
        if n > self.MAX_INCOGNITAS:
            raise ValueError(f"O sistema possui {n} equações, acima do limite de {self.MAX_INCOGNITAS} incógnitas.")

        for idx, linha in enumerate(linhas, start=1):
            valores = [float(v) for v in linha.split()]
            if len(valores) != n + 1:
                raise ValueError(
                    f"Linha {idx} deve conter {n + 1} valores ({n} coeficientes + 1 termo independente)."
                )
            self.matriz_a.append(valores[:-1])
            self.vetor_b.append(valores[-1])

        self.n = n

    def calcularDeterminante(self, matriz) -> float:
        """Calcula o determinante de uma matriz quadrada por eliminação de Gauss com pivoteamento parcial"""
        n = len(matriz)
        m = [linha[:] for linha in matriz]
        det = 1.0

        for col in range(n):
            pivo = max(range(col, n), key=lambda r: abs(m[r][col]))
            if abs(m[pivo][col]) < 1e-12:
                return 0.0
            if pivo != col:
                m[col], m[pivo] = m[pivo], m[col]
                det *= -1.0

            det *= m[col][col]
            for linha in range(col + 1, n):
                fator = m[linha][col] / m[col][col]
                for k in range(col, n):
                    m[linha][k] -= fator * m[col][k]

        return det

    def resolver(self):
        """Resolve o sistema linear utilizando o cálculo de determinantes (Regra de Cramer)"""
        det_principal = self.calcularDeterminante(self.matriz_a)
        if abs(det_principal) < 1e-12:
            raise ValueError(
                "Determinante nulo: o sistema não possui solução única (possível e indeterminado ou impossível)."
            )

        solucoes = []
        for col in range(self.n):
            matriz_col = [linha[:] for linha in self.matriz_a]
            for linha in range(self.n):
                matriz_col[linha][col] = self.vetor_b[linha]
            det_col = self.calcularDeterminante(matriz_col)
            solucoes.append(det_col / det_principal)

        return det_principal, solucoes
