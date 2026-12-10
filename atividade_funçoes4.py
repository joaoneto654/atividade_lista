def par():
    pares = []
    for i in range(len(numeros)):
        if numeros[i] % 2 == 0:
            pares.append(numeros[i])
    return pares
lista=[]
while True:
    num=int(input("deseja inserir um numero? digite 1 para sim e 2 para não"))
    if num==1:
        numero=int(input("qual o seu numero?"))
        lista.append(numero)
    else:
        break
    print(pares)