lista = ["maçã", "banana", "laranja"]

try:
    indice = int(input("Digite o índice que deseja acessar (0 a 2): "))
    print("Elemento no índice", indice, "é:", lista[indice])

except IndexError:
    print("Erro: índice fora do intervalo da lista.")

except ValueError:
    print("Erro: você deve digitar um número inteiro.")