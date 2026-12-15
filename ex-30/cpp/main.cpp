#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class PolReg{
protected:
    int lados;
    float tamanho;

public:
    PolReg(int lados, float tamanho){
        this->lados = lados;
        this->tamanho = tamanho;
    }

    virtual ~PolReg(){}

    float perimetro(){
        return lados * tamanho;
    }

    float anguloInterno(){
        return 180.0 * (lados - 2) / lados;
    }

    virtual float area() = 0;
};

class TrianguloEq : public PolReg{
public:
    TrianguloEq(float tamanho) : PolReg(3, tamanho){}

    float area(){
        return sqrt(3) / 4 * tamanho * tamanho;
    }
};

class Quadrado : public PolReg{
public:
    Quadrado(float tamanho) : PolReg(4, tamanho){}

    float area(){
        return tamanho * tamanho;
    }
};

int main(){
    int tipo;
    float tamanho;
    PolReg* poligono;
    cout << "1 - Triangulo equilatero" << endl << "2 - Quadrado" << endl;
    cin >> tipo;
    cout << "Tamanho do lado: ";
    cin >> tamanho;
    if(tipo == 1)
        poligono = new TrianguloEq(tamanho);
    else
        poligono = new Quadrado(tamanho);
    cout << "Perimetro: " << poligono->perimetro() << endl;
    cout << "Angulo interno: " << poligono->anguloInterno() << endl;
    cout << "Area: " << poligono->area() << endl;
    delete poligono;
    return 0;
}
