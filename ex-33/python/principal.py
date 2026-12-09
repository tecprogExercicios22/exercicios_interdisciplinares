from expressao import AvaliadorExpressao

class Principal():
    """Classe principal para ler expressão infixa, converter para posfixa e avaliar"""
    def __init__(self):
        self.avaliador = AvaliadorExpressao()

    def executar(self):
        expressao = input("Digite a expressão infixa (elementos separados por espaço): ")
        self.avaliador.setInfixa(expressao)

        try:
            posfixa = self.avaliador.converterParaPosfixa()
            resultado = self.avaliador.avaliarPosfixa()
            print(f"Expressão posfixa: {posfixa}")
            print(f"Resultado: {resultado}")
        except (ValueError, ZeroDivisionError) as erro:
            print(f"Erro ao avaliar a expressão: {erro}")
