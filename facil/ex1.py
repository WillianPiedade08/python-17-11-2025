try:
    a = float(input("Digite o primeiro número: "))
    b = float(input("Digite o segundo número: "))
    
    resultado = a / b
    print("Resultado da divisão:", resultado)

except ZeroDivisionError:
    print("Erro: não é possível dividir por zero.")

except ValueError:
    print("Erro: você deve digitar apenas números.")