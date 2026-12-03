import math


class Calculator:
    EPSILON = 10**(-12)

    def calctwo(self, op: str) :
        a = float(input("Первое число: "))
        b = float(input("Второе число: "))

        if op == "+":
            print("Результат:", a + b)
        elif op == "-":
            print("Результат:", a - b)
        elif op == "*":
            print("Результат:", a * b)
        elif op == "/":
            if b == 0:
                print("Ошибка: деление на ноль!")
            else:
                print("Результат:", a / b)

    def calcone(self, op: str) :
        if op in ("sin", "cos", "tg", "ctg"):
            x = float(input("Введите угол в градусах: "))
        else:
            x = float(input("Введите число: "))

        if op == "sqrt":
            if x < 0:
                print("Ошибка: корень из отрицательного числа!")
            else:
                print("Результат:", math.sqrt(x))
        elif op == "log":
            if x <= 0:
                print("Ошибка: логарифм неположительного числа!")
            else:
                print("Результат:", math.log(x))
        elif op == "log10":
            if x <= 0:
                print("Ошибка: логарифм неположительного числа!")
            else:
                print("Результат:", math.log10(x))
        else:
            rad = math.radians(x)
            sinv = math.sin(rad)
            cosv = math.cos(rad)

            if op == "sin":
                print("Результат:", sinv)
            elif op == "cos":
                print("Результат:", cosv)
            elif op == "tg":
                if abs(cosv) < self.EPSILON:
                    print("Ошибка: тангенс не определён!")
                else:
                    print("Результат:", sinv / cosv)
            elif op == "ctg":
                if abs(sinv) < self.EPSILON:
                    print("Ошибка: котангенс не определён!")
                else:
                    print("Результат:", cosv / sinv)

    def run(self):
        print("=== Инженерный калькулятор ===")
        print("Операции: +, -, *, /, sqrt, sin, cos, tg, ctg, log, log10")
        print("Углы для sin, cos, tg, ctg вводятся в градусах.")
        print("Для выхода введите 'q'")

        while True:
            op = input("\nВведите операцию: ").strip()

            if op == "q":
                print("Работа завершена.")
                break
            elif op in ("+", "-", "*", "/"):
                self.calctwo(op)
            elif op in ("sqrt", "log", "log10", "sin", "cos", "tg", "ctg"):
                self.calcone(op)
            else:
                print("Неизвестная операция.")


Calculator().run()
    
