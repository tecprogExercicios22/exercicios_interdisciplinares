from limite import CalculadorLimite

class Principal():
    """Classe principal para simular e exibir a análise de limites laterais"""
    EXEMPLOS = {
        1: ("sin(x) / x", 0.0),
        2: ("(x**2 - 1) / (x - 1)", 1.0),
        3: ("1 / x", 0.0),
        4: ("abs(x) / x", 0.0)
    }

    def __init__(self):
        self.calculador = None

    def exibirTabela(self, titulo: str, historico):
        print(f"\n{titulo}:")
        print(f"{'x':>16} | {'f(x)':>18}")
        print("-" * 37)
        for x, y in historico:
            print(f"{x:16.8f} | {y:18.8f}")

    def executar(self):
        print("Escolha uma função para calcular o limite:")
        for k, (expr, pt) in self.EXEMPLOS.items():
            print(f"{k} - f(x) = {expr}  (x -> {pt})")
        print("5 - Digitar função personalizada")

        try:
            opcao = int(input("Opção: "))
            if opcao in self.EXEMPLOS:
                expressao, ponto = self.EXEMPLOS[opcao]
            elif opcao == 5:
                expressao = input("Digite f(x) em sintaxe Python (ex: (x**2 - 4)/(x - 2)): ").strip()
                ponto = float(input("Digite o valor de tendência de x: "))
            else:
                print("Opção inválida.")
                return
        except ValueError:
            print("Valor inválido inserido.")
            return

        self.calculador = CalculadorLimite(expressao, ponto)
        res = self.calculador.calcularLimite()

        lim_esq, status_esq, hist_esq = res["esquerda"]
        lim_dir, status_dir, hist_dir = res["direita"]

        self.exibirTabela(f"Aproximação pela esquerda (x -> {ponto}-)", hist_esq)
        self.exibirTabela(f"Aproximação pela direita (x -> {ponto}+)", hist_dir)

        print("\n=== Análise ===")
        print(f"Limite à esquerda: {f'{lim_esq:.6f}' if lim_esq is not None else status_esq}")
        print(f"Limite à direita:  {f'{lim_dir:.6f}' if lim_dir is not None else status_dir}")

        if res["existe"]:
            print(f"Conclusão: lim(x -> {ponto}) [{expressao}] = {res['valor']:.6f}")
        else:
            print(f"Conclusão: O limite de [{expressao}] quando x -> {ponto} não existe (ou diverge).")
