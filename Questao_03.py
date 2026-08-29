nome = input("Digite o nome do aluno: ")

notas = []

for i in range(4):
    nota = float(input(f"Digite a {i+1}ª nota: "))
    notas.append(nota)


media = sum(notas) / 4

print("Dados do Aluno:")
print(f"Nome: {nome}")
print(f"Notas: {notas[0]}, {notas[1]}, {notas[2]}, {notas[3]}")
print(f"Média: {media:.1f}")