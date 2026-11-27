import os
import random

os.system("cls")

numero = random.randint(0, 100)
valor_adivinhado = int(input("Digite um número entre 0 e 100: "))
tentativas = 1

print(f"Tentativa {tentativas}: {valor_adivinhado} não é o número sorteado")
tentativas += 1
valor_adivinhado = int(input("Tente novamente: "))

print(f"Acertou em {tentativas} tentativa(s)!!! Número sorteado: {numero}")