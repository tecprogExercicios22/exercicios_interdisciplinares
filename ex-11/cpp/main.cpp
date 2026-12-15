#include <stdio.h>
#include <iostream>
using namespace std;

class Fatorador{
private:
    int n;
    int* fatores;
    int quantidade;

    int contarFatores(int x){
        int cont = 0;
        for(int i = 2; x > 1; i++){
            while(x % i == 0){
                cont++;
                x /= i;
            }
        }
        return cont;
    }

public:
    Fatorador(int n){
        this->n = n;
        quantidade = contarFatores(n);
        fatores = new int[quantidade];
        int x = n, j = 0;
        for(int i = 2; x > 1; i++){
            while(x % i == 0){
                fatores[j++] = i;
                x /= i;
            }
        }
    }

    ~Fatorador(){
        delete[] fatores;
    }

    void mostrar(){
        if(n < 2){
            cout << "Nao existe fatoracao para numeros menores que 2." << endl;
            return;
        }
        cout << n << " = ";
        for(int i = 0; i < quantidade; i++){
            cout << fatores[i];
            if(i < quantidade - 1) cout << " x ";
        }
        cout << endl;
    }
};

int main(){
    int n;
    cout << "Digite um numero: ";
    cin >> n;
    Fatorador fatorador(n);
    fatorador.mostrar();
    return 0;
}
