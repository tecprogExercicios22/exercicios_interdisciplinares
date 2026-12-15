#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class Complexo{
protected:
    float real;
    float imag;

public:
    Complexo(float real, float imag){
        this->real = real;
        this->imag = imag;
    }

    float Modulo(){
        return sqrt(real * real + imag * imag);
    }

    float Angulo(){
        return atan2(imag, real) * 180 / M_PI;
    }
};

class Real : public Complexo{
public:
    Real(float valor) : Complexo(valor, 0){}

    int Sinal(){
        return real >= 0 ? 1 : -1;
    }
};

int main(){
    Complexo c(3, 4);
    Real r(-5);
    cout << "Complexo 3 + 4i" << endl;
    cout << "Modulo: " << c.Modulo() << endl;
    cout << "Angulo: " << c.Angulo() << endl;
    cout << "Real -5" << endl;
    cout << "Modulo: " << r.Modulo() << endl;
    cout << "Angulo: " << r.Angulo() << endl;
    cout << "Sinal: " << r.Sinal() << endl;
    return 0;
}
