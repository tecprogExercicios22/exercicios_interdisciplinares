#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class Limite{
private:
    double ponto;

    double f(double x){
        return sin(x) / x;
    }

public:
    Limite(double ponto){
        this->ponto = ponto;
    }

    double aproximar(int sinal){
        double y = 0;
        for(int k = 1; k <= 8; k++){
            double h = pow(10, -k);
            double x = ponto + sinal * h;
            y = f(x);
            cout << "x = " << x << "  f(x) = " << y << endl;
        }
        return y;
    }

    void calcular(){
        cout << "Pela esquerda:" << endl;
        double esq = aproximar(-1);
        cout << "Pela direita:" << endl;
        double dir = aproximar(1);
        if(fabs(esq - dir) < 1e-4)
            cout << "Limite = " << (esq + dir) / 2 << endl;
        else
            cout << "Limite nao existe." << endl;
    }
};

int main(){
    double ponto;
    cout << "f(x) = sin(x) / x" << endl;
    cout << "Valor de tendencia: ";
    cin >> ponto;
    Limite limite(ponto);
    limite.calcular();
    return 0;
}
