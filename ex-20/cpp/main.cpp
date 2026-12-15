#include <stdio.h>
#include <iostream>
using namespace std;

class Desenhador{
private:
    int tamanho;

public:
    Desenhador(){
        tamanho = 10;
    }

    void circulo(){
        int r = tamanho / 2;
        for(int y = -r; y <= r; y++){
            for(int x = -r; x <= r; x++){
                int d = x * x + y * y;
                if(d >= r * r - r && d <= r * r + r) cout << "* ";
                else cout << "  ";
            }
            cout << endl;
        }
    }

    void quadrado(){
        for(int y = 0; y < tamanho; y++){
            for(int x = 0; x < tamanho; x++){
                if(y == 0 || y == tamanho - 1 || x == 0 || x == tamanho - 1) cout << "* ";
                else cout << "  ";
            }
            cout << endl;
        }
    }

    void menu(){
        int opcao = -1;
        while(opcao != 0){
            cout << "Desenhar" << endl;
            cout << "1 - Circulo" << endl;
            cout << "2 - Quadrado" << endl;
            cout << "0 - Sair" << endl;
            cin >> opcao;
            if(opcao == 1) circulo();
            else if(opcao == 2) quadrado();
        }
    }
};

int main(){
    Desenhador desenhador;
    desenhador.menu();
    return 0;
}
