try:
    numero = int(input("Digite um número inteiro: "))
    print("Você digitou:", numero)

except ValueError:
    print("Erro: o valor digitado não é um número inteiro.")