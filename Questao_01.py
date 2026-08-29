escala = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo"]

print(" Escala inicial:")
for i in range(5):
    print(f"{i+1} - {escala[i]}")

numero = int(input("\nDigite o número do funcionário que será substituído: "))
novo_nome = input("Digite o nome do novo funcionário: ")

indice = numero - 1


escala[indice] = novo_nome


print("\nEscala final atualizada:")
for i in range(5):
    print(f"{i+1} - {escala[i]}")