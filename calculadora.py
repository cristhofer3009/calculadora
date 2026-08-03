def calculadora():
    print("=== Calculadora ===")
    print("Operaciones: + - * /")
    
    num1 = float(input("Ingresa el primer número: "))
    operacion = input("Ingresa la operación (+, -, *, /): ")
    num2 = float(input("Ingresa el segundo número: "))
    
    if operacion == "+":
        resultado = num1 + num2
    elif operacion == "-":
        resultado = num1 - num2
    elif operacion == "*":
        resultado = num1 * num2
    elif operacion == "/":
        if num2 == 0:
            print("Error: no se puede dividir entre cero")
            return
        resultado = num1 / num2
    else:
        print("Operación no válida")
        return
    
    print(f"Resultado: {resultado}")

calculadora()