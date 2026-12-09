from poligono import PolReg, TrianguloEq, Quadrado

class Principal():
    """Classe principal para instanciar subclasses concretas de PolReg"""
    def __init__(self):
        self.poligono: PolReg | None = None

    def executar(self):
        print("Escolha o tipo de objeto:")
        print("1 - Triângulo Equilátero")
        print("2 - Quadrado")

        try:
            opcao = int(input("Opção: "))
            if opcao == 1:
                tam_lado = float(input("Digite o tamanho do lado: "))
                self.poligono = TrianguloEq(tam_lado)
            elif opcao == 2:
                tam_lado = float(input("Digite o tamanho do lado: "))
                self.poligono = Quadrado(tam_lado)
            else:
                print("Opção inválida.")
                return
        except ValueError:
            print("Valor inválido inserido.")
            return

        print(f"Perímetro: {self.poligono.calculaPerimetro():.2f}")
        print(f"Ângulo interno: {self.poligono.calculaAnguloInterno():.2f}°")
        print(f"Área: {self.poligono.calculaArea():.2f}")
