#include <stdio.h>
#include <string>
#include <sstream>
#include <stack>
#include <vector>
#include <iostream>
using namespace std;

class Expressao{
private:
    vector<string> posfixa;

    bool ehOperador(string s){
        return s == "+" || s == "-" || s == "*" || s == "/";
    }

    int precedencia(string op){
        if(op == "*" || op == "/") return 2;
        if(op == "+" || op == "-") return 1;
        return 0;
    }

public:
    Expressao(string infixa){
        stack<string> operadores;
        stringstream ss(infixa);
        string token;
        while(ss >> token){
            if(token == "(")
                operadores.push(token);
            else if(token == ")"){
                while(!operadores.empty() && operadores.top() != "("){
                    posfixa.push_back(operadores.top());
                    operadores.pop();
                }
                operadores.pop();
            }
            else if(ehOperador(token)){
                while(!operadores.empty() && precedencia(operadores.top()) >= precedencia(token)){
                    posfixa.push_back(operadores.top());
                    operadores.pop();
                }
                operadores.push(token);
            }
            else
                posfixa.push_back(token);
        }
        while(!operadores.empty()){
            posfixa.push_back(operadores.top());
            operadores.pop();
        }
    }

    string getPosfixa(){
        string s = "";
        for(int i = 0; i < posfixa.size(); i++)
            s += posfixa[i] + " ";
        return s;
    }

    double avaliar(){
        stack<double> operandos;
        for(int i = 0; i < posfixa.size(); i++){
            if(ehOperador(posfixa[i])){
                double b = operandos.top();
                operandos.pop();
                double a = operandos.top();
                operandos.pop();
                if(posfixa[i] == "+") operandos.push(a + b);
                else if(posfixa[i] == "-") operandos.push(a - b);
                else if(posfixa[i] == "*") operandos.push(a * b);
                else operandos.push(a / b);
            }
            else
                operandos.push(stod(posfixa[i]));
        }
        return operandos.top();
    }
};

int main(){
    string entrada;
    cout << "Digite a expressao: ";
    getline(cin, entrada);
    Expressao expressao(entrada);
    cout << "Posfixa: " << expressao.getPosfixa() << endl;
    cout << "Resultado: " << expressao.avaliar() << endl;
    return 0;
}
