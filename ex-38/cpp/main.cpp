#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class QuedaLivre{
private:
    double m;
    double b;
    double g;

public:
    QuedaLivre(double m, double b){
        this->m = m;
        this->b = b;
        g = 9.81;
    }

    double analitica(double t){
        double vt = m * g / b;
        return vt * (t - (vt / g) * (1 - exp(-g * t / vt)));
    }

    double euler(double tFinal, double dt){
        double v = 0, y = 0;
        int passos = round(tFinal / dt);
        for(int i = 0; i < passos; i++){
            double a = g - (b / m) * v;
            y += v * dt;
            v += a * dt;
        }
        return y;
    }
};

int main(){
    QuedaLivre queda(70, 0.251);
    double tFinal = 10;
    cout << "Posicao analitica em t = " << tFinal << " s: " << queda.analitica(tFinal) << " m" << endl;
    double dts[] = {1, 0.5, 0.1, 0.01, 0.001};
    for(int i = 0; i < 5; i++)
        cout << "Euler com dt = " << dts[i] << ": " << queda.euler(tFinal, dts[i]) << " m" << endl;
    return 0;
}
