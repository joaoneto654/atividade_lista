# questao 4
L=[]
n=int(input('quantos numeros'))
for i in range(n):
    add=int(input('  qual numero '))
    L.append(add)
maior=max(L)  
menor=min(L)
media=maior+menor
med=media/2
print(med)