# Calcuradora
"<studin>"
from unittest import case

num1 = int(input("digite o 1° numero:"))
num2 = int(input("digite o 2° numero:"))
operacoes = input(" digite a operação desejada (+,-,*,/,**,%,//):")

match operacoes:
    case "+":
        print(f"a soma é {num1 + num2}")
    case "-":
        print(f"a subtração é {num1 - num2}")
    case "*":
        print(f"a multiplicação é {num1 * num2}")
    case "/":
        print(f"a divisão é {num1 / num2}")
    case "**":
        print(f"a potência é {num1 ** num2}")
    case "%":
        print(f"o resto da divisão é {num1 % num2}")
    case "//":
        print(f"a divisão inteira é {num1 // num2}")
