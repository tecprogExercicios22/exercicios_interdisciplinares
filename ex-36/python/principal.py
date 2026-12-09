import os
from sistema_linear import SistemaLinear

class Principal():
    """Classe principal para carregar o arquivo de equações e exibir a solução do sistema"""
    def __init__(self):
        self.sistema = SistemaLinear()

    def executar(self):
        padrao = os.path.join(os.path.dirname(__file__), "sistema.txt")
        caminho = input(f"Digite o caminho do arquivo [Enter para '{padrao}']: ").strip()
        if caminho == "":
            caminho = padrao

        try:
            self.sistema.carregarArquivo(caminho)
            det, solucoes = self.sistema.resolver()
        except (FileNotFoundError, ValueError) as erro:
            print(f"Erro: {erro}")
            return

        print(f"\nSistema de {self.sistema.n} incógnitas carregado com sucesso.")
        print(f"Determinante da matriz de coeficientes: {det:.4f}")
        print("Solução encontrada:")
        for i, valor in enumerate(solucoes, start=1):
            print(f"\tx{i} = {valor:.4f}")
