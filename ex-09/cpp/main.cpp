#include <stdio.h>
#include <iostream>
using namespace std;

class Ex3Array{
private:
    int* array;
    int atual;
    int maximo;

public:
    Ex3Array(int tamanho){
        array = new int[tamanho];
        atual = 0;
        maximo = tamanho;
    }

    ~Ex3Array(){
        delete[] array;
    }

    bool adicionar(int n){
        if(atual >= maximo) return false;
        array[atual] = n;
        atual++;
        return true;
    }

    float calculaMedia(){
        if(!atual) return 0;
        int soma = 0;
        for(int i = 0; i < atual; i++)
            soma += array[i];
        return (float)soma / atual;
    }
};

class Ex3ArrayControle{
public:
    void executar(){
        int n, valor;
        cout << "Qual o tamanho do array? ";
        cin >> n;
        Ex3Array array(n);
        for(int i = 0; i < n; i++){
            cout << "Digite o numero " << i + 1 << ": ";
            cin >> valor;
            array.adicionar(valor);
        }
        cout << "Media: " << array.calculaMedia() << endl;
    }
};

int main(){
    Ex3ArrayControle controle;
    controle.executar();
    return 0;
}
