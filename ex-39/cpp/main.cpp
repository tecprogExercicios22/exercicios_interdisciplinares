#include <stdio.h>
#include <math.h>
#include <iostream>
using namespace std;

class Corpo{
public:
    double massa;
    double x, y;
    double vx, vy;

    Corpo(double massa, double x, double y, double vx, double vy){
        this->massa = massa;
        this->x = x;
        this->y = y;
        this->vx = vx;
        this->vy = vy;
    }
};

class Gravitacao{
private:
    Corpo* c1;
    Corpo* c2;
    double dt;
    double G;

public:
    Gravitacao(Corpo* c1, Corpo* c2, double dt){
        this->c1 = c1;
        this->c2 = c2;
        this->dt = dt;
        G = 6.67430e-11;
    }

    void passo(){
        double dx = c2->x - c1->x;
        double dy = c2->y - c1->y;
        double dist = sqrt(dx * dx + dy * dy);
        double forca = G * c1->massa * c2->massa / (dist * dist);
        double fx = forca * dx / dist;
        double fy = forca * dy / dist;
        c1->vx += fx / c1->massa * dt;
        c1->vy += fy / c1->massa * dt;
        c2->vx -= fx / c2->massa * dt;
        c2->vy -= fy / c2->massa * dt;
        c1->x += c1->vx * dt;
        c1->y += c1->vy * dt;
        c2->x += c2->vx * dt;
        c2->y += c2->vy * dt;
    }

    void simular(int passos, int intervalo){
        for(int i = 0; i <= passos; i++){
            if(i % intervalo == 0)
                cout << "t = " << i * dt / 86400 << " dias | corpo 1: (" << c1->x / 1000 << ", " << c1->y / 1000
                     << ") km | corpo 2: (" << c2->x / 1000 << ", " << c2->y / 1000 << ") km" << endl;
            passo();
        }
    }
};

int main(){
    double m1, m2, x1, y1, x2, y2, vx1, vy1, vx2, vy2, dt;
    cout << "Corpo 1 - massa (kg), x (km), y (km), vx (km/s), vy (km/s): ";
    cin >> m1 >> x1 >> y1 >> vx1 >> vy1;
    cout << "Corpo 2 - massa (kg), x (km), y (km), vx (km/s), vy (km/s): ";
    cin >> m2 >> x2 >> y2 >> vx2 >> vy2;
    cout << "Intervalo de tempo (s): ";
    cin >> dt;
    Corpo c1(m1, x1 * 1000, y1 * 1000, vx1 * 1000, vy1 * 1000);
    Corpo c2(m2, x2 * 1000, y2 * 1000, vx2 * 1000, vy2 * 1000);
    Gravitacao gravitacao(&c1, &c2, dt);
    gravitacao.simular(1000, 50);
    return 0;
}
