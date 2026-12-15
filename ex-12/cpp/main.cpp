#include <stdio.h>
#include <iostream>
using namespace std;

class Distancias{
private:
    int tabela[5][5];
    int* percurso;
    int tamanho;

public:
    Distancias(){
        percurso = nullptr;
        tamanho = 0;
    }

    ~Distancias(){
        delete[] percurso;
    }

    void lerTabela(){
        for(int i = 0; i < 5; i++){
            tabela[i][i] = 0;
            for(int j = i + 1; j < 5; j++){
                cout << "Distancia entre " << i + 1 << " e " << j + 1 << ": ";
                cin >> tabela[i][j];
                tabela[j][i] = tabela[i][j];
            }
        }
    }

    void lerPercurso(){
        cout << "Quantas cidades no percurso? ";
        cin >> tamanho;
        percurso = new int[tamanho];
        for(int i = 0; i < tamanho; i++){
            cout << "Cidade " << i + 1 << ": ";
            cin >> percurso[i];
        }
    }

    int calcularDistancia(){
        int total = 0;
        for(int i = 0; i < tamanho - 1; i++)
            total += tabela[percurso[i] - 1][percurso[i + 1] - 1];
        return total;
    }
};

int main(){
    Distancias d;
    d.lerTabela();
    d.lerPercurso();
    cout << "Distancia percorrida: " << d.calcularDistancia() << " km" << endl;
    return 0;
}
