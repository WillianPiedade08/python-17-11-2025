dados = {
    "nome": "Ana",
    "idade": 25,
    "cidade": "São Paulo"
}

try:
    chave = input("Digite a chave que deseja acessar (nome, idade, cidade): ")
    valor = dados[chave]
    print(f"Valor da chave '{chave}': {valor}")

except KeyError:
    print("Erro: a chave informada não existe no dicionário.")