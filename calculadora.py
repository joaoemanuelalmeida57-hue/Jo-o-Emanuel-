class Calculadora:
    def __init__(self):
        pass

    def adicionar(self, a, b):
        return a + b

    def subtrair(self, a, b):
        return a - b

    def multiplicar(self, a, b):
        return a * b

    def dividir(self, a, b):
        try:
            return a / b
        except ZeroDivisionError:
            return "Erro: Divisão por zero."

    def raiz_quadrada(self, a):
        try:
            if a < 0:
                raise ValueError("Erro: Não é possível calcular a raiz quadrada de um número negativo.")
            return a ** 0.5
        except ValueError as e:
            return str(e)

    def logaritmo(self, a, base=10):
        try:
            if a <= 0:
                raise ValueError("Erro: O logaritmo não está definido para números menores ou iguais a zero.")
            from math import log
            return log(a, base)
        except ValueError as e:
            return str(e)

    def seno(self, a):
        from math import sin, radians
        return sin(radians(a))

    def cosseno(self, a):
        from math import cos, radians
        return cos(radians(a))

    def tangente(self, a):
        from math import tan, radians
        return tan(radians(a))

# Exemplo de uso:
if __name__ == '__main__':
    calc = Calculadora()
    print("Adição: ", calc.adicionar(5, 3))
    print("Subtração: ", calc.subtrair(5, 3))
    print("Multiplicação: ", calc.multiplicar(5, 3))
    print("Divisão: ", calc.dividir(5, 0))
    print("Raiz Quadrada: ", calc.raiz_quadrada(-9))
    print("Logaritmo: ", calc.logaritmo(10))
    print("Seno: ", calc.seno(30))
    print("Cosseno: ", calc.cosseno(30))
    print("Tangente: ", calc.tangente(30))
