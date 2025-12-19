def calcular(operacion):
    try:
        partes = operacion.split()

        num1_str, operador, num2_str = partes

        num1 = float(num1_str)
        num2 = float(num2_str)

        if operador not in ['+', '-', '*', '/']:
            raise OperadorInvalidoError(operador)

        if operador == '+':
            resultado = num1 + num2
        elif operador == '-':
            resultado = num1 - num2
        elif operador == '*':
            resultado = num1 * num2
        elif operador == '/':
            if num2 == 0:
                raise ZeroDivisionError
            resultado = num1 / num2

        print(f"Resultado: {resultado}")

    except ZeroDivisionError:
        print("Error: No se puede dividir entre cero.")
    except ValueError as e:
        print(f"Error de valor: {e}")

