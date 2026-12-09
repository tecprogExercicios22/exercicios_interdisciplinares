import tkinter as tk

class Desenhador():
    """Aplicação gráfica com barra de menu para desenhar círculo ou quadrado"""
    def __init__(self, largura=500, altura=400):
        self.largura = largura
        self.altura = altura

        self.janela = tk.Tk()
        self.janela.title("Desenhar Figuras")
        self.janela.resizable(False, False)

        self.barra_menu = tk.Menu(self.janela)
        self.menu_desenhar = tk.Menu(self.barra_menu, tearoff=0)
        self.menu_desenhar.add_command(label="Círculo", command=self.desenharCirculo)
        self.menu_desenhar.add_command(label="Quadrado", command=self.desenharQuadrado)
        self.menu_desenhar.add_separator()
        self.menu_desenhar.add_command(label="Limpar", command=self.limparTela)

        self.barra_menu.add_cascade(label="Desenhar", menu=self.menu_desenhar)
        self.janela.config(menu=self.barra_menu)

        self.painel = tk.Canvas(
            self.janela,
            width=self.largura,
            height=self.altura,
            bg="white"
        )
        self.painel.pack(fill=tk.BOTH, expand=True)

    def limparTela(self):
        """Remove todas as figuras desenhadas no painel"""
        self.painel.delete("all")

    def desenharCirculo(self):
        """Limpa o painel e desenha um círculo centralizado"""
        self.limparTela()
        cx = self.largura // 2
        cy = self.altura // 2
        raio = 100
        self.painel.create_oval(
            cx - raio,
            cy - raio,
            cx + raio,
            cy + raio,
            fill="#4a90e2",
            outline="#1f4e79",
            width=2,
            tags="circulo"
        )

    def desenharQuadrado(self):
        """Limpa o painel e desenha um quadrado centralizado"""
        self.limparTela()
        cx = self.largura // 2
        cy = self.altura // 2
        meio_lado = 100
        self.painel.create_rectangle(
            cx - meio_lado,
            cy - meio_lado,
            cx + meio_lado,
            cy + meio_lado,
            fill="#e67e22",
            outline="#935116",
            width=2,
            tags="quadrado"
        )

    def iniciar(self):
        """Inicia o loop principal da janela"""
        self.janela.mainloop()
