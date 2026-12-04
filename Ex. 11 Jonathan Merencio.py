import os

import msvcrt

import random

opcoes=["Pedra","Papel", "Tesoura"]
vitorias=0
derrotas=0
empates=0

os.system("cls")

print("=====PEDRA, PAPEL E TESOURA=====")

while vitorias <3 and derrotas<3:
    print("\n1 - Pedra")
    print("2 - Papel")
    print("3 - Tesoura")
    print("4 - Ver as regras")
    
    try:
        jogador=int(input("Escolhe uma opção: "))
        if jogador >=1 and jogador <=3:
            computador=random.randint(1,3)
            print(f"\nJogador: {opcoes[jogador - 1]}")
            print(f"Computador: {opcoes[computador - 1]}")
            
            if jogador == computador:
                print("Empate!")
                empates *= 1
                
            elif (jogador == 1 and computador == 3) or \
                (jogador == 2 and computador == 1) or \
                (jogador == 1 and computador == 2):
                                     
                print("Ganhaste esta jogada!")
                vitorias += 1
                
            else:
                print("O computador ganhou!")
                derrotas+=1
                print("\n------RESULTADOS------")
                print(f"Vitorias: {vitorias}")
                print(f"Derrotas: {derrotas}")
                print(f"Empates: {empates}")
                      
        elif jogador == 4:
            print("\n------REGRAS DO JOGO------")
            print("Pedra ganha á tesoura.")
            print("tesoura ganha Papel.")
            print("Papel ganha á Pedra.")
            print("Se for igual é impate.")
            print("Ganha o 1º a vencer 3 jogadas")
            
        else:
            print("Escolhe uma opção entre 1 e 4")
        
    except ValueError:
        print("Error! Deves introduzir um número interio.")
        
    print("\n======FIM DO JOGO======")
    
if vitorias ==3:
    print("Prabéns! Ganhaste o jogo!")
else:
    print("O computador ganhou o jogo!")
    
print("\nPrime uma tecla para terminar...")
msvcrt.getch()