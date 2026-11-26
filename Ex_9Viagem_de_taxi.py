dt= float(input("Distância percorrida (km): "))


if dt <= 5:
    preco = 5
elif dt <= 15:
    preco = 5 + (dt) * 0.80
else:
    preco = 13 + (dt) * 0.60


print(f"Preço da viagem: {preco:.2f} €")


#Jonathan Merencio
