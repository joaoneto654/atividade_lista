def maior():
    maior_numero=max(lista)
    return(maior_numero)

lista=[]
numero=int(input("quantos numeros? "))
for i in range(numero):
    num=int(input("insira um numero:" ))
    lista.append(num)

print(maior())