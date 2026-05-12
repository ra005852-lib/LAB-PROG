import random

valores = []
qtd6 = 0

for i in range(50):

    n = random.randint(1,6)

    valores.append(n)

    if n == 6:
        qtd6 += 1

porcentagem = qtd6 * 100 / 50

print(valores)

print("Saiu 6:", qtd6, "vezes")

print("Percentual:", porcentagem,"%")