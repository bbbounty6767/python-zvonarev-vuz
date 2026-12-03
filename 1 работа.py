import math

print("=== Инженерный калькулятор ===")
print("Операции: +, -, *, /, sqrt (корень), sin, cos, log")
print("Для выхода введите 'q'")

while True:
    op = input("\nВведите операцию: ")

    if op == 'q':
        print("Работа завершена.")
        break

    if op in ('+', '-', '*', '/'):
        x = float(input("Первое число: "))
        y = float(input("Второе число: "))

        if op == '+':
            print(f"Результат: {x + y}")
        elif op == '-':
            print(f"Результат: {x - y}")
        elif op == '*':
            print(f"Результат: {x * y}")
        elif op == '/':
            if y != 0:
                print(f"Результат: {x / y}")
            else:
                print("Ошибка: деление на ноль!")

    
    else:
        print("Неизвестная операция.")