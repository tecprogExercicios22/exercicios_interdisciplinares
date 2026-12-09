import tkinter as tk
from tkinter import messagebox, simpledialog

class Vetor2D():
    """Representa um vetor bidimensional com operações algébricas"""
    def __init__(self, nome: str, x: float, y: float):
        self.nome = nome
        self.x = float(x)
        self.y = float(y)

    def produtoEscalar(self, outro) -> float:
        return self.x * outro.x + self.y * outro.y

    def produtoVetorialZ(self, outro) -> float:
        """Retorna a componente z do produto vetorial 2D (u x v = (0, 0, z))"""
        return self.x * outro.y - self.y * outro.x

    def projecaoSobre(self, outro):
        """Retorna o vetor projeção de self sobre outro"""
        norma_quad = outro.x ** 2 + outro.y ** 2
        if norma_quad == 0:
            raise ValueError("Não é possível projetar sobre o vetor nulo.")
        fator = self.produtoEscalar(outro) / norma_quad
        return Vetor2D(f"proj_{outro.nome}({self.nome})", fator * outro.x, fator * outro.y)


class AplicacaoVetores():
    """Interface gráfica com menus para gerenciar vetores 2D e suas operações"""
    def __init__(self, largura=620, altura=460):
        self.largura = largura
        self.altura = altura
        self.vetores = {}
        self.vetor_resultado = None
        self.texto_resultado = ""

        self.janela = tk.Tk()
        self.janela.title("Operações com Vetores 2D")
        self.janela.resizable(False, False)

        # Barra de menus
        self.barra_menu = tk.Menu(self.janela)
        self.barra_menu.add_command(label="Adicionar vetor", command=self.dialogoAdicionarVetor)

        self.menu_operacoes = tk.Menu(self.barra_menu, tearoff=0)
        self.menu_operacoes.add_command(label="Produto vetorial", command=self.executarProdutoVetorial)
        self.menu_operacoes.add_command(label="Produto escalar", command=self.executarProdutoEscalar)
        self.menu_operacoes.add_command(label="Projeção", command=self.executarProjecao)
        self.barra_menu.add_cascade(label="Operações", menu=self.menu_operacoes)

        self.barra_menu.add_command(label="Limpar", command=self.limparTudo)
        self.janela.config(menu=self.barra_menu)

        self.canvas = tk.Canvas(
            self.janela,
            width=self.largura,
            height=self.altura,
            bg="white"
        )
        self.canvas.pack(fill=tk.BOTH, expand=True)

        self.redesenhar()

    def adicionarVetor(self, nome: str, x: float, y: float):
        """Adiciona ou atualiza um vetor no dicionário e redesenha a área"""
        self.vetores[nome] = Vetor2D(nome, x, y)
        self.redesenhar()

    def dialogoAdicionarVetor(self):
        nome = simpledialog.askstring("Adicionar vetor", "Nome do vetor:", parent=self.janela)
        if not nome:
            return
        nome = nome.strip()
        x = simpledialog.askfloat("Adicionar vetor", f"Coordenada x de '{nome}':", parent=self.janela)
        if x is None:
            return
        y = simpledialog.askfloat("Adicionar vetor", f"Coordenada y de '{nome}':", parent=self.janela)
        if y is None:
            return
        self.adicionarVetor(nome, x, y)

    def solicitarParVetores(self, titulo: str):
        if len(self.vetores) == 0:
            messagebox.showwarning(titulo, "Adicione ao menos um vetor antes de realizar operações.")
            return None, None

        nomes_disp = ", ".join(self.vetores.keys())
        n1 = simpledialog.askstring(titulo, f"Nome do 1º vetor ({nomes_disp}):", parent=self.janela)
        if not n1:
            return None, None
        n2 = simpledialog.askstring(titulo, f"Nome do 2º vetor ({nomes_disp}):", parent=self.janela)
        if not n2:
            return None, None

        v1 = self.vetores.get(n1.strip())
        v2 = self.vetores.get(n2.strip())
        if v1 is None or v2 is None:
            messagebox.showerror(titulo, "Um ou ambos os vetores informados não existem.")
            return None, None
        return v1, v2

    def calcularProdutoEscalar(self, nome1: str, nome2: str) -> float:
        v1 = self.vetores[nome1]
        v2 = self.vetores[nome2]
        res = v1.produtoEscalar(v2)
        self.vetor_resultado = None
        self.texto_resultado = f"Produto escalar ({v1.nome} · {v2.nome}) = {res:.2f}"
        self.redesenhar()
        return res

    def calcularProdutoVetorial(self, nome1: str, nome2: str) -> Vetor2D:
        v1 = self.vetores[nome1]
        v2 = self.vetores[nome2]
        z = v1.produtoVetorialZ(v2)
        # Representação 2D do produto vetorial (componente z projetada no eixo perpendicular)
        self.vetor_resultado = Vetor2D(f"{v1.nome} x {v2.nome} (z)", 0.0, z)
        self.texto_resultado = f"Produto vetorial ({v1.nome} x {v2.nome}) = (0, 0, {z:.2f}) [desenhado no eixo vertical]"
        self.redesenhar()
        return self.vetor_resultado

    def calcularProjecao(self, nome1: str, nome2: str) -> Vetor2D:
        v1 = self.vetores[nome1]
        v2 = self.vetores[nome2]
        proj = v1.projecaoSobre(v2)
        self.vetor_resultado = proj
        self.texto_resultado = f"Projeção de {v1.nome} sobre {v2.nome} = ({proj.x:.2f}, {proj.y:.2f})"
        self.redesenhar()
        return proj

    def executarProdutoEscalar(self):
        v1, v2 = self.solicitarParVetores("Produto Escalar")
        if v1 and v2:
            self.calcularProdutoEscalar(v1.nome, v2.nome)

    def executarProdutoVetorial(self):
        v1, v2 = self.solicitarParVetores("Produto Vetorial")
        if v1 and v2:
            self.calcularProdutoVetorial(v1.nome, v2.nome)

    def executarProjecao(self):
        v1, v2 = self.solicitarParVetores("Projeção")
        if v1 and v2:
            try:
                self.calcularProjecao(v1.nome, v2.nome)
            except ValueError as erro:
                messagebox.showerror("Projeção", str(erro))

    def limparTudo(self):
        self.vetores.clear()
        self.vetor_resultado = None
        self.texto_resultado = ""
        self.redesenhar()

    def redesenhar(self):
        """Desenha os eixos cartesianos, todos os vetores cadastrados e o resultado"""
        self.canvas.delete("all")
        cx = self.largura / 2
        cy = self.altura / 2

        # Eixos cartesianos
        self.canvas.create_line(20, cy, self.largura - 20, cy, fill="#bbbbbb", arrow=tk.LAST)
        self.canvas.create_line(cx, self.altura - 20, cx, 20, fill="#bbbbbb", arrow=tk.LAST)
        self.canvas.create_text(self.largura - 25, cy - 12, text="X", fill="#666666")
        self.canvas.create_text(cx + 12, 25, text="Y", fill="#666666")

        todos = list(self.vetores.values())
        if self.vetor_resultado is not None:
            todos.append(self.vetor_resultado)

        max_coord = 10.0
        for v in todos:
            max_coord = max(max_coord, abs(v.x), abs(v.y))

        escala = min(cx - 50, cy - 50) / max_coord

        for v in self.vetores.values():
            px = cx + v.x * escala
            py = cy - v.y * escala
            self.canvas.create_line(cx, cy, px, py, fill="#1f77b4", width=2, arrow=tk.LAST, tags="vetor")
            self.canvas.create_text(
                px + 8,
                py - 8,
                text=f"{v.nome}({v.x:g}, {v.y:g})",
                fill="#1f77b4",
                font=("Arial", 9, "bold"),
                anchor="w"
            )

        if self.vetor_resultado is not None:
            v = self.vetor_resultado
            px = cx + v.x * escala
            py = cy - v.y * escala
            self.canvas.create_line(cx, cy, px, py, fill="#d62728", width=3, arrow=tk.LAST, tags="resultado")
            self.canvas.create_text(
                px + 8,
                py + 10,
                text=f"{v.nome}",
                fill="#d62728",
                font=("Arial", 9, "bold"),
                anchor="w"
            )

        if self.texto_resultado:
            self.canvas.create_text(
                15,
                self.altura - 18,
                text=self.texto_resultado,
                anchor="w",
                fill="#222222",
                font=("Arial", 10, "bold"),
                tags="texto_resultado"
            )

    def iniciar(self):
        self.janela.mainloop()
