lista = []
print("Inicializando armazenamento de vetores...")

# Entrada dos valores
for i in range(10):
    valor_vetor = int(input(f"Digite o valor do vetor [{i}]: "))
    lista.append(valor_vetor)

# Incrementando e imprimindo
for i in range(len(lista)):
    lista[i] += 1
    print(f"X[{i}] = {lista[i]}")