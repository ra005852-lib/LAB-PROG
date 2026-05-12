lista = []

for i in range(10):
    valor = int(input("Digite um numero: "))
    lista.append(valor)

cont = 0

for i in range(10):

    tem = False

    for j in range(i):

        if lista[i] == lista[j]:
            tem = True

    if tem == False:
        cont += 1

print("Numeros diferentes:", cont)