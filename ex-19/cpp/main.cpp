#include <stdio.h>
#include <time.h>
#include <iostream>
using namespace std;

class Relogio{
private:
    char data[11];
    char hora[9];

public:
    Relogio(){
        time_t agora = time(NULL);
        struct tm* local = localtime(&agora);
        strftime(data, sizeof(data), "%d/%m/%Y", local);
        strftime(hora, sizeof(hora), "%H:%M:%S", local);
    }

    void mostrar(){
        cout << "Data: " << data << endl;
        cout << "Hora: " << hora << endl;
    }
};

int main(){
    Relogio relogio;
    relogio.mostrar();
    return 0;
}
