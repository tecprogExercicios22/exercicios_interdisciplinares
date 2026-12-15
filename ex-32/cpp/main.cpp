#include <stdio.h>
#include <string>
#include <list>
#include <chrono>
#include <iostream>
using namespace std;

class ListNode{
public:
    string nome;
    ListNode* prox;

    ListNode(string nome){
        this->nome = nome;
        prox = nullptr;
    }
};

class ListOperation{
private:
    ListNode* inicio;

public:
    ListOperation(){
        inicio = nullptr;
    }

    ~ListOperation(){
        while(inicio){
            ListNode* aux = inicio;
            inicio = inicio->prox;
            delete aux;
        }
    }

    void add(ListNode* n, ListNode* ant){
        if(!ant){
            n->prox = inicio;
            inicio = n;
        }
        else{
            n->prox = ant->prox;
            ant->prox = n;
        }
    }

    void remove(ListNode* n){
        if(!inicio) return;
        if(inicio == n){
            inicio = n->prox;
            delete n;
            return;
        }
        ListNode* atual = inicio;
        while(atual->prox && atual->prox != n)
            atual = atual->prox;
        if(atual->prox){
            atual->prox = n->prox;
            delete n;
        }
    }

    void print(){
        for(ListNode* atual = inicio; atual; atual = atual->prox)
            cout << atual->nome << " ";
        cout << endl;
    }
};

int main(){
    ListOperation lista;
    ListNode* a = new ListNode("Ana");
    ListNode* b = new ListNode("Bruno");
    ListNode* c = new ListNode("Carla");
    lista.add(a, nullptr);
    lista.add(b, a);
    lista.add(c, b);
    lista.print();
    lista.remove(b);
    lista.print();

    int n = 100000;
    auto inicio = chrono::high_resolution_clock::now();
    ListOperation minhaLista;
    ListNode* ultimo = nullptr;
    for(int i = 0; i < n; i++){
        ListNode* novo = new ListNode("no");
        minhaLista.add(novo, ultimo);
        ultimo = novo;
    }
    auto fim = chrono::high_resolution_clock::now();
    cout << "ListOperation: " << chrono::duration<double>(fim - inicio).count() << " s" << endl;

    inicio = chrono::high_resolution_clock::now();
    list<string> stdLista;
    for(int i = 0; i < n; i++)
        stdLista.push_back("no");
    fim = chrono::high_resolution_clock::now();
    cout << "std::list: " << chrono::duration<double>(fim - inicio).count() << " s" << endl;
    return 0;
}
