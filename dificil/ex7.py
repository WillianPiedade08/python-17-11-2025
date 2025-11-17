try:
    entrada = input("Digite números separados por vírgula: ")
    lista_str = entrada.split(",")

    numeros = [float(x.strip()) for x in lista_str]

    media = sum(numeros) / len(numeros)
    print("A média dos números é:", media)

except ValueError:
    print("Erro: certifique-se de digitar apenas números separados por vírgula.")

except ZeroDivisionError:
    print("Erro: a lista está vazia. Digite pelo menos um número.")
