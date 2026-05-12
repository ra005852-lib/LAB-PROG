vetor = []

for i in range(5):
    numero = int(input("Digite um numero: "))
    vetor.append(numero)

x = int(input("Digite o numero para procurar: "))

resultado = -1

for i in range(5):

    if vetor[i] == x:
        resultado = i
        break

print(resultado)