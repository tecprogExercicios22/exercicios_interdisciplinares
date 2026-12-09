from queda_livre import QuedaLivre

class Principal():
    """Classe principal para comparar o cálculo analítico e o método de Euler na queda livre"""
    def __init__(self):
        self.simulacao = None

    def lerFloatPadrao(self, mensagem: str, padrao: float) -> float:
        entrada = input(f"{mensagem} [padrão {padrao}]: ").strip()
        return padrao if entrada == "" else float(entrada)

    def executar(self):
        try:
            m = self.lerFloatPadrao("Massa m (kg)", 70.0)
            b = self.lerFloatPadrao("Coeficiente de arrasto b (kg/m)", 0.251)
            n = self.lerFloatPadrao("Expoente n", 1.0)
            t_final = self.lerFloatPadrao("Tempo final (s)", 10.0)
            delta_t = self.lerFloatPadrao("Incremento delta_t para Euler (s)", 0.1)
        except ValueError:
            print("Valor inválido inserido.")
            return

        if m <= 0 or b <= 0 or t_final <= 0 or delta_t <= 0:
            print("Todos os parâmetros devem ser positivos.")
            return

        self.simulacao = QuedaLivre(m, b, n)
        historico = self.simulacao.simularEuler(t_final, delta_t)

        print(f"\nVelocidade terminal estimada (vt): {self.simulacao.velocidadeTerminal():.4f} m/s")
        print(f"\n=== Evolução temporal (delta_t = {delta_t}s) ===")
        print(f"{'t (s)':>8} | {'y Analítico (m)':>16} | {'y Euler (m)':>14} | {'Erro Abs (m)':>14}")
        print("-" * 61)

        passo_exibicao = max(1, int(round(1.0 / delta_t)))
        for idx, (t, _, y_euler) in enumerate(historico):
            if idx % passo_exibicao == 0 or idx == len(historico) - 1:
                y_analitico = self.simulacao.posicaoAnalitica(t)
                erro = abs(y_euler - y_analitico)
                print(f"{t:8.2f} | {y_analitico:16.4f} | {y_euler:14.4f} | {erro:14.6f}")

        print(f"\n=== Convergência do Método de Euler em t = {t_final}s ===")
        y_ref = self.simulacao.posicaoAnalitica(t_final)
        print(f"Posição analítica em t = {t_final}s: {y_ref:.6f} m")
        for dt in (1.0, 0.5, 0.1, 0.01, 0.001):
            y_final = self.simulacao.simularEuler(t_final, dt)[-1][2]
            erro_rel = (abs(y_final - y_ref) / y_ref) * 100 if y_ref != 0 else 0.0
            print(f"\tdelta_t = {dt:<6} -> y = {y_final:10.6f} m | Erro relativo: {erro_rel:.6f}%")
