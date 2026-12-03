
import msvcrt  # Permite ler uma tecla sem precisar de pressionar Enter
import os

os.system("cls")  # Limpar o ecrã

# Leitura e conversão dos dados
nome = input("Nome do aluno: ")
numero = int(input("Número do aluno: "))
idade_texto = input("Idade: ")
idade = int(idade_texto)
turma = input("Turma: ")
altura = float(input("Altura (use ponto decimal): "))
peso = float(input("Peso: "))
inscrito = input("Aluno Inscrito (S/N): ").upper() == "S"
classificacao = float(input("Classificação: "))

# Identificação dos tipos de dados
print("\n========== TIPOS DE DADOS ==========")

print(f"Nome: {type(nome)}")
print(f"Número: {type(numero)}")
print(f"Idade: {type(idade)}")
print(f"Turma: {type(turma)}")
print(f"Altura: {type(altura)}")
print(f"Peso: {type(peso)}")
print(f"Inscrito: {type(inscrito)}")
print(f"Classificação: {type(classificacao)}")

print("\nPrima qualquer tecla para continuar...")
s = msvcrt.getch()

# Apresentação dos dados utilizados (f-strings)
print("\n========== FICHA DO ALUNO ==========")

print(f"Nome: {nome}")
print(f"Número: {numero}")
print(f"Idade: {idade}")
print(f"Turma: {turma}")
print(f"Altura: {altura:.2f} m")
print(f"Peso: {peso:.1f} Kg")
print(f"Aluno inscrito: {inscrito}")
print(f"Classificação: {classificacao:.2f} valores")

# Concatenação de texto com conversão de dados
print("\nConcatenação de texto com conversão de dados")
print("O " + nome + " tem " + str(idade) + " anos.")

# Apresentação da mesma frase utilizando f-string
print("\nApresentação da mesma frase utilizando f-string")
print(f"O {nome} tem {idade} anos.")

print("==============================")

print("\nPrima qualquer tecla para terminar...")
s = msvcrt.getch()
