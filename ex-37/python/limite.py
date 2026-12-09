import math

class CalculadorLimite():
    """Calcula numericamente limites laterais (esquerda e direita) analisando a variação dos valores"""
    FUNCOES_SEGURAS = {
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp,
        "log": math.log,
        "sqrt": math.sqrt,
        "abs": abs,
        "pi": math.pi,
        "e": math.e
    }

    def __init__(self, expressao: str, ponto: float, tolerancia: float = 1e-4):
        self.expressao = expressao
        self.ponto = float(ponto)
        self.tolerancia = tolerancia

    def avaliar(self, x: float) -> float:
        contexto = dict(self.FUNCOES_SEGURAS)
        contexto["x"] = x
        return float(eval(self.expressao, {"__builtins__": {}}, contexto))

    def aproximarLado(self, sinal: int):
        """Aproxima x do ponto pelo lado esquerdo (sinal=-1) ou direito (sinal=+1)"""
        passos = [10 ** (-k) for k in range(1, 9)]
        historico = []

        for h in passos:
            x = self.ponto + sinal * h
            try:
                y = self.avaliar(x)
                if math.isfinite(y):
                    historico.append((x, y))
            except (ZeroDivisionError, ValueError, OverflowError):
                continue

        if len(historico) < 3:
            return None, "indefinido", historico

        ultimos = [y for _, y in historico[-3:]]
        variacao = abs(ultimos[-1] - ultimos[-2])
        variacao_ant = abs(ultimos[-2] - ultimos[-3])

        # Verifica divergência para +/- infinito
        if abs(ultimos[-1]) > 1e6 and abs(ultimos[-1]) > abs(ultimos[-2]) * 2:
            estado = "+infinito" if ultimos[-1] > 0 else "-infinito"
            return None, estado, historico

        if variacao < self.tolerancia and variacao <= variacao_ant + 1e-12:
            return ultimos[-1], "convergente", historico

        return None, "nao_convergente", historico

    def calcularLimite(self):
        """Calcula os limites laterais e conclui sobre a existência e valor do limite"""
        lim_esq, status_esq, hist_esq = self.aproximarLado(-1)
        lim_dir, status_dir, hist_dir = self.aproximarLado(1)

        existe = (
            status_esq == "convergente"
            and status_dir == "convergente"
            and abs(lim_esq - lim_dir) < self.tolerancia * 10
        )
        valor_limite = (lim_esq + lim_dir) / 2 if existe else None

        return {
            "esquerda": (lim_esq, status_esq, hist_esq),
            "direita": (lim_dir, status_dir, hist_dir),
            "existe": existe,
            "valor": valor_limite
        }
