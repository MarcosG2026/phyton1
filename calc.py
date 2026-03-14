num1 = float(input("digite um numero: "))
num2 = float(input("digite um numero: "))
operador = input("digite (+) (-) (*) (/) ")

match(operador):
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        resultado = num1 / num2        
    case _:
       resultado = None

if resultado != None:
    print(f"{num1} {operador} {num2} = {resultado} ")

else:
    print(f"operador invalido ")