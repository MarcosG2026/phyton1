def soma(num1, num2):
    return num1 + num2

def subtracao(num1, num2):
        return num1 - num2

def multiplicacao(num1, num2):
        return num1 * num2

def divisão(num1, num2):
        return num1 / num2

def calc(operador, num1, num2):
     
     match operador:
          
        case "+":
            return num1 + num2
          
        case "-":
            return num1 - num2
          
        case "*":

            return num1 * num2
        case "/":
            return num1 / num2
          
        case _: "operador invalido"    
         
operador = input("digite o operador +-*/ ")
n1 = float(input("digite um numero: "))
n2 = float(input("digite outro numero: "))
resultado = calc("*",n1,n2)
print(resultado)


    