#include <stdio.h>
#include <iostream>
using namespace std;

class CalcDados{
private:
    float operandos[2];
    char operacao;

public:
    CalcDados(){
        operandos[0] = 0;
        operandos[1] = 0;
        operacao = '+';
    }

    void setOperando(int i, float valor){
        operandos[i] = valor;
    }

    float getOperando(int i){
        return operandos[i];
    }

    void setOperacao(char op){
        operacao = op;
    }

    char getOperacao(){
        return operacao;
    }
};

class CalcInterface{
public:
    float recebeOperando(int i){
        float valor;
        cout << "Operando " << i + 1 << ": ";
        cin >> valor;
        return valor;
    }

    char recebeOperacao(){
        char op;
        cout << "Operacao (+ - * /): ";
        cin >> op;
        return op;
    }

    void mostraResultado(float res){
        cout << "Resultado: " << res << endl;
    }
};

class CalcControle{
private:
    CalcDados* dados;
    CalcInterface* interface;

    float opera(float opn1, float opn2, char op){
        switch(op){
            case '+': return opn1 + opn2;
            case '-': return opn1 - opn2;
            case '*': return opn1 * opn2;
            case '/': return opn2 != 0 ? opn1 / opn2 : 0;
        }
        return 0;
    }

public:
    CalcControle(CalcDados* dados, CalcInterface* interface){
        this->dados = dados;
        this->interface = interface;
    }

    void executar(){
        dados->setOperando(0, interface->recebeOperando(0));
        dados->setOperacao(interface->recebeOperacao());
        dados->setOperando(1, interface->recebeOperando(1));
        interface->mostraResultado(opera(dados->getOperando(0), dados->getOperando(1), dados->getOperacao()));
    }
};

int main(){
    CalcDados dados;
    CalcInterface interface;
    CalcControle controle(&dados, &interface);
    controle.executar();
    return 0;
}
