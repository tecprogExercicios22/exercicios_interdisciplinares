#include <stdio.h>
#include <string>
#include <vector>
#include <iostream>
using namespace std;

class Vetor{
public:
    string nome;
    double x;
    double y;

    Vetor(string nome, double x, double y){
        this->nome = nome;
        this->x = x;
        this->y = y;
    }
};

class Vetores{
private:
    vector<Vetor> vetores;

    Vetor* buscar(string nome){
        for(int i = 0; i < vetores.size(); i++)
            if(vetores[i].nome == nome) return &vetores[i];
        return nullptr;
    }

    bool lerDois(Vetor** a, Vetor** b){
        string na, nb;
        cout << "Nome dos dois vetores: ";
        cin >> na >> nb;
        *a = buscar(na);
        *b = buscar(nb);
        if(!*a || !*b){
            cout << "Vetor nao encontrado." << endl;
            return false;
        }
        return true;
    }

public:
    void adicionar(){
        string nome;
        double x, y;
        cout << "Nome: ";
        cin >> nome;
        cout << "x e y: ";
        cin >> x >> y;
        vetores.push_back(Vetor(nome, x, y));
    }

    void mostrar(){
        for(int i = 0; i < vetores.size(); i++)
            cout << vetores[i].nome << " = (" << vetores[i].x << ", " << vetores[i].y << ")" << endl;
    }

    void produtoVetorial(){
        Vetor *a, *b;
        if(!lerDois(&a, &b)) return;
        cout << a->nome << " x " << b->nome << " = (0, 0, " << a->x * b->y - a->y * b->x << ")" << endl;
    }

    void produtoEscalar(){
        Vetor *a, *b;
        if(!lerDois(&a, &b)) return;
        cout << a->nome << " . " << b->nome << " = " << a->x * b->x + a->y * b->y << endl;
    }

    void projecao(){
        Vetor *a, *b;
        if(!lerDois(&a, &b)) return;
        double norma = b->x * b->x + b->y * b->y;
        if(norma == 0){
            cout << "Projecao sobre vetor nulo." << endl;
            return;
        }
        double k = (a->x * b->x + a->y * b->y) / norma;
        cout << "proj de " << a->nome << " em " << b->nome << " = (" << k * b->x << ", " << k * b->y << ")" << endl;
    }
};

int main(){
    Vetores vetores;
    int opcao = -1;
    while(opcao != 0){
        cout << "1 - Adicionar vetor" << endl;
        cout << "2 - Produto vetorial" << endl;
        cout << "3 - Produto escalar" << endl;
        cout << "4 - Projecao" << endl;
        cout << "0 - Sair" << endl;
        cin >> opcao;
        if(opcao == 1) vetores.adicionar();
        else if(opcao == 2) vetores.produtoVetorial();
        else if(opcao == 3) vetores.produtoEscalar();
        else if(opcao == 4) vetores.projecao();
        vetores.mostrar();
    }
    return 0;
}
