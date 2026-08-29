vetor = []

qnt = int(input("Digite os numeros :"))

for i in range(qnt):
    num = int(input(f"Dígite o número {i+1}: "))
    vetor.append(num)

print("\nNúmero digitados: ")
for numero in vetor:
    print(numero)