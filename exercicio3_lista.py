# questão 3
palavra=int(input('quantas palavra'))
lista=[]
for i in range(palavra):
    linha=str(input('DIGA A PALAVRA'))
    lista.append(linha)
print(lista)
maior=lista[0]
for item in lista:
    if len(item) > len(maior):
        maior= item
print(f"a maior palavra e",{maior})
