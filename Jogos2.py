print("FORTNITE")

jogos=int(input("Número de jogos: "))
vitorias=int(input("Número de vitórias: "))
empates=int(input("Número de empates: "))

pp=jogos*3
pb=(vitorias*3)+empates

print(f"\nPontos possíveis: {pp}")
print(f"Pontos obtidos: {pb}")