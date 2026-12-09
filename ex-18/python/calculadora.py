import tkinter as tk

class CalculadoraLayout():
    """Interface gráfica com o layout de uma calculadora (topo, centro 4x3, direita e base)"""
    def __init__(self):
        self.janela = tk.Tk()
        self.janela.title("Calculadora")
        self.janela.resizable(False, False)

        self.expressao = ""

        # Topo: caixa de texto com o número
        self.frame_topo = tk.Frame(self.janela, padx=8, pady=8)
        self.frame_topo.pack(fill=tk.X)

        self.visor = tk.Entry(
            self.frame_topo,
            font=("Arial", 16),
            justify="right"
        )
        self.visor.pack(fill=tk.X)

        # Meio: centro (grid 4x3) + direita (+ e -)
        self.frame_meio = tk.Frame(self.janela, padx=8)
        self.frame_meio.pack(fill=tk.BOTH, expand=True)

        self.frame_centro = tk.Frame(self.frame_meio)
        self.frame_centro.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        botoes_centro = [
            ["7", "8", "9"],
            ["4", "5", "6"],
            ["1", "2", "3"],
            ["0", ".", "="]
        ]

        for linha, itens in enumerate(botoes_centro):
            for coluna, texto in enumerate(itens):
                botao = tk.Button(
                    self.frame_centro,
                    text=texto,
                    font=("Arial", 14),
                    width=5,
                    height=2,
                    command=lambda t=texto: self.pressionarBotao(t)
                )
                botao.grid(row=linha, column=coluna, padx=2, pady=2, sticky="nsew")

        # Direita: botões + e -
        self.frame_direita = tk.Frame(self.frame_meio, padx=4)
        self.frame_direita.pack(side=tk.RIGHT, fill=tk.Y)

        for texto in ["+", "-"]:
            botao = tk.Button(
                self.frame_direita,
                text=texto,
                font=("Arial", 14),
                width=5,
                command=lambda t=texto: self.pressionarBotao(t)
            )
            botao.pack(fill=tk.BOTH, expand=True, pady=2)

        # Base: botões * e /
        self.frame_baixo = tk.Frame(self.janela, padx=8, pady=8)
        self.frame_baixo.pack(fill=tk.X)

        for texto in ["*", "/"]:
            botao = tk.Button(
                self.frame_baixo,
                text=texto,
                font=("Arial", 14),
                height=2,
                command=lambda t=texto: self.pressionarBotao(t)
            )
            botao.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=2)

    def pressionarBotao(self, simbolo: str):
        """Atualiza o visor conforme o botão pressionado e calcula ao pressionar '='"""
        if simbolo == "=":
            try:
                resultado = str(eval(self.visor.get()))
                self.atualizarVisor(resultado)
            except Exception:
                self.atualizarVisor("Erro")
        else:
            atual = self.visor.get()
            if atual == "Erro":
                atual = ""
            self.atualizarVisor(atual + simbolo)

    def atualizarVisor(self, texto: str):
        """Substitui o texto exibido no visor"""
        self.visor.delete(0, tk.END)
        self.visor.insert(0, texto)

    def iniciar(self):
        """Inicia o loop principal da janela"""
        self.janela.mainloop()
