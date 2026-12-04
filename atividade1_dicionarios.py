nom=input("teu nome")
cpf=int(input("cpf"))
age=int(input("sua idade"))
tefelone=int(input("seu telefone"))

agenda={
cpf: {
    "nome": nom,
    "idade": age,
    "telefone": tefelone
}
}
chave=int(input("qual sua chave?"))
if chave in agenda:
    print(agenda[chave])
else:
    print("insira seu cpf corretamente")

