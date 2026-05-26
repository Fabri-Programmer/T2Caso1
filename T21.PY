import random


def promedio(lst, i, mayor, menor):
    if i == len(lst):
        return (mayor + menor) / 2
    if lst[i] % 3 == 0:
        if lst[i] > mayor:
            mayor = lst[i]
        if lst[i] < menor:
            menor = lst[i]
    return promedio(lst, i + 1, mayor, menor)


lista = []

Tamaño = int(input("Ingrese tamaño maximo: "))

for recorre in range(Tamaño):
    lista.append(random.randint(22, 4444))

for valor in lista:
    if valor % 3 == 0:
        mayor = valor
        menor = valor
        break

print("Valores en la lista: ", lista)
print("Resultado:", promedio(lista, 0, mayor, menor))