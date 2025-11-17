class DivisorZeroError(Exception):
    pass


def dividir(a, b):
    if b == 0:
        raise DivisorZeroError("O divisor não pode ser zero!")
    return a / b


try:
    x = float(input("Digite o dividendo: "))
    y = float(input("Digite o divisor: "))

    resultado = dividir(x, y)
    print("Resultado da divisão:", resultado)

except DivisorZeroError as e:
    print("Erro personalizado:", e)

except ValueError:
    print("Erro: você deve digitar números válidos.")
