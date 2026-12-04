dados = {}
backup = {}

while True:
    nome = input("Digite o nome: ")
    idade = int(input("Digite a idade: "))

    dados[nome] = idade
    backup[nome] = idade

    if len(dados) == 5:
        print(dados)
        dados.clear()

        print("Dados apagados!")
        print("Backup:", backup)