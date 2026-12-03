# teste de python
# questao 1
par=0
impar=0
j=int(input("diga quantos numero ce quer:"))
lista=[]
for i in range (j):
    num=int(input('qual numero?'))
    lista.append(num)
    if num %2==0:
        par+=1
        print(par)
        print
    else:
        impar+=1
        print(impar)

