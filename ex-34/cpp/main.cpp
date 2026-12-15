#include <stdio.h>
#include <math.h>
#include <vector>
#include <iostream>
using namespace std;

class Funcoes{
public:
    double f1(double x){
        return x * x;
    }

    double f2(double x){
        return x * x * x + 3 * x * x;
    }

    double f3(double x){
        return x * x * x - 100 * x;
    }

    double polinomio(double c0, double c1, double c2, double c3, double c4, double x){
        return c0 + c1 * x + c2 * x * x + c3 * x * x * x + c4 * x * x * x * x;
    }
};

class Grafico{
private:
    int largura;
    int altura;

public:
    Grafico(){
        largura = 60;
        altura = 20;
    }

    void desenhar(vector<double> ys){
        double minY = ys[0], maxY = ys[0];
        for(int i = 0; i < ys.size(); i++){
            if(ys[i] < minY) minY = ys[i];
            if(ys[i] > maxY) maxY = ys[i];
        }
        if(maxY == minY) maxY = minY + 1;
        vector<string> tela(altura, string(largura, ' '));
        for(int i = 0; i < ys.size(); i++){
            int col = i * (largura - 1) / (ys.size() - 1);
            int lin = (altura - 1) - (int)round((ys[i] - minY) / (maxY - minY) * (altura - 1));
            tela[lin][col] = '*';
        }
        cout << "max: " << maxY << endl;
        for(int i = 0; i < altura; i++)
            cout << "|" << tela[i] << endl;
        cout << "min: " << minY << endl;
    }
};

int main(){
    Funcoes funcoes;
    Grafico grafico;
    int opcao;
    double c[5] = {0, 0, 0, 0, 0};
    double inicio = -100, fim = 100, incremento = 1;
    cout << "1 - f1" << endl << "2 - f2" << endl << "3 - f3" << endl << "4 - polinomio" << endl;
    cin >> opcao;
    if(opcao == 4){
        for(int i = 0; i < 5; i++){
            cout << "c" << i << ": ";
            cin >> c[i];
        }
    }
    cout << "Inicio, fim e incremento de x: ";
    cin >> inicio >> fim >> incremento;
    vector<double> ys;
    for(double x = inicio; x <= fim; x += incremento){
        if(opcao == 1) ys.push_back(funcoes.f1(x));
        else if(opcao == 2) ys.push_back(funcoes.f2(x));
        else if(opcao == 3) ys.push_back(funcoes.f3(x));
        else ys.push_back(funcoes.polinomio(c[0], c[1], c[2], c[3], c[4], x));
    }
    if(ys.size() < 2){
        cout << "Intervalo invalido." << endl;
        return 0;
    }
    grafico.desenhar(ys);
    return 0;
}
