from poligono import PolReg, TrianguloEq, Quadrado

class Principal():
    """Classe principal para instanciar o polígono escolhido e exibir suas propriedades"""
    def __init__(self):
        self.poligono = None

    def executar(self):
        print("Escolha o tipo de objeto:")
        print("1 - Polígono Regular")
        print("2 - Triângulo Equilátero")
        print("3 - Quadrado")

        try:
            opcao = int(input("Opção: "))
            if opcao == 1:
                num_lados = int(input("Digite o número de lados (>= 3): "))
                if num_lados < 3:
                    print("Um polígono precisa ter pelo menos 3 lados.")
                    return
                tam_lado = float(input("Digite o tamanho do lado: "))
                self.poligono = PolReg(num_lados, tam_lado)
            elif opcao == 2:
                tam_lado = float(input("Digite o tamanho do lado: "))
                self.poligono = TrianguloEq(tam_lado)
            elif opcao == 3:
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
