import os
os.system("cls")

n1 = int(input("Introduza o primeiro número: "))
n2 = int(input("Introduza o segundo número: "))
n3 = int(input("Introduza o terceiro número: "))

maior = n1

if n2 > maior:
    maior = n2

if n3 > maior:
    maior = n3

print(f"O maior número é: {maior}")
