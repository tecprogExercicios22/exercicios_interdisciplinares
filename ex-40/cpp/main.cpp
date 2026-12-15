#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class Trem{
private:
    double vp;
    double a;

public:
    Trem(){
        vp = 8;
        a = 1;
    }

    double analitico(double d){
        double delta = vp * vp - 2 * a * d;
        if(delta < 0) return -1;
        return (vp - sqrt(delta)) / a;
    }

    double simular(double d, double dt){
        double t = 0, xp = -d, xt = 0, vt = 0;
        while(t < 16){
            if(xp >= xt) return t;
            xt += vt * dt + 0.5 * a * dt * dt;
            vt += a * dt;
            xp += vp * dt;
            t += dt;
        }
        return -1;
    }

    double distanciaCritica(){
        return vp * vp / (2 * a);
    }

    double posicaoTrem(double t){
        return 0.5 * a * t * t;
    }

    double velocidadeTrem(double t){
        return a * t;
    }

    double posicaoPassageiro(double t, double d){
        return -d + vp * t;
    }
};

int main(){
    Trem trem;
    double d = 30;

    cout << "a) d = 30 m" << endl;
    cout << "Analitico: t = " << trem.analitico(d) << " s" << endl;
    double dts[] = {1, 0.5, 0.1};
    for(int i = 0; i < 3; i++)
        cout << "Simulacao dt = " << dts[i] << ": t = " << trem.simular(d, dts[i]) << " s" << endl;

    cout << "b) Distancia critica" << endl;
    double dc = 0;
    while(trem.simular(dc + 0.1, 0.01) >= 0)
        dc += 0.1;
    double tc = trem.analitico(trem.distanciaCritica());
    cout << "dc simulado = " << dc << " m, dc analitico = " << trem.distanciaCritica() << " m" << endl;
    cout << "Velocidade do trem ao alcancar: " << trem.velocidadeTrem(tc) << " m/s" << endl;
    cout << "Velocidade media do trem em [0, tc]: " << trem.posicaoTrem(tc) / tc << " m/s" << endl;

    cout << "c) Posicoes x(t)" << endl;
    double ds[] = {30, trem.distanciaCritica(), 40};
    cout << "t\ttrem\td=30\td=dc\td=40" << endl;
    for(int t = 0; t <= 12; t++){
        cout << t << "\t" << trem.posicaoTrem(t);
        for(int i = 0; i < 3; i++)
            cout << "\t" << trem.posicaoPassageiro(t, ds[i]);
        cout << endl;
    }
    return 0;
}
