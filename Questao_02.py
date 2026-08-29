'''
vetor = []

for i in range(10):
    num = int(input(f"Dígite o número {i+1}: "))
    vetor.append(num)

print("\nNúmero digitados: ")
for i in range(9, -1, -1):
    print(vetor[i])
'''
vetor = []


for i in range(10):
    num = int(input(f"Digite o {i+1}º número: "))
    vetor.append(num)


vetor.reverse()


print("Números na ordem inversa:")
for numero in vetor:
    print(numero)