nome_arquivo = "arquivo.txt"

try:
    with open(nome_arquivo, "r", encoding="utf-8") as f:
        conteudo = f.read()
        print("Conteúdo do arquivo:")
        print(conteudo)

except FileNotFoundError:
    print("Arquivo não encontrado. Criando o arquivo e registrando o erro...")

    with open(nome_arquivo, "w", encoding="utf-8") as f:
        f.write("Erro: o arquivo original não existia.\n")

    print("Arquivo criado com mensagem de erro.")