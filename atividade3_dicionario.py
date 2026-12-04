pessoas = int(input("quantas pessoa "))
lista = []
menor = {}

for i in range(pessoas):

    nom = input("teu nome")
    cpf = int(input("cpf"))
    age = int(input("sua idade"))

    dicionario = {
        "cpf": cpf,
        "nome": nom,
        "idade": age
    }
    lista.append(dicionario)

for pessoa in lista:
    if pessoa["idade"] < 18:
        menor[pessoa["cpf"]] = pessoa

for pessoa in menor.values():
    lista.remove(pessoa)

print("Maiores de idade:", lista)
print("Menores de idade:", menor)