
#--Ana Gabriely Teixeira da Silva--

print("Calculadora de Lanche do Maria da Gloria")
print("")
valor = float(input("coloque o valor do seu lanche: "))
if valor <= 10:
    print("Preço justo!")
elif valor >= 10.01 and valor <= 20:
    print("Esta ficando caro!")
else:
    print("Muito Caro!")